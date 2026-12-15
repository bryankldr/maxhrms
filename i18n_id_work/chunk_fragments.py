#!/usr/bin/env python3
"""Split emptied .po entries into translator-sized fragment files."""
import json
import re
from pathlib import Path

BE = Path("/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0")
WORK = BE / "i18n_id_work"
CHUNK = 600  # entries per fragment


def chunk(tag):
    manifest = json.loads((WORK / f"{tag}_manifest.json").read_text())
    entries = manifest["entries"]
    frag_dir = WORK / "fragments" / tag
    frag_dir.mkdir(parents=True, exist_ok=True)

    # remove stale fragments
    for f in frag_dir.glob("*.po"):
        f.unlink()

    n = 0
    for start in range(0, len(entries), CHUNK):
        part = entries[start : start + CHUNK]
        n += 1
        fname = f"part{n:02d}.po"
        (frag_dir / fname).write_text(
            "\n\n".join(part) + "\n", encoding="utf-8"
        )
    print(f"[{tag}] {len(entries)} entries -> {n} fragments of ~{CHUNK}")


chunk("django")
chunk("djangojs")
