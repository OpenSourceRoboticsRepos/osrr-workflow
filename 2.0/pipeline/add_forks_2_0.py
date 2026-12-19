#!/usr/bin/env python3
"""Fill fork_url in every 2.0 folder CSV (as step 8, add_forks.py, of the old workflow): the copy of
the paper's repository in OpenSourceRoboticsRepos from ../forks.tsv, or empty. Run from 2.0/."""
import glob, os, sys
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pipeline'))
HERE = os.getcwd()
import fork_new as fn
os.chdir(HERE)
f = pd.read_csv('../forks.tsv', sep='\t', dtype=str)
fork_of = dict(zip(f.source.map(fn.key), f.fork_url))
tot = withf = 0
for c in sorted(glob.glob('*/20*/*_code_available.csv')):
    k = pd.read_csv(c, dtype=str, keep_default_na=False)
    k['fork_url'] = [fork_of.get(fn.key(u), '') if s == 'cloned' and u else '' for u, s in zip(k.code_url, k.clone_status)]
    k.to_csv(c, index=False)
    n = int((k.clone_status == 'cloned').sum()); m = int((k.fork_url != '').sum())
    tot += n; withf += m
    if m < n: print(f'{c}: {m} of {n} cloned have a copy')
print(f'all: {withf} of {tot} papers with a cloned repository have a copy')
