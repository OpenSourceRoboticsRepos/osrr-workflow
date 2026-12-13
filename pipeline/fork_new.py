#!/usr/bin/env python3
"""Fork into the GitHub organization OpenSourceRoboticsRepos the repositories of 'available', 'page_code', 'paper_code' and 'fulltext_code' papers
that have no copy there yet, and add them to ../forks.tsv. Run from the top level, after steps 2b-4:

    python3 pipeline/fork_new.py            # then step 8 (add_forks.py) in the changed folders

Takes every folder CSV's 'available' rows whose clone_status is cloned or not_cloned (the repository
exists; new repositories are not cloned since 2026-12-01, see clone.sh) and whose GitHub repository
is not yet in forks.tsv. Each is forked as <owner>__<repo> (GitHub cuts names at 100 characters),
12 s apart to stay under GitHub's limit on new repositories, waiting longer when GitHub says so.
Repositories on other hosts are listed, not copied: a mirror needs an open licence, checked by hand
(see pipeline/README.md). The log is appended to ../../OSRR_fork_work/fork_log.tsv."""
import glob, json, os, re, subprocess, sys, time
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOP)


def repo_root(u):   # as in common.py, which only runs from a conference folder
    """https://host/owner/repo. On a GitLab server a project can sit in subgroups
    (host/group/subgroup/project), so the path is kept up to GitLab's route markers."""
    m = re.match(r'^https://([^/]*gitlab[^/]*)/(.*)$', u)
    if m:
        parts = []
        for p in m.group(2).split('/'):
            if p in ('-', 'tree', 'blob', 'raw', 'wikis', 'issues', 'merge_requests', 'releases', 'commits') or not p or p.startswith('#') or '?' in p:
                break
            parts.append(re.sub(r'[#?].*', '', p))
        if len(parts) >= 2:
            return f'https://{m.group(1)}/' + '/'.join(parts)
    return re.sub(r'^(https://[^/]+/[^/]+/[^/]+).*', r'\1', u)

ORG = 'OpenSourceRoboticsRepos'
LOG = os.path.join(os.path.dirname(TOP), 'OSRR_fork_work', 'fork_log.tsv')


def key(u):
    return re.sub(r'(\.git)?/*$', '', repo_root(u)).lower()


def main():
    forks = pd.read_csv('forks.tsv', sep='\t', dtype=str)
    have = set(forks.source.map(key))
    todo, other = {}, set()
    for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv')):
        k = pd.read_csv(f, dtype=str, keep_default_na=False)
        k = k[k.code_status.isin(['available', 'page_code', 'paper_code', 'fulltext_code']) & k.clone_status.isin(['cloned', 'not_cloned'])]
        for u in k.code_url:
            r = re.sub(r'(\.git)?/*$', '', repo_root(u))
            if key(r) in have: continue
            if re.match(r'https://github\.com/[^/]+/[^/]+$', r): todo[key(r)] = r
            else: other.add(r)
    print(f'{len(todo)} GitHub repositories to fork; {len(other)} on other hosts, not copied:', flush=True)
    for r in sorted(other): print('   ', r)
    log = open(LOG, 'a')
    new = []
    for r in todo.values():
        full = r.split('github.com/')[1]
        target = full.replace('/', '__')[:100]
        delay = 60
        while True:
            p = subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{full}/forks', '-f', f'organization={ORG}',
                                '-f', f'name={target}'], capture_output=True, text=True)
            if p.returncode == 0:
                got = json.loads(p.stdout)['name']
                new.append(dict(source=r, fork_url=f'https://github.com/{ORG}/{got}', kind='fork'))
                log.write(f'{r}\t{target}\tfork\tok\t{got}\n'); log.flush(); print('ok    ', r, flush=True); break
            err = (p.stderr + p.stdout).replace('\n', ' ')[:300]
            if any(x in err.lower() for x in ('too quickly', 'secondary rate', 'rate limit', 'abuse', 'try again', '502', '503', 'timeout', 'error connecting')):
                log.write(f'{r}\t{target}\tfork\twait\t{delay}s: {err[:120]}\n'); log.flush()
                time.sleep(delay); delay = min(delay * 2, 1800); continue
            log.write(f'{r}\t{target}\tfork\tfailed\t{err}\n'); log.flush(); print('FAILED', r, err[:150], flush=True); break
        time.sleep(12)
    if new:
        f = pd.concat([forks, pd.DataFrame(new)]).drop_duplicates().sort_values('source')
        f.to_csv('forks.tsv', sep='\t', index=False)
    print(f'{len(new)} forked; forks.tsv has {len(pd.read_csv("forks.tsv", sep=chr(9)))} copies')


if __name__ == '__main__':
    main()
