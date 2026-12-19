#!/usr/bin/env python3
"""Build the public copy of this workspace (GitHub: OpenSourceRoboticsRepos/osrr-workflow) in
../OSRR_workflow, leaving out copyrighted and third-party material (workflow 2.0 in 2.0/ included, with the same exclusions:
its Xplore query exports lose their 'Abstract' column like every other CSV that has one, and its saved Xplore
pages, arXiv and IEEE PDFs are left out). Run from anywhere:

    python3 pipeline/build_public_repo.py        # then commit and push in ../OSRR_workflow

Left out: the IEEE Xplore exports (export*.csv, the concatenated <CONF>/<CONF>_<YEAR>.csv, TRO/not_TRO_rows.csv, and RAM's not_RAM_rows.csv and front_matter_rows.csv), which
hold IEEE's abstracts; the papers' PDFs (<CONF>/<YEAR>/pdfs/, inbox/, inbox/arxiv/), IEEE's and
arXiv's; the saved project web pages (websites/); the clones (repos/: other people's code); the
browser data with abstracts (database/web/papers.json is replaced by the abstract-free copy that
database/web/build_pages.py makes); logs, caches and local session files. The folder CSVs and the
database CSV are copied without their 'Abstract' column. Everything else (scripts, READMEs, curation
files, link lists, summary and reports) is copied as is. The copy is rebuilt from scratch except for
its .git folder, so files removed here disappear there too."""
import csv, json, os, re, shutil
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(TOP), 'OSRR_workflow')

SKIP_DIRS = {'.claude', 'repos', 'pdfs', 'websites', '__pycache__', '.git'}
SKIP_FILE = re.compile(r'(^|/)(export[^/]*\.csv|resume_this_session_with\.txt|[^/]*\.log|[^/]*\.pdf|[^/]*\.PDF|[^/]*\.err|[^/]*\.pyc)$')
SKIP_PATH = re.compile(r'^(([A-Z]+)/\2_\d{4}\.csv|TRO/not_TRO_rows\.csv|RAM/not_RAM_rows\.csv|RAM/front_matter_rows\.csv|database/pages/.*|database/web/papers\.json|inbox/arxiv/.*\.pdf'
                       r'|2\.0/inbox/(html|arxiv|hold_[^/]*|xplore_check_[^/]*)/.*|2\.0/[^/]*\.log|.*\.html?\.orig)$')
STRIP_ABSTRACT = re.compile(r'(^([A-Z]+)/\d{4}/\2_\d{4}_code_available\.csv|^database/code_available_2015_2026\.csv)$')


def has_abstract(path):
    """True if the CSV's header (quoted or not, with or without a BOM) has an 'Abstract' column."""
    line = open(path, encoding='utf-8-sig', errors='ignore').readline()
    return 'Abstract' in next(csv.reader([line]), [])


def main():
    os.makedirs(OUT, exist_ok=True)
    for e in os.listdir(OUT):                       # start from scratch, keeping the git history
        if e == '.git': continue
        p = os.path.join(OUT, e)
        shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)
    n = stripped = 0
    for root, dirs, files in os.walk(TOP):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not os.path.islink(os.path.join(root, d)))
        for f in sorted(files):
            src = os.path.join(root, f); rel = os.path.relpath(src, TOP)
            if os.path.islink(src) or SKIP_FILE.search(rel) or SKIP_PATH.match(rel): continue
            dst = os.path.join(OUT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
            if rel == os.path.join('inbox', 'replications.csv'):  # the Replication project's agent usage columns stay private
                k = pd.read_csv(src, dtype=str, keep_default_na=False)
                k.drop(columns=[c for c in k.columns if c.startswith('agent_')]).to_csv(dst, index=False)
            elif STRIP_ABSTRACT.match(rel) or (f.endswith('.csv') and has_abstract(src)):
                k = pd.read_csv(src, dtype=str, keep_default_na=False)
                k.drop(columns=[c for c in k.columns if c == 'Abstract']).to_csv(dst, index=False)
                stripped += 1
            else:
                shutil.copy2(src, dst)
            n += 1
    # The browser loads papers.json: use the abstract-free copy made for GitHub Pages.
    pages = os.path.join(TOP, 'database', 'pages', 'papers.json')
    if os.path.isfile(pages):
        shutil.copy2(pages, os.path.join(OUT, 'database', 'web', 'papers.json')); n += 1
    shutil.copy2(os.path.join(TOP, 'pipeline', 'PUBLIC_README.md'), os.path.join(OUT, 'README.md'))
    shutil.copy2(os.path.join(TOP, 'pipeline', 'PUBLIC_LICENSE'), os.path.join(OUT, 'LICENSE'))
    shutil.copy2(os.path.join(TOP, 'pipeline', 'PUBLIC_LICENSE-DATA.md'), os.path.join(OUT, 'LICENSE-DATA.md'))
    shutil.copy2(os.path.join(TOP, 'pipeline', 'PUBLIC_CITATION.cff'), os.path.join(OUT, 'CITATION.cff'))
    open(os.path.join(OUT, '.gitignore'), 'w').write(
        '# Not part of the public copy (see README.md): clones, PDFs, saved pages, IEEE exports\n'
        'repos/\npdfs/\nwebsites/\nexport*.csv\n*.pdf\n__pycache__/\n*.log\n')
    # Safety check: no abstract left in any CSV or JSON.
    for root, _, files in os.walk(OUT):
        if '.git' in root: continue
        for f in files:
            p = os.path.join(root, f)
            if f.endswith('.csv') and has_abstract(p):
                raise SystemExit(f'abstract column left in {p}')
            if f == 'papers.json' and any('ab' in r for r in json.load(open(p))):
                raise SystemExit(f'abstracts left in {p}')
    print(f'{n} files -> {OUT} ({stripped} CSVs without abstracts)')


if __name__ == '__main__':
    main()
