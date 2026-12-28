#!/usr/bin/env python3
"""Workflow 3.0: do all the places quote the same numbers? Compares texts with numbers.json (export.py) and the replication counts.
Every number with a thousands separator, every percentage and every table cell in the files given must be one that the data give;
the others are listed for a look.   python3 pipeline/check_numbers.py FILE..."""
import json, re, subprocess, sys
from common import *
N = json.load(open(P('numbers.json'))); S = json.loads(subprocess.run([sys.executable, P('pipeline', 'replication_stats.py')], capture_output=True, text=True).stdout)
ints = set(); pct = set()
def walk(o):
    if isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, (int, float)): ints.add(int(o))
walk(N); walk(S); T = N['papers']; A = N['source']
ints |= {A['arxiv_pdf']['total'] + A['ieee_pdf']['total'], N['candidates'] - N['linked'], N['replication']['all'] - N['replication']['papers']}
def ratio(a, b): pct.update({f'{100 * a / b:.1f}', f'{100 * a / b:.0f}'})
for g in ('venue', 'year', 'cell'):
    for v in N[g].values(): [ratio(v[k], v['papers']) for k in ('candidates', 'linked', 'code') if k in v]; 'gone' in v and ratio(v['gone'], v['linked'])
for k in ('candidates', 'linked', 'code'): ratio(N[k], T)
for v in A.values(): ratio(v['total'], N['linked'])
ratio(A['arxiv_pdf']['total'] + A['ieee_pdf']['total'], N['linked']); G = N['github_code']
for v in N['state'].values(): ratio(v, N['repos'])
for k in ('no_licence', 'archived', 'pushed_1y', 'not_3y', 'release'): ratio(G[k], G['repos'])
ratio(N['host']['github.com'], N['repos']); ratio(N['auto']['right'], N['auto']['links']); ratio(N['auto']['right'], N['linked']); I = N['inspected']; [ratio(I[k], I['repos']) for k in ('docker', 'own_docker', 'ros', 'pixi')]
for v in S['result'].values(): ratio(v, S['rows'])
for k in ('to_2026-12-10', 'since_2026-12-11'): ratio(S[k]['success'], S[k]['papers'])
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read(); t = t.split('\\begin{thebibliography}')[0].replace('\\%', '%'); bad = []
    for m in re.finditer(r'(?<![\d.,/])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?%|(?<=& )\d+(?= ))', t):
        x = m[1]; ok = x[:-1] in pct if x.endswith('%') else int(x.replace(',', '')) in ints
        if not ok: bad.append(f"{x}  …{' '.join(t[max(0, m.start() - 45): m.end() + 30].split())}…")
    print(f'{f}: {len(bad)} to look at'); [print('   ', b) for b in bad]
