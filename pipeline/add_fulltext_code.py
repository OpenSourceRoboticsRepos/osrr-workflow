"""Step 1d. Papers whose abstract says nothing about code but whose full text links the authors' code
(code_status 'fulltext_code', since 2026-12-13). So far the RA-L papers of 2023-2026: IEEE Xplore drops
the sentence about code from RA-L abstracts from 2023 on, so abstract screening misses most of them.
The links were found by scanning the arXiv versions of all RA-L 2023-2026 papers (inbox/arxiv_ral/,
see inbox/README.md), and every pick was checked by hand (inbox/arxiv_ral/review_new_picks.csv).
Run after step 1c and before step 2.

Reads fulltext_code.csv in the conference folder (doi, code_url, note, and an optional source column)
and appends each paper from the IEEE exports with code_status = 'fulltext_code', code_url = the
repository, code_url_source = the source ('arxiv_fulltext' when the column is missing or empty;
'ieee_fulltext' for a link read in the IEEE PDF, as for the ICRA 2017 papers that an IEEE Xplore
full-text search for "github" returned, 2026-12-13) and the note as evidence. A paper already in the CSV keeps its row. Like 'page_code'
and 'paper_code', these papers are counted apart from those whose abstract mentions code. Safe to rerun."""
import glob, os
import pandas as pd
from common import CSV

if not os.path.isfile('fulltext_code.csv'):
    print('no fulltext_code.csv; nothing to add'); raise SystemExit
links = pd.read_csv('fulltext_code.csv', dtype=str, keep_default_na=False)
links = links[links.code_url != '']
k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})
k = k[k.code_status != 'fulltext_code']                               # undo an earlier run
files = sorted(glob.glob('export*.csv'))
df = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False, encoding='utf-8-sig') for f in files]).drop_duplicates('DOI')
skipped = links.doi.isin(k.DOI).sum()
df = df[df.DOI.isin(links.doi) & ~df.DOI.isin(k.DOI)].copy()
df['code_url'] = df.DOI.map(dict(zip(links.doi, links.code_url)))
df['code_status'] = 'fulltext_code'
df['evidence'] = df.DOI.map(dict(zip(links.doi, links.note)))
src = dict(zip(links.doi, links.source)) if 'source' in links else {}
df['code_url_source'] = [src.get(d) or 'arxiv_fulltext' for d in df.DOI]
k = pd.concat([k, df[[c for c in df.columns if c in k.columns]]], ignore_index=True)
k.to_csv(CSV, index=False)
print(f'{len(df)} fulltext_code papers added ({len(links)} in fulltext_code.csv, {skipped} already in the CSV) -> {CSV}')
