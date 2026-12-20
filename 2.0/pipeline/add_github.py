#!/usr/bin/env python3
"""Workflow 2.0: apply the hand review curation.URL_REVIEW (pick -> '' to reject it, or -> the right
repository) to every pick, and curation.PICK (DOI -> repository, picked by hand from review.html) to papers
still without one; then (step 10) add the GitHub search's matches (github_search.csv, written by the old
find_github.py with --input github_wanted.csv) to the papers still without a link that have no arXiv
version (code_url_source github_search), after the same hand review. Run from a venue folder."""
import os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F
W = F.W

k = pd.read_csv(W.CSV, dtype=str, keep_default_na=False)
k.loc[k.code_url_source.isin(['github_search', 'github_search_reviewed']), ['code_url', 'code_url_source', 'url_check']] = ''   # rerun-safe
k.loc[k.code_url_source.str.endswith('_reviewed'), 'code_url_source'] = k.code_url_source.str.replace('_reviewed', '')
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
# Step 10, GitHub search (dropped on 2026-12-19, back on 2026-12-20 by the user's decision): for the papers
# still without a link after the hand review that have no arXiv version (arxiv_matches.csv: not_found; the
# list github_wanted.py writes for find_github.py), the search's match (result 'match' in github_search.csv)
# is added as code_url_source github_search: a repository the paper does not name, counted apart. Every
# match goes through the hand review (URL_REVIEW: '' rejects it, another URL corrects it).
USE_GITHUB_SEARCH = True
g = pd.read_csv('github_search.csv', dtype=str, keep_default_na=False) if USE_GITHUB_SEARCH and os.path.isfile('github_search.csv') \
    else pd.DataFrame(columns=['doi', 'repo', 'result'])
# a website repository (e.g. ICRA2017/ICRA2017.github.io, the conference's own list of papers) is never the code
g = g[(g.result == 'match') & ~g.repo.str.contains(r'\.github\.io$', case=False)].drop_duplicates('doi', keep='last').set_index('doi').repo
am = pd.read_csv('arxiv_matches.csv', dtype=str, keep_default_na=False).drop_duplicates('doi', keep='last').set_index('doi').status \
    if os.path.isfile('arxiv_matches.csv') else pd.Series(dtype=str)
for i, r in k.iterrows():
    if r.code_url or r.arxiv_id or am.get(r.DOI) != 'not_found' or r.DOI not in g.index:
        continue
    u = review.get(g[r.DOI], g[r.DOI])
    if u:
        k.loc[i, ['code_url', 'code_url_source', 'url_check']] = [u, 'github_search' if u == g[r.DOI] else 'github_search_reviewed', F.exists(u)]
k['code_status'] = k.code_url.map(lambda u: 'available' if u else 'no_link')
k.to_csv(W.CSV, index=False)
print('automatic picks:', (k.auto_url != '').sum(), '; after the hand review:', (k.code_url != '').sum())
print(k[k.code_url != ''].code_url_source.value_counts().to_string())
