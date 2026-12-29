#!/usr/bin/env python3
"""Import KDE Swedish trunk6 GUI and documentation PO files into TMX.

Requires polib. Archives are pinned to the same KDE localization commit.
"""
import argparse
import collections
import io
import json
import re
import tarfile
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

import polib

REV = "32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2"
BASE = "https://invent.kde.org/api/v4/projects/localization%2Fl10n-sv/repository/archive.tar.gz"
INVALID = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


def xml(s):
    if INVALID.search(s):
        raise ValueError("Invalid XML character")
    return escape(s).replace("\n", "&#10;").replace("\r", "&#13;").replace("\t", "&#9;")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gui-archive")
    parser.add_argument("--doc-archive")
    parser.add_argument("--output", default="sv-kde.tmx")
    parser.add_argument("--stats", default="kde-import-stats.json")
    args = parser.parse_args()
    stats = {"revision": REV, "scope": {}}
    with open(args.output, "w", encoding="utf-8", newline="\n") as out:
        out.write('<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4">\n'
                  '<header creationtool="KDE PO importer" creationtoolversion="1" datatype="PlainText" '
                  'segtype="sentence" adminlang="en" srclang="en" o-tmf="gettext">'
                  '<note>KDE Swedish trunk6 GUI and documentation; fuzzy units are marked.</note></header>\n<body>\n')
        for scope, folder, archive in [("gui", "messages", args.gui_archive), ("doc", "docmessages", args.doc_archive)]:
            if archive:
                data = open(archive, "rb")
            else:
                data = io.BytesIO(urllib.request.urlopen(f"{BASE}?sha={REV}&path=trunk6/{folder}").read())
            counts = collections.Counter()
            with data, tarfile.open(fileobj=data, mode="r|gz") as tar:
                for member in tar:
                    if not member.isfile() or not member.name.endswith(".po"):
                        continue
                    path = member.name.split(f"/trunk6/{folder}/", 1)[-1]
                    if path == member.name:
                        continue
                    counts["catalogs"] += 1
                    raw = tar.extractfile(member).read()
                    try:
                        source = raw.decode("utf-8-sig")
                        # KDE occasionally has unquoted continuations in obsolete entries.
                        blocks = re.split(r"\n[ \t]*\n", source)
                        source = "\n\n".join(b for b in blocks if not re.search(r"^#~ msgid ", b, re.M))
                        po = polib.pofile(source, wrapwidth=0)
                    except Exception as exc:
                        raise ValueError(f"Cannot parse {path}") from exc
                    for e in po:
                        if e.obsolete or not e.msgid:
                            continue
                        counts["messages"] += 1
                        if e.msgid_plural:
                            pairs = [(e.msgid if int(i) == 0 else e.msgid_plural, value, str(i))
                                     for i, value in sorted(e.msgstr_plural.items(), key=lambda p: int(p[0]))]
                        else:
                            pairs = [(e.msgid, e.msgstr, "")]
                        if not any(v for _, v, _ in pairs):
                            counts["untranslated_messages"] += 1
                        if e.fuzzy:
                            counts["fuzzy_messages"] += 1
                        for source, target, plural in pairs:
                            if not target:
                                continue
                            props = [("project", "kde:" + path.rsplit(".po", 1)[0]),
                                     ("x-kde-scope", scope)]
                            if e.msgctxt:
                                props.append(("x-gettext-context", e.msgctxt))
                            if plural:
                                props.append(("x-gettext-plural-index", plural))
                            if e.fuzzy:
                                props.append(("x-gettext-fuzzy", "true"))
                            out.write("<tu>")
                            for key, value in props:
                                out.write(f'<prop type="{key}">{xml(value)}</prop>')
                            out.write(f'<tuv xml:lang="en"><seg>{xml(source)}</seg></tuv>'
                                      f'<tuv xml:lang="sv"><seg>{xml(target)}</seg></tuv></tu>\n')
                            counts["units"] += 1
                            if e.fuzzy:
                                counts["fuzzy_units"] += 1
            stats["scope"][scope] = dict(counts)
        out.write("</body>\n</tmx>\n")
    Path(args.stats).write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
