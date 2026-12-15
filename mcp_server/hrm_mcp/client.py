"""HTTP client for the Horilla REST API with JWT auto-refresh.

The backend rotates refresh tokens on every use (ROTATE_REFRESH_TOKENS +
BLACKLIST_AFTER_ROTATION), so the rotated token is persisted back to .env —
otherwise a restart would replay a blacklisted token and lock the agent out.

All failures are returned as structured dicts instead of raising, so MCP tool
calls always produce a parseable result for the agent.
"""

import base64
import fcntl
import json
import logging
import os
import re
import tempfile
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

from .config import AGENT_ACCESS_TOKEN, AGENT_REFRESH_TOKEN, API_BASE_URL, BASE_DIR

logger = logging.getLogger(__name__)

_ENV_PATH = BASE_DIR / ".env"
_LOCK_PATH = BASE_DIR / ".token.lock"
_MAX_RETRIES = 2
_RETRY_BACKOFF = 0.5


class HRMAPIClient:
    """Thread-safe client that keeps a valid JWT access token."""

    def __init__(self):
        self._access_token = AGENT_ACCESS_TOKEN
        self._refresh_token = AGENT_REFRESH_TOKEN
        self._lock = threading.Lock()
        self._last_refresh_error = None
        self._client = httpx.Client(
            base_url=API_BASE_URL,
            timeout=30.0,
            follow_redirects=True,
            headers={"Accept": "application/json"},
        )

    # -- auth ---------------------------------------------------------------

    def _refresh(self, force: bool = False) -> bool:
        """Exchange refresh token for a new access token.

        Thread-safe (in-process lock) AND process-safe (fcntl lock file), so
        two server instances can never consume the same rotated token.
        On rejection, reloads .env once — if another process rotated the
        token already, the persisted newer token is used instead of failing.
        """
        with self._lock:
            if self._access_token and not force:
                return True
            if not self._refresh_token:
                self._last_refresh_error = "no refresh token configured"
                return False
            # Cross-process lock: only one refresher at a time system-wide.
            try:
                lock_fd = os.open(str(_LOCK_PATH), os.O_CREAT | os.O_RDWR, 0o600)
            except OSError:
                lock_fd = None
            try:
                if lock_fd is not None:
                    fcntl.flock(lock_fd, fcntl.LOCK_EX)
                return self._refresh_locked(force)
            finally:
                if lock_fd is not None:
                    try:
                        fcntl.flock(lock_fd, fcntl.LOCK_UN)
                        os.close(lock_fd)
                    except OSError:
                        pass

    def _refresh_locked(self, force: bool) -> bool:
        for attempt in range(2):
            try:
                resp = self._client.post(
                    "/auth/refresh/",
                    json={"refresh": self._refresh_token},
                )
            except httpx.HTTPError as exc:
                self._last_refresh_error = f"request failed: {exc}"
                logger.warning("Token refresh request failed: %s", exc)
                return False
            if resp.status_code == 200:
                try:
                    data = resp.json()
                except ValueError:
                    self._last_refresh_error = "refresh response not JSON"
                    return False
                access = data.get("access") or data.get("access_token")
                if not access:
                    self._last_refresh_error = "refresh response missing access token"
                    return False
                self._access_token = access
                new_refresh = data.get("refresh")
                if new_refresh and new_refresh != self._refresh_token:
                    self._refresh_token = new_refresh
                    self._persist_refresh_token(new_refresh)
                self._last_refresh_error = None
                return True
            # Rejected (401 token_not_valid etc). If our in-memory token is
            # stale because ANOTHER process rotated it, .env holds the newer
            # one — reload and retry once.
            detail = ""
            try:
                detail = resp.json().get("detail", "")
            except ValueError:
                pass
            self._last_refresh_error = f"HTTP {resp.status_code}: {detail}"
            logger.warning("Token refresh rejected: HTTP %s %s", resp.status_code, detail)
            if attempt == 0:
                env_token = self._load_refresh_token_from_env()
                if env_token and env_token != self._refresh_token:
                    logger.info("Reloaded rotated refresh token from .env")
                    self._refresh_token = env_token
                    continue
            return False
        return False

    def _load_refresh_token_from_env(self) -> str | None:
        """Read the current refresh token straight from .env."""
        try:
            text = _ENV_PATH.read_text()
            m = re.search(r"^HRM_AGENT_REFRESH_TOKEN=(.+)$", text, re.M)
            return m.group(1).strip() if m else None
        except OSError:
            return None

    def token_status(self) -> dict:
        """Diagnostics for hr_ping: expiry + last refresh error."""
        status = {
            "refresh_token_configured": bool(self._refresh_token),
            "access_token_active": bool(self._access_token),
            "last_refresh_error": self._last_refresh_error,
        }
        exp = _jwt_exp(self._refresh_token)
        if exp:
            status["refresh_expires_at"] = datetime.fromtimestamp(
                exp, tz=timezone.utc
            ).isoformat()
            status["refresh_days_remaining"] = round(
                (exp - time.time()) / 86400, 1
            )
        return status

    def _persist_refresh_token(self, token: str) -> None:
        """Atomically write the rotated refresh token back into .env.

        Write-temp-then-rename so a crash mid-write can never leave a
        truncated/corrupt token behind.
        """
        try:
            text = _ENV_PATH.read_text()
            if re.search(r"^HRM_AGENT_REFRESH_TOKEN=.*$", text, re.M):
                text = re.sub(
                    r"^HRM_AGENT_REFRESH_TOKEN=.*$",
                    f"HRM_AGENT_REFRESH_TOKEN={token}",
                    text,
                    flags=re.M,
                )
            else:
                text += f"\nHRM_AGENT_REFRESH_TOKEN={token}\n"
            fd, tmp = tempfile.mkstemp(dir=str(BASE_DIR), suffix=".env.tmp")
            try:
                with os.fdopen(fd, "w") as f:
                    f.write(text)
                os.replace(tmp, _ENV_PATH)
            except OSError:
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
        except OSError:
            pass

    def _headers(self) -> dict:
        return {"Authorization": f"Bearer {self._access_token}"}

    # -- requests -----------------------------------------------------------

    def request(self, method: str, path: str, params=None, json=None, files=None):
        """Call an API endpoint with auth, retry and structured errors."""
        method = method.upper()
        url = path if path.startswith("/") else f"/{path}"

        if not self._access_token:
            self._refresh()
        if not self._access_token:
            return _error("Not authenticated: no valid agent token")

        last_exc = None
        for attempt in range(_MAX_RETRIES):
            try:
                resp = self._client.request(
                    method,
                    url,
                    params=params,
                    json=json,
                    files=files,
                    headers=self._headers(),
                )
            except httpx.TimeoutException as exc:
                last_exc = exc
                logger.warning("API timeout %s %s (attempt %d)", method, url, attempt + 1)
            except httpx.TransportError as exc:
                last_exc = exc
                logger.warning("API transport error %s %s: %s", method, url, exc)
            else:
                if resp.status_code == 401 and attempt == 0:
                    # Token expired — force a real refresh, not a no-op.
                    self._access_token = None
                    if self._refresh(force=True):
                        continue
                    return _error("Authentication failed: token refresh rejected")
                if resp.status_code == 401 and attempt > 0:
                    return _error("Authentication failed after token refresh")
                return _format_response(resp)
            if attempt < _MAX_RETRIES - 1:
                time.sleep(_RETRY_BACKOFF * (attempt + 1))

        return _error(f"API unreachable after {_MAX_RETRIES} attempts: {last_exc}")

    def get(self, path, params=None):
        return self.request("GET", path, params=params)

    def post(self, path, json=None):
        return self.request("POST", path, json=json)

    def put(self, path, json=None):
        return self.request("PUT", path, json=json)

    def patch(self, path, json=None):
        return self.request("PATCH", path, json=json)

    def delete(self, path):
        return self.request("DELETE", path)


def _jwt_exp(token: str) -> float | None:
    """Decode the exp claim from a JWT without verifying the signature."""
    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        return json.loads(base64.urlsafe_b64decode(payload)).get("exp")
    except (IndexError, ValueError, KeyError):
        return None


def _error(message: str) -> dict:
    return {"status": 0, "ok": False, "body": {"error": message}}


def _format_response(resp: httpx.Response) -> dict:
    """Normalize a DRF response into a tool-friendly dict."""
    try:
        body = resp.json()
    except ValueError:
        # HTML error pages (404/500 debug) — keep a short excerpt, not the
        # whole document, so tool results stay small.
        text = resp.text
        body = {"error": f"HTTP {resp.status_code} non-JSON response", "excerpt": text[:500]}
    return {
        "status": resp.status_code,
        "ok": resp.is_success,
        "body": body,
    }


client = HRMAPIClient()
