#!/usr/bin/env python3
"""Export locally reviewed DDTP candidates separately from signed-source reviews."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from import_ddtp_sv import digest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace', type=Path, required=True)
    p.add_argument('--output', type=Path, default=Path('sv-ddtp-local.tmx'))
    a = p.parse_args()
    evidence = {}
    for report in sorted(a.workspace.glob('DDTP-archive-yeager-reviewed-*-alla-granskningar.json')):
        batch = report.with_name(report.name.replace('-alla-granskningar.json', '.json'))
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if hashlib.sha256(raw).hexdigest() != qa['batch_sha256']:
            raise ValueError(f'Batch hash mismatch: {batch.name}')
        for q in qa['rows']:
            if q.get('all_five_reports_current') and not q.get('lint_errors'):
                evidence[(q['package'], q.get('source_sha256'), q.get('candidate_sha256'))] = True
    rows = json.loads((a.workspace / 'DDTP-archive-verified-for-publication.json').read_text())
    units, packages = {}, set()
    for r in rows:
        source = digest(r['original_short'], r['original_long'])
        target = digest(r['candidate_short'], r['candidate_long'])
        if not (r.get('language_checked') and r.get('second_pass_checked')
                and r.get('live_source_checked') and source == r.get('source_sha256')
                and (r['package'], source, target) in evidence):
            continue
        packages.add(r['package'])
        for field in ('short', 'long'):
            pair = r['original_' + field], r['candidate_' + field]
            if all(x.strip() for x in pair):
                units.setdefault(pair, set()).add(r['package'])
    root = ET.Element('tmx', version='1.4')
    ET.SubElement(root, 'header', creationtool='import_ddtp_local_sv.py', creationtoolversion='1',
                  segtype='block', adminlang='en', srclang='en', datatype='PlainText')
    body = ET.SubElement(root, 'body')
    for (en, sv), names in sorted(units.items()):
        tu = ET.SubElement(body, 'tu', tuid=digest(en, sv))
        ET.SubElement(tu, 'prop', type='x-ddtp-package').text = ', '.join(sorted(names))
        ET.SubElement(tu, 'prop', type='x-review-status').text = 'local-two-pass; live-source-checked; five-tool-checked; publication-not-asserted'
        for lang, text in [('en', en), ('sv', sv)]:
            tuv = ET.SubElement(tu, 'tuv', {'{http://www.w3.org/XML/1998/namespace}lang': lang})
            ET.SubElement(tuv, 'seg').text = text
    ET.indent(root, space='  ')
    ET.ElementTree(root).write(a.output, encoding='utf-8', xml_declaration=True)
    print(json.dumps({'packages': len(packages), 'translation_units': len(units)}))

if __name__ == '__main__':
    main()
