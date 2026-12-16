"""License state persistence — file-based, tamper-evident.

State lives in LICENSE_DIR/state.json (HMAC-signed with a key derived
from SECRET_KEY + install_id). File-based (not DB) so wiping/restoring
the database cannot reset the trial or erase activation.
"""

import hashlib
import hmac
import json
import os
import time

from django.conf import settings

from .fingerprint import license_dir

STATE_FILE = "state.json"
LICENSE_FILE = "license.lic"


def _state_path():
    return os.path.join(license_dir(), STATE_FILE)


def license_file_path():
    return os.path.join(license_dir(), LICENSE_FILE)


def _hmac_key() -> bytes:
    from .fingerprint import get_install_id

    secret = getattr(settings, "SECRET_KEY", "") or ""
    return hmac.new(
        secret.encode(), f"license-state|{get_install_id()}".encode(), hashlib.sha256
    ).digest()


def _sign(data: bytes) -> str:
    return hmac.new(_hmac_key(), data, hashlib.sha256).hexdigest()


def _default_state() -> dict:
    return {
        "trial_started_at": None,
        "last_seen_at": None,
        "license": None,  # activated payload dict
        "signature": None,
        "activated_at": None,
        "hardware_changed": False,
        "clock_rollback": False,
    }


def load_state() -> dict:
    """Load state; returns defaults when missing/tampered."""
    path = _state_path()
    try:
        with open(path, "r", encoding="utf-8") as fh:
            doc = json.load(fh)
        sig = doc.pop("_hmac", None)
        body = json.dumps(doc, sort_keys=True, separators=(",", "")).encode()
        if not sig or not hmac.compare_digest(sig, _sign(body)):
            return _default_state()
        state = _default_state()
        state.update(doc)
        return state
    except (OSError, json.JSONDecodeError, TypeError):
        return _default_state()


def save_state(state: dict) -> None:
    os.makedirs(license_dir(), exist_ok=True)
    doc = dict(state)
    body = json.dumps(doc, sort_keys=True, separators=(",", "")).encode()
    doc["_hmac"] = _sign(body)
    path = _state_path()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(doc, fh)
    os.replace(tmp, path)


def touch_seen(state: dict) -> dict:
    """Update last_seen_at with clock-rollback detection. Mutates+returns.

    Sets ``_seen_dirty`` when last_seen_at advanced — callers should
    persist via save_state() (throttled) so clock-rollback detection works.
    """
    now = time.time()
    last = state.get("last_seen_at") or 0
    if last and now < last - 300:  # >5min backward jump
        state["clock_rollback"] = True
    new_last = max(now, last)
    if new_last - last > 60:  # persist at most ~once/minute
        state["last_seen_at"] = new_last
        state["_seen_dirty"] = True
    return state


def ensure_trial_started(state: dict) -> dict:
    """Set trial_started_at on first run (server clock)."""
    if not state.get("trial_started_at"):
        state["trial_started_at"] = time.time()
    return state
