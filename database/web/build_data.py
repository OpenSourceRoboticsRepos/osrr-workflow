#!/usr/bin/env python3
"""Convert ../code_available_2015_2026.csv into papers.json for the browser.

Output: a JSON array with one compact record per line. Keys are short to keep
the file small; index.html documents what each key means.

Run from anywhere:  python3 web/build_data.py
"""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'code_available_2015_2026.csv'
OUT = HERE / 'papers.json'

csv.field_size_limit(10**9)


def num(s):
    if not s:
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def split(s):
    return [x.strip() for x in s.split(';') if x.strip()] if s else []


def arnumber(link):
    m = re.search(r'arnumber=(\d+)', link or '')
    return m.group(1) if m else ''


def record(r):
    rec = {
        'v': r['venue'],
        'y': int(r['year']),
        's': r['code_status'],
        't': r['Document Title'],
        'a': r['Authors'],
        'af': r['Author Affiliations'],
        'ab': r['Abstract'],
        'doi': r['DOI'],
        'ar': arnumber(r['PDF Link']),
        'pg': f"{r['Start Page']}–{r['End Page']}" if r['End Page'] else r['Start Page'],
        'vol': r['Volume'],
        'iss': r['Issue'],
        'kw': r['Author Keywords'],
        'it': r['IEEE Terms'],
        'fu': r['Funding Information'],
        'c': num(r['Article Citation Count']),
        'rc': num(r['Reference Count']),
        'u': r['code_url'],
        'ev': r['evidence'],
        'us': r['code_url_source'],
        'rf': r['repo_folder'],
        'cs': r['clone_status'],
        'fk': r.get('fork_url', ''),
        'rd': r['readme_docker'],
        'df': split(r['docker_files']),
        'od': r['own_docker'] == 'True',
        'rr': r['readme_ros'],
        'rv': r['ros_version'],
        'rp': num(r['ros_packages']),
        'rx': r['readme_pixi'],
        'pf': split(r['pixi_files']),
        'pt': split(r['pixi_text']),
    }
    # Drop empty values; the page treats a missing key as empty.
    return {k: v for k, v in rec.items() if v not in ('', None, [], False)}


def main():
    with open(SRC, newline='', encoding='utf-8-sig') as f:
        rows = [record(r) for r in csv.DictReader(f)]
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('[\n')
        f.write(',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows))
        f.write('\n]\n')
    print(f'{len(rows)} papers -> {OUT} ({OUT.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
