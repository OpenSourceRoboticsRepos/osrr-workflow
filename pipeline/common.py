"""Shared helpers. Every pipeline script runs from a conference folder (e.g. ICRA/2025) that holds
the IEEE Xplore exports and a curation.py with that conference's hand-reviewed lists."""
import os, re, runpy, subprocess, sys
from urllib.parse import unquote

PREFIX = '_'.join(os.path.normpath(os.getcwd()).split(os.sep)[-2:])  # ICRA/2025 -> ICRA_2025
if not re.fullmatch(r'[A-Z]+_\d{4}', PREFIX) or not os.path.isfile('curation.py'):
    sys.exit('Run this script from a conference folder that has a curation.py, e.g. ICRA/2025')
CSV = f'{PREFIX}_code_available.csv'
REPOS = 'repos'

_C = runpy.run_path('curation.py')
def curation(name, default):
    return _C.get(name, default)

# Hosts of code repositories (besides any '*gitlab.*' server).
EXTRA_HOSTS = (r'gitee\.com|cau-git\.rz\.uni-kiel\.de|collaborating\.tuhh\.de|gitsvn-nt\.oru\.se|'
               r'git-amd\.tuebingen\.mpg\.de|rgit\.acin\.tuwien\.ac\.at')

def repo_root(u):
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

def readme_text(d):
    """Concatenated text of the README file(s) at the repo root, or None if there is none."""
    base = os.path.join(REPOS, d)
    rs = [f for f in os.listdir(base) if re.match(r'readme', f, re.I) and os.path.isfile(os.path.join(base, f))]
    # URL-decoded too, so badge URLs such as 'ROS%202-Humble' read as 'ROS 2-Humble'
    return None if not rs else ' '.join(unquote(open(os.path.join(base, f), errors='ignore').read()) for f in rs)

def untracked(base):
    """Paths git does not track in a clone: files added after cloning, such as the Dockerfile, docker/
    and CLAUDE.md that the separate Replication project writes into the clones (since 2026-12-06)."""
    try:
        out = subprocess.run(['git', '-C', base, 'ls-files', '--others', '-z'], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return set()
    return set(out.stdout.split('\0')) - {''} if out.returncode == 0 else set()

def walk_files(d):
    """(relative path, absolute path) of every file in a repo, skipping .git, submodules and files git
    does not track (added after cloning, see untracked), so that only the files of the clone count."""
    base = os.path.join(REPOS, d)
    skip = untracked(base)
    for root, dirs, files in os.walk(base):
        # submodules are not fetched by clone.sh; skip any initialized later (a folder holding its own .git)
        dirs[:] = [x for x in dirs if x != '.git' and not os.path.exists(os.path.join(root, x, '.git'))]
        for f in files:
            p = os.path.join(root, f)
            rel = os.path.relpath(p, base)
            if rel not in skip:
                yield rel, p
