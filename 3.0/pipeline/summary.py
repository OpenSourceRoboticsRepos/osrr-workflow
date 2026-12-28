#!/usr/bin/env python3
"""Workflow 3.0: the results by venue and year. Paper totals (step 1) are in totals.csv, copied from the "IEEE Xplore data" table.
    python3 pipeline/summary.py > summary.md"""
import pandas as pd
from common import *
p = pd.read_csv(P('papers.csv'), dtype=str, keep_default_na=False); t = pd.read_csv(P('totals.csv'), dtype={'year': str}).set_index(['venue', 'year']).papers
p['linked'] = p.code_url != ''; p['alive'] = p.linked & ~p.repo_state.isin(['gone', 'error']); p['code'] = p.repo_state == 'code'
def table(by, tot):
    g = p.groupby(by).agg(cand=('linked', 'size'), linked=('linked', 'sum'), code=('code', 'sum')); g.insert(0, 'papers', tot)
    g.loc['Total'] = g.sum(); print(f"| {by.capitalize()} | Papers | Candidates | With a repository | Share of papers | Repository with code today |\n|---|---:|---:|---:|---:|---:|")
    for i, r in g.iterrows(): print(f'| {i} | {r.papers:,} | {r.cand:,} | {r.linked:,} | {r.linked / r.papers:.1%} | {r.code:,} |')
    print()
print('# Workflow 3.0: results\n'); table('venue', t.groupby('venue').sum()); table('year', t.groupby('year').sum())
db = pd.read_csv(P('..', 'database', 'code_available_2016_2026.csv'), dtype=str, keep_default_na=False).set_index('DOI').code_url_source   # from export.py: also for links set by hand
s = p[p.linked].copy(); s['src'] = s.DOI.map(db); u = s[~s.code_url.map(lambda x: re.sub(r'\.git$', '', re.sub(r'^https?://(www\.)?', '', x.lower()).rstrip('/'))).duplicated()]
print('## Where the link was found\n\n| Source | Papers |\n|---|---:|'); [print(f'| {a} | {n:,} |') for a, n in s.src.value_counts().items()]
print(f'\n## Repository health ({u.repo_checked.max()}, {len(u):,} different repositories)\n\n| State | Repositories |\n|---|---:|'); [print(f'| {a} | {n:,} |') for a, n in u.repo_state.value_counts().items()]
g = u[(u.repo_state == 'code') & (u.repo_stars != '')]; pu = pd.to_datetime(g.repo_pushed, errors='coerce'); now = pd.Timestamp(u.repo_checked.max())
print(f"\nOf the {len(g):,} GitHub repositories with code: {(g.repo_license.isin(['', 'NOASSERTION'])).mean():.0%} have no recognised licence, {(g.repo_archived == 'True').sum()} are archived, "
      f"{(pu > now - pd.DateOffset(years=1)).mean():.0%} had a push in the last year and {(pu < now - pd.DateOffset(years=3)).mean():.0%} none in three years, {(g.repo_releases.astype(float) > 0).mean():.0%} have a release; median {g.repo_stars.astype(float).median():.0f} stars. "
      f"{(u.repo_moved == 'True').sum()} addresses redirect to a new name. {(u.repo_soon == 'True').sum()} without code say it will come.")
