"""License key signing/verification (Ed25519, offline).

Public key is embedded here — verification needs no secret.
The matching private key lives ONLY on the vendor machine
(~/.config/maxhrms/license_private_key.pem or LICENSE_PRIVATE_KEY_PATH)
and is used solely by `manage.py license_generate`.
"""

import base64
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

# Vendor public key (PEM). Private counterpart is never distributed.
VENDOR_PUBLIC_KEY_PEM = """-----BEGIN PUBLIC KEY-----
MCowBQYDK2VwAyEAltvfS7t2uCeFRoWe9nDQmSQbVfXkHB4s8LJ30Gv3lMs=
-----END PUBLIC KEY-----
"""


def _b64e(raw: bytes) -> str:
    # Standard base64 (NOT urlsafe): alphabet has no "-", so the dash
    # grouping in encode_key can never collide with payload/signature data.
    return base64.b64encode(raw).decode().rstrip("=")


def _b64d(text: str) -> bytes:
    pad = "=" * (-len(text) % 4)
    return base64.b64decode(text + pad)


def canonical_json(payload: dict) -> bytes:
    """Deterministic serialization — must match license_generate exactly."""
    return json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()


_PUBLIC_KEY = None


def _vendor_public_key():
    """Load (and cache) the vendor Ed25519 public key — parsed once."""
    global _PUBLIC_KEY
    if _PUBLIC_KEY is None:
        _PUBLIC_KEY = serialization.load_pem_public_key(
            VENDOR_PUBLIC_KEY_PEM.encode()
        )
    return _PUBLIC_KEY


def verify_signature(payload: dict, signature_b64: str) -> bool:
    """Return True when `signature_b64` is a valid Ed25519 signature over
    the canonical JSON of `payload` made by the vendor private key."""
    try:
        public_key = _vendor_public_key()
        if not isinstance(public_key, Ed25519PublicKey):
            return False
        public_key.verify(_b64d(signature_b64), canonical_json(payload))
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False


def sign_payload(payload: dict, private_key_pem: bytes) -> str:
    """Vendor-side signing (used by license_generate command only)."""
    private_key = serialization.load_pem_private_key(private_key_pem, password=None)
    if not isinstance(private_key, Ed25519PrivateKey):
        raise ValueError("Not an Ed25519 private key")
    signature = private_key.sign(canonical_json(payload))
    return _b64e(signature)


def encode_key(payload: dict, signature_b64: str) -> str:
    """Compact paste-able key: b64(payload).b64(signature), dash-grouped."""
    raw = _b64e(canonical_json(payload)) + "." + signature_b64
    grouped = "-".join(raw[i : i + 4] for i in range(0, len(raw), 4))
    return "MHMR-" + grouped


def decode_key(text: str):
    """Parse user input into (payload, signature_b64) or raise ValueError.

    Accepts:
      - compact key string "MHMR-XXXX-...." (dashes optional)
      - raw "b64payload.b64sig"
      - .lic JSON file content {"payload": {...}, "signature": "..."}
    """
    text = (text or "").strip()
    if not text:
        raise ValueError("Kode aktivasi kosong")

    # .lic JSON form
    if text.startswith("{"):
        try:
            doc = json.loads(text)
            payload = doc["payload"]
            sig = doc["signature"]
            if not isinstance(payload, dict) or not isinstance(sig, str):
                raise ValueError("Format .lic tidak valid")
            return payload, sig
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            raise ValueError("File .lic tidak valid") from exc

    # Compact string form — tolerate any dash/space grouping.
    # Payload b64 always starts "eyJ" (JSON object), so a leading "MHMR"
    # marker is unambiguous even after dashes are stripped.
    compact = text.replace("\n", "").replace(" ", "").replace("\t", "")
    if compact.upper().startswith("MHMR"):
        compact = compact[4:]
    compact = compact.replace("-", "")
    if "." not in compact:
        raise ValueError("Kode aktivasi tidak valid (format MHMR-...)")
    payload_b64, sig_b64 = compact.rsplit(".", 1)
    try:
        payload = json.loads(_b64d(payload_b64))
    except Exception as exc:
        raise ValueError("Payload license tidak valid") from exc
    if not isinstance(payload, dict):
        raise ValueError("Payload license bukan objek JSON")
    return payload, sig_b64
