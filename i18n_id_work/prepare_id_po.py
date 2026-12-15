#!/usr/bin/env python3
"""Prepare Indonesian .po files for Horilla backend.

Reads horilla/locale/en/LC_MESSAGES/{django,djangojs}.po, strips fuzzy flags
and empties every msgstr, then writes per-app fragment files for translators.
A manifest JSON records which source entry each fragment entry belongs to.
"""
import json
import re
import sys
from pathlib import Path

BE = Path("/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0")
LOCALE = BE / "horilla" / "locale"
WORK = BE / "i18n_id_work"
FRAG_DIR = WORK / "fragments"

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


def split_entries(text):
    """Split .po text into (header_entry, [entry_blocks])."""
    blocks = re.split(r"\n\n+", text.strip())
    return blocks


def entry_key(block):
    """(msgctxt, msgid) identity of an entry block."""
    ctxt = re.search(r'^msgctxt "((?:[^"\\]|\\.)*)"', block, re.M)
    mid = re.search(r'^msgid "((?:[^"\\]|\\.)*)"', block, re.M)
    return (ctxt.group(1) if ctxt else "", mid.group(1) if mid else "")


def app_of(block):
    m = re.search(r"#:\s*([^\s:]+\.py):(\d+)", block)
    if not m:
        return "misc"
    return m.group(1).split("/")[0]


def strip_fuzzy(block):
    out = []
    for line in block.split("\n"):
        if line.startswith("#,"):
            flags = [f.strip() for f in line[2:].split(",") if f.strip()]
            flags = [f for f in flags if f != "fuzzy"]
            if flags:
                out.append("#, " + ", ".join(flags))
            # else drop the flag line entirely
        else:
            out.append(line)
    return "\n".join(out)


def empty_msgstrs(block):
    """Replace every msgstr statement (with continuations) by an empty one."""
    lines = block.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(msgstr(?:\[(\d+)\])?) ", line)
        if m:
            idx = m.group(2)
            out.append(f"msgstr[{idx}] \"\"" if idx is not None else 'msgstr ""')
            i += 1
            # skip continuation string lines belonging to this msgstr
            while i < len(lines) and lines[i].startswith('"'):
                i += 1
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def process(po_path, tag):
    text = po_path.read_text(encoding="utf-8")
    blocks = split_entries(text)
    header, entries = blocks[0], blocks[1:]

    manifest = []  # {app, idx_in_entries}
    frag_entries = {}  # app -> list of emptied blocks
    kept = []  # emptied blocks in original order (for skeleton file)

    real_idx = 0
    for block in entries:
        # skip obsolete entries entirely
        stripped = "\n".join(
            l for l in block.split("\n") if not l.startswith("#~")
        )
        if not re.search(r'^msgid ".+"', stripped, re.M):
            continue
        app = app_of(stripped)
        emptied = empty_msgstrs(strip_fuzzy(stripped))
        kept.append(emptied)
        frag_entries.setdefault(app, []).append(emptied)
        manifest.append({"app": app, "pos": real_idx})
        real_idx += 1

    # write per-app fragments (numbered to preserve order)
    frag_dir = FRAG_DIR / tag
    frag_dir.mkdir(parents=True, exist_ok=True)
    frag_map = {}
    for app, blocks_ in frag_entries.items():
        safe = re.sub(r"[^A-Za-z0-9_]+", "_", app).strip("_") or "misc"
        fname = f"{safe}.po"
        # avoid collisions
        base, n = fname, 1
        while fname in frag_map.values():
            n += 1
            fname = f"{base[:-3]}_{n}.po"
        frag_map[app] = fname
        (frag_dir / fname).write_text("\n\n".join(blocks_) + "\n", encoding="utf-8")

    # write skeleton id .po (header + emptied entries in original order)
    out_dir = LOCALE / "id" / "LC_MESSAGES"
    out_dir.mkdir(parents=True, exist_ok=True)
    skeleton = ID_HEADER + "\n\n" + "\n\n".join(kept) + "\n"
    (out_dir / f"{tag}.po").write_text(skeleton, encoding="utf-8")

    # manifest for merge: fragment app -> ordered list of emptied-block index
    # We identify entries by position in 'kept'.
    pos_of_app = {}
    for i, b in enumerate(kept):
        pos_of_app.setdefault(app_of(b), []).append(i)
    manifest_out = {
        "entries": kept,  # emptied blocks in original order
        "app_of_pos": {str(i): app for i, app in
                       ((i, app_of(b)) for i, b in enumerate(kept))},
        "frag_file": frag_map,
    }
    (WORK / f"{tag}_manifest.json").write_text(
        json.dumps(manifest_out, ensure_ascii=False), encoding="utf-8")

    total = len(kept)
    print(f"[{tag}] {total} entries -> {len(frag_entries)} app fragments")
    for app, n in sorted(
        ((a, len(v)) for a, v in frag_entries.items()), key=lambda x: -x[1]
    )[:15]:
        print(f"    {n:5d}  {app}  -> {frag_map[app]}")


def main():
    FRAG_DIR.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    process(LOCALE / "en" / "LC_MESSAGES" / "django.po", "django")
    process(LOCALE / "en" / "LC_MESSAGES" / "djangojs.po", "djangojs")


if __name__ == "__main__":
    main()
