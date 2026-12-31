#!/usr/bin/env python3
"""Build a Swedish DDTP TMX from hash-bound, locally compared signed QA batches."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

def digest(a, b):
    return hashlib.sha256((a + '\n' + b).encode()).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--qa', type=Path, required=True, help='Directory of signed QA batches for one release')
    parser.add_argument('--checks', type=Path, required=True, help='Semantic comparison JSONL')
    parser.add_argument('--release', required=True, help='SHA256 of signed Release')
    parser.add_argument('--output', type=Path, default=Path('sv-ddtp.tmx'))
    args = parser.parse_args()
    checks = {}
    for line in args.checks.read_text().splitlines():
        try:
            r = json.loads(line)
            key = tuple(r[k] for k in ('package','source_sha256','candidate_sha256'))
            checks[key] = r
        except (ValueError, KeyError):
            continue
    units = {}
    packages = set()
    for report in sorted(args.qa.glob('DDTP-signed-qa-inventory-*-alla-granskningar.json')):
        batch = report.with_name(report.name.replace('-alla-granskningar.json', '.json'))
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if hashlib.sha256(raw).hexdigest() != qa['batch_sha256']:
            raise ValueError(f'Batch hash mismatch: {batch.name}')
        tools = {r['package']: r for r in qa['rows']}
        for row in json.loads(raw):
            if row.get('release_sha256') != args.release:
                continue
            source = digest(row['original_short'], row['original_long'])
            target = digest(row['candidate_short'], row['candidate_long'])
            q = tools.get(row['package'], {})
            check = checks.get((row['package'], source, target), {})
            if not (source == row.get('source_sha256') == q.get('source_sha256')
                    and target == q.get('candidate_sha256') and q.get('all_five_reports_current')
                    and not q.get('lint_errors') and check.get('status') == 'equivalent'):
                continue
            packages.add(row['package'])
            for field in ('short','long'):
                en, sv = row['original_' + field], row['candidate_' + field]
                if not en.strip() or not sv.strip():
                    continue
                units.setdefault((en, sv), set()).add(row['package'])
    root = ET.Element('tmx', version='1.4')
    ET.SubElement(root, 'header', creationtool='import_ddtp_sv.py', creationtoolversion='1',
                  segtype='block', adminlang='en', srclang='en', datatype='PlainText')
    body = ET.SubElement(root, 'body')
    for (en, sv), names in sorted(units.items()):
        tu = ET.SubElement(body, 'tu', tuid=digest(en, sv))
        ET.SubElement(tu, 'prop', type='x-ddtp-package').text = ', '.join(sorted(names))
        ET.SubElement(tu, 'prop', type='x-ddtp-release-sha256').text = args.release
        ET.SubElement(tu, 'prop', type='x-review-status').text = 'local-model-equivalent; signed-source; five-tool-checked'
        for lang, text in [('en', en), ('sv', sv)]:
            tuv = ET.SubElement(tu, 'tuv', {'{http://www.w3.org/XML/1998/namespace}lang': lang})
            ET.SubElement(tuv, 'seg').text = text
    ET.indent(root, space='  ')
    ET.ElementTree(root).write(args.output, encoding='utf-8', xml_declaration=True)
    print(json.dumps({'packages': len(packages), 'translation_units': len(units), 'release_sha256': args.release}))

if __name__ == '__main__':
    main()
