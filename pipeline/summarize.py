"""Combined table of all conference folders. Run from the top-level folder after steps 1-7:
    python3 pipeline/summarize.py > summary_2015_2026_table.md
Reads every <CONF>/<YEAR>/<CONF>_<YEAR>_code_available.csv and its export*.csv files, and
prints one Markdown table per venue plus a total row. Repository columns count unique
cloned repositories of 'available' papers (a repository linked by two papers counts once).
A last table covers the repositories of 'promised' papers (cloned since 2026-11-30;
'data_only' repositories are not cloned): how many there are, how many hold no code files yet (only README, licence,
images and similar; see CODE_EXT), and their Docker/ROS use. Papers with code_status 'page_code' (the
abstract says nothing about code but links a project page that links the repository; since 2026-12-02)
are left out of the venue tables and get their own table, as do those with code_status 'paper_code' (the
abstract says nothing about code, but the code link is known from an earlier study; since 2026-12-08) and
'fulltext_code' (the abstract says nothing about code, but the paper's full text links it; since 2026-12-13). The last table (since 2026-12-06) counts the Docker
replications of inbox/replications.csv (results of the separate Replication project) by folder."""
import glob, os, subprocess
import pandas as pd

def row(folder):
    conf, year = folder.split(os.sep)[-2:]
    papers = sum(len(pd.read_csv(f)) for f in glob.glob(f'{folder}/export*.csv'))
    k = pd.read_csv(f'{folder}/{conf}_{year}_code_available.csv', keep_default_na=False, dtype=str)
    get = lambda c: k[c] if c in k else pd.Series('', index=k.index)
    c = k[(get('clone_status') == 'cloned') & (k.code_status == 'available')].drop_duplicates('repo_folder')
    col = lambda name: c[name] if name in c else pd.Series('', index=c.index)
    ros = col('readme_ros')
    return dict(venue=conf, year=int(year), papers=papers, mentions=int((~k.code_status.isin(['page_code', 'paper_code', 'fulltext_code'])).sum()),
                available=int((k.code_status == 'available').sum()),
                cloned=len(c),
                docker=int((col('readme_docker') == 'yes').sum()),
                docker_files=int(((col('readme_docker') == 'yes') | (col('own_docker') == 'True')).sum()),
                ros=int((ros == 'yes').sum()), ros_any=int(ros.isin(['yes', 'optional', 'data']).sum()),
                ros2=int(c[ros == 'yes'].ros_version.isin(['ROS2', 'ROS1+ROS2']).sum()) if len(c) else 0,
                pixi=int((col('readme_pixi') == 'yes').sum()))

def pct(a, b):
    return f'{a} ({100 * a / b:.0f}%)' if b else str(a)

def table(rows, title):
    print(f'### {title}\n')
    print('| Year | Papers | Code mentioned | `available` | Cloned repos | README Docker | Docker files | README ROS | of which ROS 2 | pixi |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for r in rows + [dict(year='**Total**', **{k: sum(x[k] for x in rows) for k in rows[0] if k not in ('venue', 'year')})]:
        print(f"| {r['year']} | {r['papers']:,} | {r['mentions']} ({100 * r['mentions'] / r['papers']:.1f}%) | {r['available']} | "
              f"{r['cloned']} | {pct(r['docker'], r['cloned'])} | {pct(r['docker_files'], r['cloned'])} | "
              f"{pct(r['ros'], r['cloned'])} | {r['ros2']} | {r['pixi']} |")
    print()

CODE_EXT = {'.py', '.ipynb', '.c', '.cc', '.cpp', '.cxx', '.h', '.hh', '.hpp', '.cu', '.m', '.jl', '.rs',
            '.java', '.kt', '.js', '.ts', '.go', '.lua', '.r', '.scala', '.cs', '.swift', '.sh', '.urdf',
            '.xacro', '.launch', '.yaml', '.yml', '.toml', '.cmake', '.mat', '.slx', '.ino'}
CODE_NAMES = {'CMakeLists.txt', 'Makefile', 'setup.py', 'package.xml', 'Dockerfile'}

def untracked(path):
    # as in common.untracked (common.py can't be imported from the top level)
    out = subprocess.run(['git', '-C', path, 'ls-files', '--others', '-z'], capture_output=True, text=True)
    return set(out.stdout.split('\0')) - {''} if out.returncode == 0 else set()

def has_code(path):
    # files git does not track and submodules initialized later are not the clone's (see common.walk_files)
    skip = untracked(path)
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d != '.git' and not os.path.exists(os.path.join(root, d, '.git'))]
        if any((f in CODE_NAMES or os.path.splitext(f)[1].lower() in CODE_EXT)
               and os.path.relpath(os.path.join(root, f), path) not in skip for f in files):
            return True
    return False

def later_row(folder):
    conf, year = folder.split(os.sep)[-2:]
    k = pd.read_csv(f'{folder}/{conf}_{year}_code_available.csv', keep_default_na=False, dtype=str)
    k = k[k.code_status == 'promised']
    get = lambda c: k[c] if c in k else pd.Series('', index=k.index)
    c = k[get('clone_status') == 'cloned'].drop_duplicates('repo_folder')
    code = sum(has_code(f'{folder}/repos/{f}') for f in c.repo_folder)
    col = lambda name: c[name] if name in c else pd.Series('', index=c.index)
    return dict(venue=conf, year=year, linked=int((get('code_url') != '').sum()),
                cloned=len(c), not_found=int((get('clone_status') == 'not_found').sum()),
                code=code, empty=len(c) - code,
                docker=int(((col('readme_docker') == 'yes') | (col('own_docker') == 'True')).sum()),
                ros=int((col('readme_ros') == 'yes').sum()))

rows = [row(os.path.dirname(f)) for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'))]
for venue in sorted({r['venue'] for r in rows}):
    table([r for r in rows if r['venue'] == venue], venue)

later = [later_row(os.path.dirname(f)) for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'))]
later = [r for r in later if r['linked']]
print('### Repositories of `promised` papers\n')
print('| Folder | Papers with a link | Not found | Cloned repos | With code files | No code yet | Docker | README ROS |')
print('|---|---|---|---|---|---|---|---|')
for r in later + [dict(venue='**Total**', year='', **{k: sum(x[k] for x in later) for k in later[0] if k not in ('venue', 'year')})]:
    print(f"| {r['venue']} {r['year']} | {r['linked']} | {r['not_found']} | {r['cloned']} | {r['code']} | {r['empty']} | {r['docker']} | {r['ros']} |")
print()

def page_row(folder, status='page_code'):
    conf, year = folder.split(os.sep)[-2:]
    k = pd.read_csv(f'{folder}/{conf}_{year}_code_available.csv', keep_default_na=False, dtype=str)
    k = k[k.code_status == status]
    get = lambda c: k[c] if c in k else pd.Series('', index=k.index)
    c = k[get('clone_status') == 'cloned'].drop_duplicates('repo_folder')
    col = lambda name: c[name] if name in c else pd.Series('', index=c.index)
    return dict(venue=conf, year=year, papers=len(k), cloned=len(c),
                not_found=int((get('clone_status') == 'not_found').sum()),
                docker=int((col('readme_docker') == 'yes').sum()), ros=int((col('readme_ros') == 'yes').sum()))

pages = [page_row(os.path.dirname(f)) for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'))]
pages = [r for r in pages if r['papers']]
if pages:
    print('### Code only on the project page (`page_code`)\n')
    print('| Folder | Papers | Cloned repos | Not found | README Docker | README ROS |')
    print('|---|---|---|---|---|---|')
    for r in pages + [dict(venue='**Total**', year='', **{k: sum(x[k] for x in pages) for k in pages[0] if k not in ('venue', 'year')})]:
        print(f"| {r['venue']} {r['year']} | {r['papers']} | {r['cloned']} | {r['not_found']} | {pct(r['docker'], r['cloned'])} | {pct(r['ros'], r['cloned'])} |")
    print()

found = [page_row(os.path.dirname(f), 'paper_code') for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'))]
found = [r for r in found if r['papers']]
if found:
    print('### Code known from an earlier study (`paper_code`)\n')
    print('| Folder | Papers | Cloned repos | Not found | README Docker | README ROS |')
    print('|---|---|---|---|---|---|')
    for r in found + ([dict(venue='**Total**', year='', **{k: sum(x[k] for x in found) for k in found[0] if k not in ('venue', 'year')})] if len(found) > 1 else []):
        print(f"| {r['venue']} {r['year']} | {r['papers']} | {r['cloned']} | {r['not_found']} | {pct(r['docker'], r['cloned'])} | {pct(r['ros'], r['cloned'])} |")
    print()

full = [page_row(os.path.dirname(f), 'fulltext_code') for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'))]
full = [r for r in full if r['papers']]
if full:
    print('### Code linked only in the full text (`fulltext_code`)\n')
    print('| Folder | Papers | Cloned repos | Not found | README Docker | README ROS |')
    print('|---|---|---|---|---|---|')
    for r in full + ([dict(venue='**Total**', year='', **{k: sum(x[k] for x in full) for k in full[0] if k not in ('venue', 'year')})] if len(full) > 1 else []):
        print(f"| {r['venue']} {r['year']} | {r['papers']} | {r['cloned']} | {r['not_found']} | {pct(r['docker'], r['cloned'])} | {pct(r['ros'], r['cloned'])} |")
    print()


# Docker replications (since 2026-12-06): inbox/replications.csv is a copy of the results of the separate,
# private project Replication (see inbox/README.md). Only rows whose venue, year and repository match a
# paper's repo_folder are counted, so links dropped from the collection since are left out.
REPL = 'inbox/replications.csv'
if os.path.exists(REPL):
    rp = pd.read_csv(REPL, keep_default_na=False, dtype=str)
    linked = set()
    for f in glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv'):
        conf, year = os.path.dirname(f).split(os.sep)[-2:]
        k = pd.read_csv(f, keep_default_na=False, dtype=str)
        if 'repo_folder' in k:
            linked |= {(conf, year, r) for r in k.repo_folder if r}
    rp = rp[[(v, y, r) in linked for v, y, r in zip(rp.venue, rp.year, rp.repo)]]
    RES = ['success', 'partial', 'not_replicable', 'skipped_nn', 'failed']
    reps = []
    for (v, y), g in rp.groupby(['venue', 'year']):
        reps.append(dict(venue=v, year=y, papers=len(g), log=int((g.fork_branch != '').sum()),
                         **{res: int((g.result == res).sum()) for res in RES}))
    if reps:
        print('### Docker replications\n')
        print('| Folder | Papers attempted | Replicated | Partly replicated | Not replicable | Skipped (NN training) | Failed | Public log |')
        print('|---|---|---|---|---|---|---|---|')
        for r in reps + [dict(venue='**Total**', year='', **{k: sum(x[k] for x in reps) for k in reps[0] if k not in ('venue', 'year')})]:
            print(f"| {r['venue']} {r['year']} | {r['papers']} | {pct(r['success'], r['papers'])} | {r['partial']} | "
                  f"{r['not_replicable']} | {r['skipped_nn']} | {r['failed']} | {r['log']} |")
        print()
