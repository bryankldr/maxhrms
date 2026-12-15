#!/usr/bin/env python3
"""Merge translated fragment .po files back into horilla/locale/id/.

Each fragment partNN.po corresponds to a contiguous slice of the emptied
entries recorded in <tag>_manifest.json. Agents were told to preserve entry
order and count, so fragment entries map 1:1 onto manifest positions.
"""
import json
import re
import sys
from pathlib import Path

BE = Path("/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0")
WORK = BE / "i18n_id_work"
LOCALE = BE / "horilla" / "locale"
CHUNK = 600

ID_HEADER = '''#, fuzzy
msgid ""
msgstr ""
"Project-Id-Version: Horilla HR 2.4.0\\n"
"Report-Msgid-Bugs-To: \\n"
"POT-Creation-Date: 2026-11-05 12:04+0530\\n"
"PO-Revision-Date: 2026-12-06 00:00+0000\\n"
"Last-Translator: MAX HRM <noreply@maxhrm.local>\\n"
"Language-Team: Indonesian <id@li.org>\\n"
"Language: id\\n"
"MIME-Version: 1.0\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
"Plural-Forms: nplurals=1; plural=0;\\n"
'''


def split_blocks(text):
    return [b for b in re.split(r"\n\n+", text.strip()) if b.strip()]


def has_msgid(block):
    return re.search(r'^msgid ".+"', block, re.M) is not None


def merge(tag):
    manifest = json.loads((WORK / f"{tag}_manifest.json").read_text())
    entries = manifest["entries"]
    frag_dir = WORK / "fragments" / tag

    parts = sorted(frag_dir.glob("part*.po"))
    if not parts:
        print(f"[{tag}] NO fragments found", file=sys.stderr)
        return False

    # Collect translated blocks in order.
    translated = []
    for p in parts:
        blocks = [b for b in split_blocks(p.read_text(encoding="utf-8"))
                  if has_msgid(b)]
        translated.extend(blocks)

    # Positional mapping: fragment blocks must equal len(entries).
    if len(translated) != len(entries):
        print(
            f"[{tag}] COUNT MISMATCH: {len(translated)} translated vs "
            f"{len(entries)} expected — aborting merge",
            file=sys.stderr,
        )
        return False

    out = ID_HEADER + "\n\n" + "\n\n".join(translated) + "\n"
    out_path = LOCALE / "id" / "LC_MESSAGES" / f"{tag}.po"
    out_path.write_text(out, encoding="utf-8")
    print(f"[{tag}] wrote {out_path} ({len(translated)} entries)")
    return True


ok = merge("django") and merge("djangojs")
sys.exit(0 if ok else 1)
