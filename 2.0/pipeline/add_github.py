#!/usr/bin/env python3
"""Workflow 2.0: add the GitHub search's matches (github_search.csv from the old find_github.py run
with --input github_wanted.csv --out github_search.csv; result 'match' only) to the papers still
without a repository (code_url_source github_search), then apply the hand review curation.URL_REVIEW
(pick -> '' to reject it, or -> the right repository) to every pick,
and curation.PICK (DOI -> repository, picked by hand from review.html) to papers still without one. Run from a venue folder."""
import os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F
W = F.W

k = pd.read_csv(W.CSV, dtype=str, keep_default_na=False)
k.loc[k.code_url_source.isin(['github_search', 'github_search_reviewed']), ['code_url', 'code_url_source', 'url_check']] = ''   # rerun-safe
k.loc[k.code_url_source.str.endswith('_reviewed'), 'code_url_source'] = k.code_url_source.str.replace('_reviewed', '')
# 2026-12-19, the user's decision (workflow.md step 10): a repository found only by searching GitHub is
# not named by the paper, so the search's matches are no longer added (USE_GITHUB_SEARCH = False)
USE_GITHUB_SEARCH = False
g = pd.read_csv('github_search.csv', dtype=str, keep_default_na=False) if USE_GITHUB_SEARCH and os.path.isfile('github_search.csv') \
    else pd.DataFrame(columns=['doi', 'repo', 'result'])
# a website repository (e.g. ICRA2017/ICRA2017.github.io, the conference's own list of papers) is never the code
g = g[(g.result == 'match') & ~g.repo.str.contains(r'\.github\.io$', case=False)].set_index('doi').repo
for i, r in k.iterrows():
    if not r.code_url and r.DOI in g.index:
        k.loc[i, ['code_url', 'code_url_source', 'url_check']] = [g[r.DOI], 'github_search', 'exists']
k['auto_url'] = k.code_url
review = W.curation('URL_REVIEW', {})
for i, r in k.iterrows():
    if r.code_url in review:
        new = review[r.code_url]
        k.loc[i, ['code_url', 'code_url_source', 'url_check']] = [new, (r.code_url_source + '_reviewed') if new else '',
                                                                  F.exists(new) if new else '']
for doi, u in W.curation('PICK', {}).items():          # hand picks from review.html
    i = k.index[k.DOI == doi]
    if len(i) and not k.loc[i[0], 'code_url']:
        k.loc[i[0], ['code_url', 'code_url_source', 'url_check']] = [u, 'pdf_reviewed', F.exists(u)]
k['code_status'] = k.code_url.map(lambda u: 'available' if u else 'no_link')
k.to_csv(W.CSV, index=False)
print('automatic picks:', (k.auto_url != '').sum(), '; after the hand review:', (k.code_url != '').sum())
print(k[k.code_url != ''].code_url_source.value_counts().to_string())
