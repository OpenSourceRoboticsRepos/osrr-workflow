"""Shared helpers. Every pipeline script runs from a conference folder (e.g. ICRA/2025) that holds
the IEEE Xplore exports and a curation.py with that conference's hand-reviewed lists."""
import os, re, runpy, sys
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
    return re.sub(r'^(https://[^/]+/[^/]+/[^/]+).*', r'\1', u)

def readme_text(d):
    """Concatenated text of the README file(s) at the repo root, or None if there is none."""
    base = os.path.join(REPOS, d)
    rs = [f for f in os.listdir(base) if re.match(r'readme', f, re.I) and os.path.isfile(os.path.join(base, f))]
    # URL-decoded too, so badge URLs such as 'ROS%202-Humble' read as 'ROS 2-Humble'
    return None if not rs else ' '.join(unquote(open(os.path.join(base, f), errors='ignore').read()) for f in rs)

def walk_files(d):
    """(relative path, absolute path) of every file in a repo, skipping .git."""
    base = os.path.join(REPOS, d)
    for root, dirs, files in os.walk(base):
        dirs[:] = [x for x in dirs if x != '.git']
        for f in files:
            p = os.path.join(root, f)
            yield os.path.relpath(p, base), p
