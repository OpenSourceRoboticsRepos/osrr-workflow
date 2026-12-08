"""Step 1c. Papers whose abstract says nothing about code but whose code link is known from an
earlier study (code_status 'paper_code', since 2026-12-08): the ICRA 2017 and RA-L 2017 papers
whose repositories were listed in E. Cervera, "Try to Start It! The Challenge of Reusing Code in
Robotics Research", IEEE RA-L 4(1), 2019. Run after step 1 (which rebuilds the CSV from the
abstracts and drops these rows) and before step 2.

Reads paper_code.csv in the conference folder (doi, code_url, note) and appends each paper from the
IEEE exports with code_status = 'paper_code', code_url = the repository, code_url_source =
'earlier_study' and the note as evidence. A paper already in the CSV (its abstract mentions code)
keeps its status; if it has no code_url yet, it gets this one, with code_url_source 'earlier_study'. Like 'page_code', these papers are counted apart from those whose abstract
mentions code ('available', 'promised', 'data_only'). Safe to rerun."""
import glob, os
import pandas as pd
from common import CSV

if not os.path.isfile('paper_code.csv'):
    print('no paper_code.csv; nothing to add'); raise SystemExit
links = pd.read_csv('paper_code.csv', dtype=str, keep_default_na=False)
links = links[links.code_url != '']
k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})
k = k[k.code_status != 'paper_code']                                  # undo an earlier run
files = sorted(glob.glob('export*.csv'))
df = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False, encoding='utf-8-sig') for f in files]).drop_duplicates('DOI')
skipped = links.doi.isin(k.DOI).sum()
fill = k.DOI.isin(links.doi) & (k.code_url.isna() | (k.code_url == ''))
k.loc[fill, 'code_url'] = k.loc[fill, 'DOI'].map(dict(zip(links.doi, links.code_url)))
k.loc[fill, 'code_url_source'] = 'earlier_study'
df = df[df.DOI.isin(links.doi) & ~df.DOI.isin(k.DOI)].copy()
df['code_url'] = df.DOI.map(dict(zip(links.doi, links.code_url)))
df['code_status'] = 'paper_code'
df['evidence'] = df.DOI.map(dict(zip(links.doi, links.note)))
df['code_url_source'] = 'earlier_study'
k = pd.concat([k, df[[c for c in df.columns if c in k.columns]]], ignore_index=True)
k.to_csv(CSV, index=False)
print(f'{len(df)} paper_code papers added ({len(links)} in paper_code.csv, {skipped} already in the CSV, {fill.sum()} of them given its link) -> {CSV}')
