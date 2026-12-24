"""License state machine and activation logic."""

import time
from datetime import datetime, timezone

from django.conf import settings
from django.utils import timezone as djtz

from . import state as state_store
from .fingerprint import machine_fingerprint
from .keys import decode_key, verify_signature

TRIAL = "trial"
TRIAL_EXPIRING = "trial_expiring"
TRIAL_EXPIRED = "trial_expired"
TRIAL_GRACE = "trial_grace"
TRIAL_LOCKED = "trial_locked"
ACTIVE = "active"
EXPIRING = "expiring"
EXPIRED_GRACE = "expired_grace"
LOCKED = "locked"

# States where the app remains fully usable (with warnings).
PASS_STATES = {TRIAL, TRIAL_EXPIRING, ACTIVE, EXPIRING, TRIAL_GRACE, EXPIRED_GRACE}
# States where only /license/ etc. are reachable.
BLOCK_STATES = {TRIAL_EXPIRED, TRIAL_LOCKED, LOCKED}


def _trial_days() -> int:
    return int(getattr(settings, "LICENSE_TRIAL_DAYS", 30))


def _grace_days(payload: dict | None) -> int:
    if payload:
        try:
            return int(payload.get("grace_days", 14))
        except (TypeError, ValueError):
            pass
    return int(getattr(settings, "LICENSE_GRACE_DAYS", 14))


def _parse_ts(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value, tz=timezone.utc)
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def _days_until(ts) -> float | None:
    if ts is None:
        return None
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    return (ts - djtz.now()).total_seconds() / 86400


def _db_trial_started_at():
    """trial_started_at anchored in the DB (survives state.json deletion)."""
    try:
        from .models import LicenseTrialAnchor

        return LicenseTrialAnchor.anchor().trial_started_at
    except Exception:
        return None


def _set_db_trial_started_at(ts) -> None:
    try:
        from .models import LicenseTrialAnchor

        obj = LicenseTrialAnchor.anchor()
        if obj.trial_started_at != ts:
            obj.trial_started_at = ts
            obj.save(update_fields=["trial_started_at", "updated_at"])
    except Exception:
        pass


def _effective_trial_start(state: dict):
    """Earliest known trial start across state.json and the DB anchor.

    Anchoring in the DB means deleting ``media/license/state.json`` cannot
    reset the trial — the earliest timestamp wins and is written back to both
    stores. Wiping the DB to reset also destroys all business data.
    """
    db_ts = _db_trial_started_at()
    candidates = [t for t in (state.get("trial_started_at"), db_ts) if t]
    if not candidates:
        return None
    earliest = min(candidates)
    if state.get("trial_started_at") != earliest:
        state["trial_started_at"] = earliest
    if db_ts != earliest:
        _set_db_trial_started_at(earliest)
    return earliest


def compute_status(state: dict) -> dict:
    """Return {state, days_left, payload, warnings[]} for current state."""
    warnings = []
    state = state_store.touch_seen(state)
    state_store.ensure_trial_started(state)

    if state.get("clock_rollback"):
        return {
            "state": LOCKED,
            "days_left": 0,
            "payload": None,
            "warnings": ["clock_rollback"],
        }

    license_payload = state.get("license")
    # Re-verify the Ed25519 signature on every evaluation. A forged state.json
    # (valid HMAC but bad/missing signature) must never grant "active" — the
    # payload is only trusted when it still verifies against the vendor key.
    if license_payload and not verify_signature(
        license_payload, state.get("signature") or ""
    ):
        license_payload = None

    if license_payload:
        # --- Licensed path ---
        if state.get("hardware_changed"):
            warnings.append("hardware_changed")
        expires = _parse_ts(license_payload.get("expires_at"))
        days = _days_until(expires)
        grace = _grace_days(license_payload)
        if expires is None:
            return {"state": ACTIVE, "days_left": None, "payload": license_payload,
                    "warnings": warnings}
        if days is not None and days > 30:
            return {"state": ACTIVE, "days_left": days, "payload": license_payload,
                    "warnings": warnings}
        if days is not None and days > 0:
            return {"state": EXPIRING, "days_left": days, "payload": license_payload,
                    "warnings": warnings}
        if days is not None and days > -grace:
            return {"state": EXPIRED_GRACE, "days_left": max(days, 0),
                    "payload": license_payload, "warnings": warnings}
        return {"state": LOCKED, "days_left": 0, "payload": license_payload,
                "warnings": warnings}

    # --- Trial path (no license key) ---
    started = _effective_trial_start(state)
    elapsed_days = (time.time() - started) / 86400 if started else 0
    remaining = _trial_days() - elapsed_days
    if remaining > 7:
        return {"state": TRIAL, "days_left": remaining, "payload": None,
                "warnings": warnings}
    if remaining > 0:
        return {"state": TRIAL_EXPIRING, "days_left": remaining, "payload": None,
                "warnings": warnings}
    if remaining > -_grace_days(None):
        return {"state": TRIAL_GRACE, "days_left": max(remaining, 0), "payload": None,
                "warnings": warnings}
    return {"state": TRIAL_LOCKED, "days_left": 0, "payload": None,
            "warnings": warnings}


def get_status() -> dict:
    state = state_store.load_state()
    status = compute_status(state)
    status["state_obj"] = state
    return status


def license_required() -> bool:
    return bool(getattr(settings, "LICENSE_REQUIRED", True))


def activate(key_text: str) -> dict:
    """Verify + store a license key. Returns {ok, error?, payload?}."""
    try:
        payload, signature = decode_key(key_text)
    except ValueError as exc:
        return {"ok": False, "error": str(exc)}

    if not verify_signature(payload, signature):
        return {"ok": False, "error": "Signature tidak valid — key palsu atau rusak."}

    # Machine binding check.
    # payload.install_id  → identifies the installation (survives hw changes)
    # payload.machine_fp  → sha256(install_id|hardware_id) at issuance time
    from .fingerprint import get_install_id

    expected_iid = payload.get("install_id")
    current_iid = get_install_id()
    current_fp = machine_fingerprint()
    hardware_changed = False

    if expected_iid and expected_iid != current_iid:
        return {
            "ok": False,
            "error": "License ini diterbitkan untuk instalasi lain "
            "(ID mesin berbeda). Minta key baru dari vendor.",
        }

    expected_fp = payload.get("machine_fp")
    if expected_fp and expected_fp != current_fp:
        # Same install_id but hardware fingerprint drifted
        # (RAM/CPU/motherboard diganti, atau OS reinstall).
        # Allow activation but flag HARDWARE_CHANGED for admin awareness.
        hardware_changed = True

    state = state_store.load_state()
    state["license"] = payload
    state["signature"] = signature
    state["activated_at"] = time.time()
    state["hardware_changed"] = hardware_changed
    state_store.save_state(state)

    # Persist signed .lic alongside state for audit/backup
    import json as _json

    lic = {"payload": payload, "signature": signature}
    path = state_store.license_file_path()
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        _json.dump(lic, fh)

    return {"ok": True, "payload": payload, "hardware_changed": hardware_changed}


def deactivate() -> None:
    state = state_store.load_state()
    state["license"] = None
    state["signature"] = None
    state["activated_at"] = None
    state["hardware_changed"] = False
    state_store.save_state(state)
