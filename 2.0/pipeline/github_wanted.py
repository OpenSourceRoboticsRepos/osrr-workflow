#!/usr/bin/env python3
"""Workflow 2.0, step 10 (since 2026-12-20, the user's decision): the papers to search on GitHub.

Writes github_wanted.csv: the hits still without a link (code_url empty) that have no arXiv version.
A paper with an arXiv version is not searched: its arXiv record and full text were already read for
the link. The arXiv lookup (find_code.py step 9a, cached in arxiv_matches.csv) normally runs only for
hits without a link at that point; a hit whose link the hand review rejected later never had one, so it
is looked up here first. Run from a venue folder, after add_fulltext.py."""
import csv, os, re, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F

k = pd.read_csv(F.W.CSV, dtype=str, keep_default_na=False)
done = {d['doi']: d for d in csv.DictReader(open(F.MATCHES))} if os.path.isfile(F.MATCHES) else {}
rows = []
for _, r in k[(k.code_url == '') | k.code_url_source.str.startswith('github_search')].iterrows():   # a search link is no paper link
    if r.arxiv_id:
        continue
    if r.DOI not in done or done[r.DOI]['status'] == 'error':
        m = re.search(r'arnumber=(\d+)', r['PDF Link']) or re.search(r'(\d{7,8})', r['PDF Link'])
        F.arxiv(r, m.group(1) if m else '', done)
    if done[r.DOI]['status'] != 'not_found':
        continue
    v, y = F.W.CSV.split('_')[:2]
    rows.append(dict(doi=r.DOI, venue=v, year=y, code_status='no_link', title=r['Document Title'], authors=r.Authors))
pd.DataFrame(rows, columns=['doi', 'venue', 'year', 'code_status', 'title', 'authors']).to_csv('github_wanted.csv', index=False)
print(f'github_wanted.csv: {len(rows)} papers without a link or an arXiv version')
