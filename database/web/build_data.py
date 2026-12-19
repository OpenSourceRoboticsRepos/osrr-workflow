#!/usr/bin/env python3
"""Convert ../code_available_2015_2026.csv into papers.json for the browser.

Output: a JSON array with one compact record per line. Keys are short to keep
the file small; index.html documents what each key means.

Run from anywhere:  python3 web/build_data.py
"""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'code_available_2015_2026.csv'
OUT = HERE / 'papers.json'
# Docker replications (copied from the private Replication project, ~/Desktop/Replication/replications.csv):
# one row per replicated repository and paper, matched to the papers by venue, year and repo_folder.
REPL = HERE.parent.parent / 'inbox' / 'replications.csv'

csv.field_size_limit(10**9)

# Fork log of pipeline/fork_new.py (private, next to the workspace): GitHub repositories that could
# not be forked because they are empty. Their papers get 'fe' (shown as "Empty repository").
FORK_LOG = HERE.parent.parent.parent / 'OSRR_fork_work' / 'fork_log.tsv'


def norm_url(u):
    return re.sub(r'(\.git)?/*$', '', u.strip()).lower()


def load_empty_repos():
    if not FORK_LOG.exists():
        return set()
    with open(FORK_LOG, encoding='utf-8') as f:
        return {norm_url(line.split('\t')[0]) for line in f if 'contains no Git content' in line}


EMPTY_REPOS = load_empty_repos()


def load_replications():
    """(venue, year, repo_folder) -> replication fields. The log is linked in the public fork, where
    tools/push_fork.sh puts it as docker/REPLICATION_LOG.md on branch osrr-replication; repositories
    that were not pushed (not replicable, or skipped) have no public log."""
    if not REPL.exists():
        return {}
    out = {}
    with open(REPL, newline='', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            branch = r['fork_branch']
            log = branch.replace('/tree/', '/blob/', 1) + '/docker/REPLICATION_LOG.md' if branch else ''
            out[(r['venue'], r['year'], r['repo'])] = {
                'xr': r['result'], 'xd': r['result_detail'], 'xt': r['date'],
                'xb': branch, 'xl': log, 'xc': r['commit'],
            }
    return out


REPLICATIONS = load_replications()


def num(s):
    if not s:
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def split(s):
    return [x.strip() for x in s.split(';') if x.strip()] if s else []


def arnumber(link):
    m = re.search(r'arnumber=(\d+)', link or '')
    return m.group(1) if m else ''


def record(r):
    rec = {
        'v': r['venue'],
        'y': int(r['year']),
        's': r['code_status'],
        't': r['Document Title'],
        'a': r['Authors'],
        'af': r['Author Affiliations'],
        'ab': r['Abstract'],
        'doi': r['DOI'],
        'ar': arnumber(r['PDF Link']),
        'pg': f"{r['Start Page']}–{r['End Page']}" if r['End Page'] else r['Start Page'],
        'vol': r['Volume'],
        'iss': r['Issue'],
        'kw': r['Author Keywords'],
        'it': r['IEEE Terms'],
        'fu': r['Funding Information'],
        'c': num(r['Article Citation Count']),
        'rc': num(r['Reference Count']),
        'u': r['code_url'],
        'ev': r['evidence'],
        'us': r['code_url_source'],
        'ud': r.get('code_url_detail', ''),
        # the main search that found the paper: the Xplore full-text searches (q1, q2) first, then the abstract
        # filter, the project page, the arXiv scan of the journals' other papers
        'hb': 'xplore' if re.search(r'q\d', r.get('hit_by', '')) else r.get('hit_by', '').split('+')[0],
        'rf': r['repo_folder'],
        'cs': r['clone_status'],
        'fk': r.get('fork_url', ''),
        'fe': not r.get('fork_url') and norm_url(r['code_url']) in EMPTY_REPOS,
        'rd': r['readme_docker'],
        'df': split(r['docker_files']),
        'od': r['own_docker'] == 'True',
        'rr': r['readme_ros'],
        'rv': r['ros_version'],
        'rp': num(r['ros_packages']),
        'rx': r['readme_pixi'],
        'pf': split(r['pixi_files']),
        'pt': split(r['pixi_text']),
    }
    if r['repo_folder']:
        rec.update(REPLICATIONS.get((r['venue'], r['year'], r['repo_folder']), {}))
    # Drop empty values; the page treats a missing key as empty.
    return {k: v for k, v in rec.items() if v not in ('', None, [], False)}


def main():
    with open(SRC, newline='', encoding='utf-8-sig') as f:
        rows = [record(r) for r in csv.DictReader(f)]
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('[\n')
        f.write(',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows))
        f.write('\n]\n')
    print(f'{len(rows)} papers -> {OUT} ({OUT.stat().st_size / 1e6:.1f} MB)')
    n = sum(1 for r in rows if 'xr' in r)
    print(f'{n} papers with a replication (of {len(REPLICATIONS)} in {REPL.name}; the rest name repositories no longer linked)')


if __name__ == '__main__':
    main()
