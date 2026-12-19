#!/usr/bin/env python3
"""Workflow 2.0, step 9d: the old workflow's full-text scan (step 1d, fulltext_code.csv in the old folder
../../../<CONF>/<YEAR>): the arXiv version of every paper, not only the keyword hits, was scanned and every
pick checked by hand (RA-L 2023-2026, ICRA and IROS 2026, ICRA 2017; inbox/README.md). Xplore's full-text
search misses many of these papers, so they are added here: to a hit without a repository, or as a new row
(hit_by 'fulltext'). code_url_source arxiv_fulltext or ieee_fulltext. Run from a venue folder, after
add_ieee_pdfs.py (so the GitHub search skips them); a no-op where the old folder has no fulltext_code.csv."""
import glob, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F
W = F.W

conf, year = os.path.basename(os.path.dirname(os.getcwd())), os.path.basename(os.getcwd())
old = os.path.join('../../..', conf, year, 'fulltext_code.csv')
ft = pd.read_csv(old, dtype=str, keep_default_na=False) if os.path.isfile(old) else pd.DataFrame(columns=['doi', 'code_url', 'note'])
# step 9e (arxiv_all.py): the automatic picks from the arXiv versions of the papers that are not keyword hits
if os.path.isfile('arxiv_all.csv'):
    a = pd.read_csv('arxiv_all.csv', dtype=str, keep_default_na=False)
    a = a[(a.code_url != '') & ~a.doi.isin(ft.doi)]
    # only the links in the arXiv metadata or on page 1 of the PDF (2026-12-17, the RA-L 2022 sample: the later-page
    # picks are often other people's code); the page is in arxiv_all_pages.csv (arxiv_page1.py)
    if os.path.isfile('arxiv_all_pages.csv'):
        pg = pd.read_csv('arxiv_all_pages.csv', dtype=str, keep_default_na=False).set_index('doi').page
        a = a[a.doi.map(pg).isin(['1', 'metadata'])]
    else:
        a = a[a.source == 'arxiv_metadata']
    ft = pd.concat([ft, pd.DataFrame(dict(doi=a.doi, code_url=a.code_url, note='', source='arxiv_fulltext_auto'))])
if not len(ft):
    sys.exit(0)
ft = ft.fillna('').drop_duplicates('doi').set_index('doi')
k = pd.read_csv(W.CSV, dtype=str, keep_default_na=False)
papers = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob('export*.csv') + glob.glob('query*.csv'))]).drop_duplicates('DOI').set_index('DOI')
src = lambda d: (ft.loc[d, 'source'] if 'source' in ft.columns and ft.loc[d, 'source'] else
                'ieee_fulltext' if 'IEEE PDF' in ft.loc[d, 'note'] else 'arxiv_fulltext')
chk = lambda d, u: F.exists(u) if src(d) == 'arxiv_fulltext_auto' else 'exists'   # the old ones were checked
added = linked = same = other = 0
new_rows = []
for d in ft.index:
    u = ft.loc[d, 'code_url']
    i = k.index[k.DOI == d]
    if len(i):
        i = i[0]
        if 'fulltext' not in k.loc[i, 'hit_by']:
            k.loc[i, 'hit_by'] += '+fulltext'
        if not k.loc[i, 'code_url']:
            k.loc[i, ['code_url', 'code_url_source', 'url_check', 'code_status']] = [u, src(d), chk(d, u), 'available']; linked += 1
        elif k.loc[i, 'code_url'].rstrip('/').lower() == u.rstrip('/').lower():
            same += 1
        else:
            other += 1
    elif d in papers.index:
        r = papers.loc[d].to_dict(); r['DOI'] = d
        r.update(hit_by='fulltext', code_url=u, code_url_source=src(d), url_check=chk(d, u), code_status='available')
        new_rows.append(r); added += 1
if new_rows:
    k = pd.concat([k, pd.DataFrame(new_rows)], ignore_index=True).fillna('')
k.to_csv(W.CSV, index=False)
print(f'full-text scans ({old}, arxiv_all.csv): {added} papers added, {linked} hits given a repository, {same} hits with the same one, {other} with another one')
