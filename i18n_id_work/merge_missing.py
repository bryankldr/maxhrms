#!/usr/bin/env python3
"""Append translated django_missing fragments into horilla/locale/id/LC_MESSAGES/django.po."""
import re
import sys
from pathlib import Path

BE = Path("/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0")
FRAG = BE / "i18n_id_work" / "fragments" / "django_missing"
TARGET = BE / "horilla" / "locale" / "id" / "LC_MESSAGES" / "django.po"


def split_blocks(text):
    return [b for b in re.split(r"\n\n+", text.strip()) if b.strip()]


def msgid_of(block):
    m = re.search(r'^msgid ((?:"(?:[^"\\]|\\.)*"\s*)+)$', block, re.M)
    if not m:
        return None
    return "".join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))


def has_filled_msgstr(block):
    # crude: any msgstr line with non-empty content
    return re.search(r'^msgstr(\[\d+\])?\s+"(?!")', block, re.M) or \
           re.search(r'^msgstr(\[\d+\])?\s+""\s*\n"', block, re.M)


def main():
    target_text = TARGET.read_text(encoding="utf-8")
    existing = set()
    for m in re.finditer(r'^msgid ((?:"(?:[^"\\]|\\.)*"\s*)+)$', target_text, re.M):
        existing.add("".join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))))

    new_blocks = []
    skipped = 0
    for frag in sorted(FRAG.glob("miss_part*.po")):
        for b in split_blocks(frag.read_text(encoding="utf-8")):
            mid = msgid_of(b)
            if mid is None or mid in existing:
                skipped += 1
                continue
            new_blocks.append(b)
            existing.add(mid)

    # ensure file ends with newline, append blocks
    if not target_text.endswith("\n"):
        target_text += "\n"
    target_text += "\n" + "\n\n".join(new_blocks) + "\n"
    TARGET.write_text(target_text, encoding="utf-8")
    print(f"appended {len(new_blocks)} entries, skipped {skipped}")


if __name__ == "__main__":
    main()
