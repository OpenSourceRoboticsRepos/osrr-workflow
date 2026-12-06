#!/usr/bin/env python3
"""Rewrite inbox/wanted_pdfs.csv and inbox/wanted_pdfs.html: the download page for the papers in
inbox/wanted.csv still without a repository link, sorted by citations, with direct IEEE PDF links.

Leaves out the papers whose IEEE PDF was already scanned (a pdf_links.csv row not matched from
arXiv). The note says whether the arXiv version was scanned without a link or the paper is not
on arXiv. Run from the top-level folder, after scan_pdfs.py has rewritten wanted.csv and the
database CSV is up to date.
"""
import datetime
import glob
import html

import pandas as pd

w = pd.read_csv('inbox/wanted.csv', dtype=str, keep_default_na=False)
db = pd.read_csv('database/code_available_2015_2026.csv', dtype=str, keep_default_na=False).set_index('DOI')
scanned = {}
for f in glob.glob('*/*/pdf_links.csv'):
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    for r in d.itertuples():
        scanned[r.doi] = 'arXiv' if 'arXiv' in r.matched_by else 'IEEE'
am = pd.read_csv('inbox/arxiv/arxiv_matches.csv', dtype=str, keep_default_na=False)
onarx = set(am[am.status == 'found'].doi)

w['cites'] = w.doi.map(lambda d: int(float(db.loc[d, 'Article Citation Count'] or 0)))
w['pdf'] = w.doi.map(lambda d: db.loc[d, 'PDF Link'])
w['scanned'] = w.doi.map(lambda d: scanned.get(d, ''))
# IEEE PDF already scanned without a link: nothing to gain from downloading it again
w = w[w.scanned != 'IEEE'].copy()
w['note'] = w.scanned.map({'arXiv': 'arXiv version scanned, no link', '': ''})
w.loc[(w.note == '') & ~w.doi.isin(onarx), 'note'] = 'not on arXiv'
w = w.sort_values(['cites', 'year'], ascending=[False, False])
w.insert(0, 'rank', range(1, len(w) + 1))
cols = ['rank', 'cites', 'venue', 'year', 'title', 'code_status', 'note', 'doi', 'pdf', 'xplore', 'save_as']
w[cols].to_csv('inbox/wanted_pdfs.csv', index=False)
print(len(w), 'papers;', w.venue.value_counts().to_dict(), w.code_status.value_counts().to_dict(),
      w.note.value_counts().to_dict())

venue_name = {'RAL': 'RA-L', 'TRO': 'T-RO', 'RAM': 'RAM'}
today = datetime.date.today().isoformat()
tr = ''.join(
    f'<tr class="{r.code_status}"><td>{r.rank}</td><td>{r.cites}</td>'
    f'<td>{venue_name.get(r.venue, r.venue)} {r.year}</td>'
    f'<td><a href="{html.escape(r.pdf)}" target="_blank">PDF</a></td>'
    f'<td><a href="{html.escape(r.xplore)}" target="_blank">Xplore</a></td>'
    f'<td>{html.escape(r.title)}</td><td>{r.save_as}</td><td>{r.code_status}</td><td>{r.note}</td></tr>'
    for r in w.itertuples())
open('inbox/wanted_pdfs.html', 'w').write(f'''<!doctype html><meta charset=utf-8><title>Wanted PDFs</title>
<style>body{{font:14px sans-serif;margin:16px}}td,th{{padding:2px 8px;border-bottom:1px solid #ddd;vertical-align:top;text-align:left}}a:visited{{color:#888}}tr.promised td:nth-child(8){{color:#a60}}td:last-child{{color:#777;font-size:12px}}</style>
<h1>Papers without a repository link: {len(w)}, by citations</h1>
<p>Papers whose abstract says code is available or promised, with no link found in the abstract, the project website, a scanned PDF (IEEE or arXiv version) or the GitHub search. Made on {today} from <code>wanted.csv</code> by <code>pipeline/make_wanted_pdfs.py</code>, leaving out the papers whose IEEE PDF was already scanned. The last column says whether the paper's arXiv version was scanned (the IEEE version can still differ) or whether it is not on arXiv. Save each PDF in <code>inbox/</code> as the name in the "Save as" column (the first page is often enough), then run <code>python3 pipeline/scan_pdfs.py</code>. Visited links turn grey.</p>
<table><tr><th>#</th><th>Cites</th><th>Venue</th><th></th><th></th><th>Title</th><th>Save as</th><th>Code</th><th>Note</th></tr>{tr}</table>''')
