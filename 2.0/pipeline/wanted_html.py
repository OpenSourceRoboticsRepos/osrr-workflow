#!/usr/bin/env python3
"""The IEEE PDFs still wanted for one venue and year, as a page with direct PDF links. Run from 2.0/:

    python3 pipeline/wanted_html.py ICRA 2023     # -> inbox/wanted_missing_ICRA_2023.html and .csv

Papers whose IEEE PDF is already on disk (the venue folder's pdfs/, the old workflow's pdfs/ or
inbox/ieee_fulltext/) are left out; those from the old workflow are copied into the 2.0 folder."""
import glob, html, os, re, shutil, sys
import pandas as pd

venue, year = sys.argv[1:3]
w = pd.read_csv('inbox/wanted.csv', dtype=str)
w = w[(w.venue == venue) & (w.year == year)].copy()
# only the papers still without a link (the GitHub search and the full-text scans may have found one since)
k = pd.read_csv(f'{venue}/{year}/{venue}_{year}_code_available.csv', dtype=str, keep_default_na=False)
w = w[w.doi.isin(set(k.DOI[k.code_url == '']))]
w['arn'] = w.save_as.str.replace('.pdf', '', regex=False)
have = {}
for p in glob.glob(f'{venue}/{year}/pdfs/*.pdf') + glob.glob(f'../{venue}/{year}/pdfs/*.pdf') + glob.glob('../inbox/ieee_fulltext/**/*.pdf', recursive=True):
    m = re.search(r'(\d{7,9})', os.path.basename(p))
    if m and '_arXiv' not in p: have.setdefault(m.group(1), p)
os.makedirs(f'{venue}/{year}/pdfs', exist_ok=True)
for a in w.arn[w.arn.isin(have)]:
    if not os.path.isfile(f'{venue}/{year}/pdfs/{a}.pdf'): shutil.copy(have[a], f'{venue}/{year}/pdfs/{a}.pdf')
todo = w[~w.arn.isin(have)].reset_index(drop=True)
todo.drop(columns='arn').to_csv(f'inbox/wanted_missing_{venue}_{year}.csv', index=False)
rows = ''.join(f'<tr><td>{i+1}</td><td>{html.escape(r.title)}<br><small><a href="{r.xplore}" target="_blank">Xplore page</a></small></td>'
               f'<td><a href="https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&amp;arnumber={r.arn}" target="_blank">PDF</a></td>'
               f'<td><code>{r.save_as}</code></td><td><input type="checkbox"></td></tr>' for i, r in todo.iterrows())
page = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{venue} {year}: IEEE PDFs wanted (workflow 2.0)</title>'
        '<style>body{font-family:system-ui,sans-serif;max-width:1000px;margin:2em auto;padding:0 1em}table{border-collapse:collapse;width:100%}'
        'td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}small a{color:#666}tr:has(input:checked){opacity:.45}</style></head><body>'
        f'<h1>{venue} {year}: IEEE PDFs wanted</h1><p>{len(todo)} papers with no arXiv version and no IEEE PDF on disk '
        f'({len(w) - len(todo)} more were already downloaded). The PDF link opens the file directly (needs your institutional access); '
        'save it in <code>~/Desktop/OSRR/2.0/inbox/</code> (any name). Checkboxes are not saved.</p>'
        f'<table><tr><th>#</th><th>Paper</th><th>PDF</th><th>Save as</th><th>Done</th></tr>{rows}</table></body></html>')
open(f'inbox/wanted_missing_{venue}_{year}.html', 'w').write(page)
print(f'{venue} {year}: {len(w)} wanted, {len(todo)} to download -> inbox/wanted_missing_{venue}_{year}.html')
