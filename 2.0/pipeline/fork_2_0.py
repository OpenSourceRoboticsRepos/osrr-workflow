#!/usr/bin/env python3
"""Fork into OpenSourceRoboticsRepos the repositories of the 2.0 folders that have no copy yet,
leaving out the doubtful ones (every repository named in review_doubtful.md, plus DOUBTFUL below).
Run from 2.0/:  python3 pipeline/fork_2_0.py [--dry]
Uses fork_new.py's forking loop and log, and adds the forks to ../forks.tsv.
Repositories on other hosts are listed in fork_2_0_other.txt, not copied (a mirror needs an open
licence, checked by hand)."""
import glob, os, re, sys
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pipeline'))
HERE = os.getcwd()
import fork_new as fn   # chdirs to the top level
os.chdir(HERE)

DOUBTFUL = ['gitlab.cc-asp.fraunhofer.de', 'hiros-unipd/opensim_ik_solver']


def main():
    dry = '--dry' in sys.argv
    doubt = open('review_doubtful.md').read().lower()
    names = set(re.findall(r'`([^`]+)`', doubt))
    forks = pd.read_csv('../forks.tsv', sep='\t', dtype=str)
    have = set(forks.source.map(fn.key))
    todo, other, skipped = {}, set(), set()
    for f in sorted(glob.glob('*/20*/*_code_available.csv')):
        k = pd.read_csv(f, dtype=str, keep_default_na=False)
        k = k[(k.code_url != '') & (k.clone_status == 'cloned')]
        for u in k.code_url:
            r = re.sub(r'(\.git)?/*$', '', fn.repo_root(u))
            kk = fn.key(r)
            if kk in have or 'opensourceroboticsrepos' in kk: continue
            path = kk.split('/', 3)[-1]          # owner/repo (or group/.../project)
            if path in names or any(n.endswith('/' + path) or path.endswith('/' + n.split('/')[-1]) and n.count('/') == 1 and n == path for n in names) \
               or any(d.lower() in kk for d in DOUBTFUL):
                skipped.add(r); continue
            if re.match(r'https://github\.com/[^/]+/[^/]+$', r): todo[kk] = r
            else: other.add(r)
    open('fork_2_0_doubtful.txt', 'w').write('\n'.join(sorted(skipped)) + '\n')
    open('fork_2_0_other.txt', 'w').write('\n'.join(sorted(other)) + '\n')
    print(f'{len(todo)} GitHub repositories to fork; {len(other)} on other hosts (fork_2_0_other.txt); '
          f'{len(skipped)} doubtful left for later (fork_2_0_doubtful.txt)', flush=True)
    if dry:
        return
    fn.os.chdir(os.path.dirname(HERE))   # fork_new.main's own loop works from the top level
    fn_todo = todo
    import json, subprocess, time
    log = open(fn.LOG, 'a'); new = []
    for i, r in enumerate(fn_todo.values()):
        full = r.split('github.com/')[1]; target = full.replace('/', '__')[:100]; delay = 60
        while True:
            p = subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{full}/forks', '-f', f'organization={fn.ORG}',
                                '-f', f'name={target}'], capture_output=True, text=True)
            if p.returncode == 0:
                got = json.loads(p.stdout)['name']
                new.append(dict(source=r, fork_url=f'https://github.com/{fn.ORG}/{got}', kind='fork'))
                log.write(f'{r}\t{target}\tfork\tok\t{got}\n'); log.flush(); print(i + 1, 'ok    ', r, flush=True); break
            err = (p.stderr + p.stdout).replace('\n', ' ')[:300]
            if any(x in err.lower() for x in ('too quickly', 'secondary rate', 'rate limit', 'abuse', 'try again', '502', '503', 'timeout', 'error connecting')):
                log.write(f'{r}\t{target}\tfork\twait\t{delay}s: {err[:120]}\n'); log.flush()
                time.sleep(delay); delay = min(delay * 2, 1800); continue
            log.write(f'{r}\t{target}\tfork\tfailed\t{err}\n'); log.flush(); print(i + 1, 'FAILED', r, err[:150], flush=True); break
        if new and len(new) % 25 == 0:   # save as it goes
            save(new)
        time.sleep(12)
    save(new)


def save(new):
    forks = pd.read_csv('forks.tsv', sep='\t', dtype=str)
    f = pd.concat([forks, pd.DataFrame(new)]).drop_duplicates().sort_values('source')
    f.to_csv('forks.tsv', sep='\t', index=False)
    print(f'forks.tsv has {len(f)} copies', flush=True)


if __name__ == '__main__':
    main()
