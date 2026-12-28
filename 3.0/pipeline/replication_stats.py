#!/usr/bin/env python3
"""Workflow 3.0: the replication numbers quoted in the paper and the report, over the replications of papers in a database CSV.
Needs the private Replication project next to the workspace (~/Desktop/Replication) for the triage groups and the machines.
    python3 pipeline/replication_stats.py [database.csv]"""
import json, os, re, sys
import pandas as pd
from common import *
R = lambda f, **k: pd.read_csv(f, dtype=str, keep_default_na=False, **k); X = os.path.expanduser('~/Desktop/Replication/')
db = R(sys.argv[1] if len(sys.argv) > 1 else P('..', 'database', 'code_available_2016_2026.csv'))
c = 'replication_repo' if 'replication_repo' in db else 'repo_folder'
K = set(zip(db.venue, db.year, db[c].str.lower())) - {(v, y, '') for v in db.venue.unique() for y in db.year.unique()}
r = R(P('..', 'inbox', 'replications.csv'), encoding='utf-8-sig'); m = r[[k in K for k in zip(r.venue, r.year, r.repo.str.lower())]]
b = m[m.result.isin(['success', 'partial'])]; vc = lambda s: {k: int(v) for k, v in s.value_counts().items()}
size = lambda s: (lambda q: float(q[1]) / (1000 if q[2].upper() == 'MB' else 1) if q else None)(re.search(r'([\d.]+)\s*(GB|MB)', str(s), re.I))
OWN = r'(?i)(dockerfile works|prebuilt image|\.devcontainer/Dockerfile works|ros2 Dockerfile_ROS2 works|Dockerfiles in scripts|yes \(docker/Dockerfile, builds)'
N = dict(rows=len(m), repos=int(m.repo.str.lower().nunique()), result=vc(m.result), built=len(b), no_fix=int(b.fixes.str.strip().str.lower().isin(['', 'none', '-', '0', 'no']).sum()), own_docker_works=int(b.upstream_docker.str.match(OWN).sum()),
         ros1=int(m.ros.str.startswith('ROS 1').sum()), ros2=int(m.ros.str.startswith('ROS 2').sum()), gpu=int(m.gpu_required.str.lower().str.startswith('yes').sum()),
         octave=int((m.demo + m.base_image + m.run_command + m.languages).str.lower().str.contains('octave').sum()), work_median=float(pd.to_numeric(m.work_minutes, errors='coerce').median()), size_median_gb=round(float(b.image_size.map(size).median()), 2), public_log=int((m.fork_branch != '').sum()))
for n, q in (('to_2026-12-10', m[m.date <= '2026-12-10']), ('since_2026-12-11', m[m.date > '2026-12-10'])): N[n] = dict(papers=len(q), success=int((q.result == 'success').sum()))
k = lambda d: set(zip(d.venue, d.year, d.repo.str.lower())); keys = pd.Series(list(zip(m.venue, m.year, m.repo.str.lower())), index=m.index)
for n, f in (('laptop', 'replication_training.tsv'), ('light', 'tools/light_status.tsv')):
    if os.path.exists(X + f): d = R(X + f, sep='\t'); N[n] = vc(m[keys.isin(k(d[d.state == 'done'] if 'state' in d else d))].result)
if os.path.exists(X + 'triage.csv'):
    t = R(X + 'triage.csv'); col = [q for q in t.columns if q in ('category', 'class', 'group', 'triage')][0]; g = dict(zip(zip(t.venue, t.year, t.repo.str.lower()), t[col])); N['triage'] = vc(keys.map(lambda q: g.get(q, '?')))
print(json.dumps(N, ensure_ascii=False))
