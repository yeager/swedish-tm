#!/usr/bin/env python3
"""Export advisory live DDTP comparisons, without asserting publication."""
import argparse
import json
import sqlite3
from pathlib import Path
import xml.etree.ElementTree as ET
from import_ddtp_sv import digest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--database', type=Path, required=True)
    p.add_argument('--output', type=Path, default=Path('sv-ddtp-live-advisory.tmx'))
    a = p.parse_args()
    units, packages = {}, set()
    with sqlite3.connect(a.database.resolve().as_uri() + '?mode=ro', uri=True) as db:
        for (raw,) in db.execute("SELECT evidence FROM comparisons WHERE verdict='equivalent'"):
            e = json.loads(raw)
            r, q = e['snapshot'], e['qa']
            source = digest(r['original_short'], r['original_long'])
            target = digest(r['candidate_short'], r['candidate_long'])
            if not (e.get('verdict') == 'equivalent' and source == e['source_sha256']
                    and target == e['candidate_sha256'] and q.get('all_five_reports_current')
                    and not q.get('lint_errors')):
                continue
            packages.add(r['package'])
            for field in ('short', 'long'):
                pair = r['original_' + field], r['candidate_' + field]
                if all(x.strip() for x in pair):
                    units.setdefault(pair, set()).add(r['package'])
    root = ET.Element('tmx', version='1.4')
    ET.SubElement(root, 'header', creationtool='import_ddtp_live_sv.py', creationtoolversion='1',
                  segtype='block', adminlang='en', srclang='en', datatype='PlainText')
    body = ET.SubElement(root, 'body')
    for (en, sv), names in sorted(units.items()):
        tu = ET.SubElement(body, 'tu', tuid=digest(en, sv))
        ET.SubElement(tu, 'prop', type='x-ddtp-package').text = ', '.join(sorted(names))
        ET.SubElement(tu, 'prop', type='x-review-status').text = 'local-model-equivalent; live-snapshot; publication-not-asserted'
        for lang, text in [('en', en), ('sv', sv)]:
            tuv = ET.SubElement(tu, 'tuv', {'{http://www.w3.org/XML/1998/namespace}lang': lang})
            ET.SubElement(tuv, 'seg').text = text
    ET.indent(root, space='  ')
    ET.ElementTree(root).write(a.output, encoding='utf-8', xml_declaration=True)
    print(json.dumps({'packages': len(packages), 'translation_units': len(units)}))

if __name__ == '__main__':
    main()
