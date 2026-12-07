"""Step 8. Add a fork_url column to the CSV: the copy of the paper's repository in the GitHub
organization OpenSourceRoboticsRepos, or empty if there is none.
Reads ../../forks.tsv (source, fork_url, kind), written when the copies were made on 2026-11-30:
the repositories of 'available' papers, forked as <owner>__<repo> (kind 'fork'), or, when GitHub
can't fork them (other hosts, a second repository of the same fork network), copied with all
branches and tags (kind 'mirror'), or, when the original is gone, from the local clone (kind
'snapshot'). Openly licensed repositories only for mirrors; see
../../pipeline/README.md."""
import os, re
import pandas as pd
from common import CSV, repo_root

def key(u):
    return re.sub(r'(\.git)?/*$', '', repo_root(u)).lower()

FORKS = os.path.join('..', '..', 'forks.tsv')
f = pd.read_csv(FORKS, sep='\t', dtype=str)
fork_of = dict(zip(f.source.map(key), f.fork_url))

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})  # keep step 6's counts as integers
k['fork_url'] = [fork_of.get(key(u), '') if s in ('cloned', 'not_cloned') and isinstance(u, str) else ''
                 for u, s in zip(k.code_url, k.clone_status)]
k.to_csv(CSV, index=False)
n = (k.fork_url != '').sum()
print(f"fork_url: {n} of {k.clone_status.isin(['cloned', 'not_cloned']).sum()} papers with an existing repository "
      f"({(k.clone_status.isin(['cloned', 'not_cloned']) & (k.code_status == 'available')).sum()} available)")
