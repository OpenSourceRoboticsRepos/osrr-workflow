"""Step 2b. Repository links found in the papers' PDFs (by scan_pdfs.py), for 'available' and (since
2026-12-01) 'promised' papers that still have no code_url after steps 1-2. Reads pdf_links.csv in the conference folder (one row per
scanned PDF: DOI, the chosen code_url, the other candidates and the sentence around the link) and
sets code_url and code_url_source = 'pdf'. pdf_links.csv can be edited by hand: clear code_url to
reject a wrong pick, or replace it with the right candidate. Run after step 2 (which undoes this
step when it runs again), then steps 3a-8."""
import os
import pandas as pd
from common import CSV

if not os.path.isfile('pdf_links.csv'):
    print('no pdf_links.csv; nothing to add'); raise SystemExit
links = pd.read_csv('pdf_links.csv', dtype=str, keep_default_na=False)
url_of = {d: u for d, u in zip(links.doi, links.code_url) if u}

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})
k.loc[k.code_url_source == 'pdf', ['code_url', 'code_url_source']] = [None, '']  # undo an earlier run
n = 0
for i, r in k.iterrows():
    if r.code_status in ('available', 'promised') and pd.isna(r.code_url) and r.DOI in url_of:
        k.loc[i, ['code_url', 'code_url_source']] = [url_of[r.DOI], 'pdf']; n += 1
k.to_csv(CSV, index=False)
print(f'{n} code URLs from PDFs ({len(links)} PDFs scanned, {len(url_of)} with a link) -> {CSV}')
