"""Step 1b. Papers whose abstract says nothing about code but links a project page that links the
paper's own repository (code_status 'page_code', since 2026-12-02). Run after step 1 (which rebuilds
the CSV from the abstracts and drops these rows) and before step 2.

Reads page_code.csv in the conference folder (doi, website, code_url, note: the candidates of
find_page_code.py that were checked by hand) and appends each paper from the IEEE exports with
code_status = 'page_code', code_url = the repository, code_url_source = 'project_page' and, as
evidence, the abstract's sentence that gives the page. These papers are counted apart from those
whose abstract mentions code ('available', 'promised', 'data_only'). Safe to rerun."""
import glob, os, re
import pandas as pd
from common import CSV

if not os.path.isfile('page_code.csv'):
    print('no page_code.csv; nothing to add'); raise SystemExit
links = pd.read_csv('page_code.csv', dtype=str, keep_default_na=False)
links = links[links.code_url != '']
k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})
k = k[k.code_status != 'page_code']                                   # undo an earlier run
files = sorted(glob.glob('export*.csv'))
df = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False, encoding='utf-8-sig') for f in files]).drop_duplicates('DOI')
df = df[df.DOI.isin(links.doi) & ~df.DOI.isin(k.DOI)].copy()
url_of = dict(zip(links.doi, links.code_url)); site_of = dict(zip(links.doi, links.website))
def sentence(ab, site):
    host = re.sub(r'^https?://(www\.)?', '', site).split('/')[0]
    return next((s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', ab) if host in s), site)
df['code_url'] = df.DOI.map(url_of)
df['code_status'] = 'page_code'
df['evidence'] = [sentence(a, site_of[d]) for a, d in zip(df.Abstract, df.DOI)]
df['code_url_source'] = 'project_page'
k = pd.concat([k, df[[c for c in df.columns if c in k.columns]]], ignore_index=True)
k.to_csv(CSV, index=False)
print(f'{len(df)} page_code papers added ({len(links)} in page_code.csv) -> {CSV}')
