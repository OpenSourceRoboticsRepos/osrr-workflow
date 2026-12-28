#!/usr/bin/env python3
"""Renames the PDFs in ieee_pdfs/ that keep Xplore's file name (the title) to <arnumber>.pdf, as wanted.csv asks.
The file name must match one title, and the PDF's own text (DOI or title) must agree; otherwise it is left and listed."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from common import P
w = pd.read_csv(P('wanted.csv'), dtype=str, keep_default_na=False).reindex(columns=['DOI', 'venue', 'year', 'xplore', 'Document Title', 'save_as'])
flat = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'<[^>]+>|\$', '', s).lower())
D = P('ieee_pdfs'); T = {}
for r in w.to_dict('records'): T.setdefault(flat(r['Document Title']), []).append(r)
def match(f):
    n = flat(re.sub(r'(\s*\(\d+\))?\.pdf$', '', f)); t = subprocess.run(['pdftotext', '-l', '1', os.path.join(D, f), '-'], capture_output=True, text=True, errors='replace').stdout
    doi = [r for r in w.to_dict('records') if r['DOI'].lower() in re.sub(r'\s', '', t).lower()]
    name = T.get(n) or [r for k, v in T.items() if min(len(k), len(n)) >= 25 and (k.startswith(n) or n.startswith(k)) for r in v]
    if len(doi) == 1 and (not name or doi[0] in name): return f, doi[0], 'DOI' + (' + name' if name else ' only')
    if len(name) == 1 and not doi: return f, name[0], 'name + title in text' if flat(name[0]['Document Title'])[:30] in flat(t) else 'name only'
    return f, None, f'name {len(name)}, doi {len(doi)}'
files = [f for f in sorted(os.listdir(D)) if f.endswith('.pdf') and not re.fullmatch(r'\d+\.pdf', f)]
with ThreadPoolExecutor(8) as e: R = list(e.map(match, files))
print(pd.Series([h for _, _, h in R]).value_counts().to_string())
used = {}
for f, r, h in R:
    if r: used.setdefault(r['save_as'], []).append(f)
    if not r or h in ('name only', 'DOI only'): print(h, '|', f, '|', r and r['Document Title'])
for s, fs in used.items():
    if len(fs) > 1 or os.path.exists(os.path.join(D, s)): print('twice', s, fs)
    elif '--go' in sys.argv: os.rename(os.path.join(D, fs[0]), os.path.join(D, s))
print('without a PDF:', [r['Document Title'] for r in w.to_dict('records') if r['save_as'] not in used and not os.path.exists(os.path.join(D, r['save_as']))])
