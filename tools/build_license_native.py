#!/usr/bin/env python3
"""Build a distribution-ready, native-compiled copy of the ``license/`` package.

Ships the secret-bearing licensing logic as compiled extension modules
(``.so`` on Linux, ``.pyd`` on Windows) instead of readable Python source, so
the verification/state-machine code cannot be read or patched as text.

Modules compiled to native (the "core"):
    keys.py         — Ed25519 sign/verify, key encode/decode
    services.py     — license state machine, activate(), compute_status()
    state.py        — HMAC-signed state.json load/save
    fingerprint.py  — install_id + machine fingerprint
    middleware.py   — LicenseMiddleware request gate

Everything else in ``license/`` (models, views, urls, context_processors,
sidebar, migrations, templates, …) stays as normal Python — it contains no
secret logic and Django needs it introspectable.

Usage
-----
    python tools/build_license_native.py [OUTPUT_DIR]

    # default: dist/license_native/
    # The output ``license/`` dir replaces the source one in the release tree.
    # The compiled .so/.pyd is platform + Python-version specific — run this
    # script on each target OS (Linux for Docker/native, Windows for portable).

Notes
-----
* Requires ``nuitka`` in the same environment (``pip install nuitka``) and a C
  compiler (gcc/clang on Linux, MSVC/MinGW on Windows).
* Development keeps using readable ``license/`` source; only release artifacts
  get the native build.
* Honest limit: ``settings/base.py`` still registers ``LicenseMiddleware`` as
  editable source, so a determined attacker can remove that one line. The
  compiled core protects the *logic*; it does not make the app un-crackable.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LICENSE_SRC = ROOT / "license"
DEFAULT_OUT = ROOT / "dist" / "license_native"

# Secret-bearing modules compiled to native extensions.
CORE_MODULES = ["keys", "services", "state", "fingerprint", "middleware"]

# Suffixes Nuitka may emit per platform.
_NAT_SUFFIXES = (".so", ".pyd")


def _nuitka_compile(py_file: Path, work: Path) -> Path:
    """Compile ``py_file`` with Nuitka --module; return the produced .so/.pyd."""
    out_dir = work / py_file.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, "-m", "nuitka",
        "--module",
        f"--output-dir={out_dir}",
        "--remove-output",
        str(py_file),
    ]
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)
    natives = [p for p in out_dir.iterdir() if p.suffix in _NAT_SUFFIXES]
    if not natives:
        raise SystemExit(f"Nuitka produced no native module for {py_file}")
    return natives[0]


def main() -> int:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_OUT
    stage = out_dir / "license"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    # 1. Copy the full source package (keeps .py for non-core modules,
    #    templates, migrations, __init__, etc.).
    shutil.copytree(LICENSE_SRC, stage)
    # Drop any stale caches/source-control noise from the staged copy.
    shutil.rmtree(stage / "__pycache__", ignore_errors=True)
    print(f"staged source license/ -> {stage}")

    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        for mod in CORE_MODULES:
            src_py = LICENSE_SRC / f"{mod}.py"
            if not src_py.exists():
                print(f"  ! {mod}.py missing, skipped")
                continue
            native = _nuitka_compile(src_py, work)
            # Place the native module inside the staged package and remove
            # the readable source so only the compiled form ships.
            shutil.copy2(native, stage / native.name)
            (stage / f"{mod}.py").unlink(missing_ok=True)
            print(f"  {mod}: {native.name} (source removed)")

    print("\nDone. Release tree needs:")
    print(f"  cp -r {stage}  <release>/license")
    print("\nCompiled modules ship as native extensions; the rest stay Python.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
