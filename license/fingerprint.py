"""Machine fingerprint for license binding.

machine_fp = sha256(install_id + "|" + hardware_id)

install_id  — random UUID persisted in LICENSE_DIR/install_id.
              Stable across restarts, container rebuilds and app updates
              (as long as the license dir / data volume persists).
hardware_id — best-effort OS hardware identifier:
              Windows → HKLM\\SOFTWARE\\Microsoft\\Cryptography\\MachineGuid
              Linux   → /etc/machine-id (fallback /var/lib/dbus/machine-id)
              other   → platform.node()
"""

import hashlib
import os
import platform
import uuid


def license_dir():
    """Directory holding license state. Persistent across deploys."""
    from django.conf import settings

    custom = getattr(settings, "LICENSE_DIR", None)
    if custom:
        return custom
    from django.conf import settings as s

    return os.path.join(s.MEDIA_ROOT, "license")


def _install_id_path():
    return os.path.join(license_dir(), "install_id")


def get_install_id() -> str:
    """Return the persistent installation UUID, creating it on first call."""
    path = _install_id_path()
    try:
        with open(path, "r", encoding="utf-8") as fh:
            value = fh.read().strip()
            if value:
                return value
    except OSError:
        pass
    value = uuid.uuid4().hex
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(value)
    return value


def _hardware_id_windows() -> str:
    try:
        import winreg

        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Cryptography",
            0,
            winreg.KEY_READ | winreg.KEY_WOW64_64KEY,
        ) as key:
            value, _ = winreg.QueryValueEx(key, "MachineGuid")
            return str(value)
    except Exception:
        return ""


def _hardware_id_linux() -> str:
    for path in ("/etc/machine-id", "/var/lib/dbus/machine-id"):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                value = fh.read().strip()
                if value:
                    return value
        except OSError:
            continue
    return ""


def get_hardware_id() -> str:
    if os.name == "nt":
        value = _hardware_id_windows()
    else:
        value = _hardware_id_linux()
    return value or platform.node() or "unknown"


def machine_fingerprint() -> str:
    """Full fingerprint bound into license keys: sha256(install_id|hw)."""
    raw = f"{get_install_id()}|{get_hardware_id()}"
    return "sha256:" + hashlib.sha256(raw.encode()).hexdigest()


def fingerprint_short() -> str:
    return machine_fingerprint().split(":", 1)[1][:16]
