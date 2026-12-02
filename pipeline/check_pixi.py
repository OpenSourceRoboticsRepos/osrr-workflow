"""Step 7. Check each cloned repo for pixi usage and add columns to the CSV:
  readme_pixi  yes        README mentions pixi
               no         README does not mention pixi
               no_readme  no README at the repo root
  pixi_files   pixi.toml, pixi.lock, and pyproject.toml files with a [tool.pixi] table, anywhere in the repo
  pixi_text    other text files that mention pixi (docs, scripts, Dockerfiles, CI), excluding the files above"""
import os, re
import pandas as pd
from common import CSV, curation, readme_text, walk_files

PIXI = re.compile(r'\bpixi\b', re.I)
TOOL_PIXI = re.compile(r'^\s*\[tool\.pixi', re.M)
TEXT_EXT = re.compile(r'\.(md|rst|txt|sh|bash|ya?ml|toml|cfg|ini|py|json)$|^(Dockerfile.*|Makefile|\.gitignore)$', re.I)

def readme_pixi(d):
    t = readme_text(d)
    return 'no_readme' if t is None else ('yes' if PIXI.search(t) else 'no')

def scan(d):
    files, text = [], []
    for rel, p in walk_files(d):
        f = rel.rsplit('/', 1)[-1]
        if f in ('pixi.toml', 'pixi.lock'):
            files.append(rel)
        elif TEXT_EXT.search(f) and os.path.isfile(p) and os.path.getsize(p) < 5_000_000:  # skips broken symlinks
            t = open(p, errors='ignore').read()
            if f == 'pyproject.toml' and TOOL_PIXI.search(t):
                files.append(rel)
            elif PIXI.search(t) and not ('/' not in rel and re.match(r'readme', f, re.I)):
                text.append(rel)  # root README is covered by readme_pixi
    return ';'.join(sorted(files)), ';'.join(sorted(text))

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})  # keep step 6's counts as integers
k['readme_pixi'] = k.repo_folder.map(lambda d: readme_pixi(d) if isinstance(d, str) else '')
res = k.repo_folder.map(lambda d: scan(d) if isinstance(d, str) else ('', ''))
k['pixi_files'] = res.str[0]
k['pixi_text'] = res.str[1]
k.to_csv(CSV, index=False)
c = k[k.clone_status == 'cloned']
print(pd.crosstab(c.readme_pixi, c.pixi_files.fillna('') != '', colnames=['has pixi files']))
for _, r in c[(c.pixi_files.fillna('') != '') | (c.pixi_text.fillna('') != '')].iterrows():
    print(f'{r.repo_folder}: files={r.pixi_files or "-"} text={r.pixi_text or "-"}')
