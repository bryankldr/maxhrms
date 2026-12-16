"""Vendor tool: generate a signed MAX HRMS license key.

Reads the Ed25519 private key from LICENSE_PRIVATE_KEY_PATH env var or
~/.config/maxhrms/license_private_key.pem. NEVER ship this command's
output key alongside the private key — keys are safe to distribute,
the private key is not.

Examples:
  python manage.py license_generate --type perpetual --customer "PT Maju Jaya"
  python manage.py license_generate --type subscription --customer "PT X" \
      --expires 2027-12-17 --max-users 50 --machine-fp sha256:abc...
  python manage.py license_generate --type trial-key --customer "Eval" \
      --expires 2026-01-17 --install-id <uuid> --hardware-id <hw>
"""

import getpass
import json
import os
import uuid
from datetime import date, datetime, timedelta

from django.core.management.base import BaseCommand, CommandError

from license.fingerprint import machine_fingerprint  # noqa: F401  (doc only)
from license.keys import encode_key, sign_payload

DEFAULT_KEY_PATHS = [
    os.environ.get("LICENSE_PRIVATE_KEY_PATH", ""),
    os.path.expanduser("~/.config/maxhrms/license_private_key.pem"),
]


def _load_private_key():
    for path in DEFAULT_KEY_PATHS:
        if path and os.path.exists(path):
            with open(path, "rb") as fh:
                return fh.read(), path
    raise CommandError(
        "Private key tidak ditemukan. Set LICENSE_PRIVATE_KEY_PATH atau "
        "letakkan di ~/.config/maxhrms/license_private_key.pem"
    )


class Command(BaseCommand):
    help = "Generate a signed MAX HRMS license key (vendor only)."

    def add_arguments(self, parser):
        parser.add_argument("--type", required=True,
                            choices=["perpetual", "subscription", "trial-key"])
        parser.add_argument("--customer", required=True)
        parser.add_argument("--edition", default="standard",
                            choices=["standard", "pro"])
        parser.add_argument("--expires", default=None,
                            help="YYYY-MM-DD (required for subscription/trial-key)")
        parser.add_argument("--max-users", type=int, default=0,
                            help="0 = unlimited")
        parser.add_argument("--max-employees", type=int, default=0,
                            help="0 = unlimited")
        parser.add_argument("--features", default="",
                            help="Comma-separated feature flags")
        parser.add_argument("--grace-days", type=int, default=14)
        parser.add_argument("--machine-fp", default=None,
                            help="sha256:... fingerprint from customer activation page")
        parser.add_argument("--install-id", default=None,
                            help="install_id from customer activation page")
        parser.add_argument("--hardware-id", default=None,
                            help="hardware id — combined with --install-id to compute fp")
        parser.add_argument("--trial", action="store_true",
                            help="Mark as trial license (watermark)")
        parser.add_argument("--output", default=None,
                            help="Write .lic JSON file instead of printing key")
        parser.add_argument("--confirm", action="store_true",
                            help="Skip interactive confirmation")

    def handle(self, *args, **options):
        lic_type = options["type"]
        expires = options["expires"]

        if lic_type in ("subscription", "trial-key") and not expires:
            raise CommandError(f"--type {lic_type} requires --expires YYYY-MM-DD")
        if lic_type == "perpetual" and expires:
            self.stderr.write("Note: perpetual ignores --expires (set to null).")

        # Resolve machine binding
        machine_fp = options["machine_fp"]
        install_id = options["install_id"]
        hardware_id = options["hardware_id"]
        if not machine_fp and install_id and hardware_id:
            import hashlib

            raw = f"{install_id}|{hardware_id}"
            machine_fp = "sha256:" + hashlib.sha256(raw.encode()).hexdigest()

        payload = {
            "v": 1,
            "kid": uuid.uuid4().hex,
            "type": lic_type,
            "customer": options["customer"],
            "edition": options["edition"],
            "issued_at": date.today().isoformat(),
            "expires_at": expires if lic_type != "perpetual" else None,
            "grace_days": options["grace_days"],
            "max_users": options["max_users"],
            "max_employees": options["max_employees"],
            "features": [f.strip() for f in options["features"].split(",") if f.strip()],
            "machine_fp": machine_fp,
            "install_id": install_id,
            "trial": bool(options["trial"]),
        }

        self.stdout.write("License payload:")
        self.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False))

        if not options["confirm"]:
            ans = input("\nTanda tangani & generate key? [y/N] ").strip().lower()
            if ans != "y":
                raise CommandError("Dibatalkan.")

        private_pem, key_path = _load_private_key()
        signature = sign_payload(payload, private_pem)
        key_text = encode_key(payload, signature)

        if options["output"]:
            doc = {"payload": payload, "signature": signature}
            with open(options["output"], "w", encoding="utf-8") as fh:
                json.dump(doc, fh, indent=2, ensure_ascii=False)
            self.stdout.write(self.style.SUCCESS(f".lic written → {options['output']}"))
        else:
            self.stdout.write("\n" + "=" * 60)
            self.stdout.write("LICENSE KEY (paste di halaman aktivasi):")
            self.stdout.write("=" * 60)
            self.stdout.write(key_text)
            self.stdout.write("\n" + "=" * 60)
        self.stderr.write(f"(signed with {key_path})")
