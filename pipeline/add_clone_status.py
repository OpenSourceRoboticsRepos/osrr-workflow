"""Step 4. Add repo_folder and clone_status columns to the CSV from repos/clone_log.tsv, and replace
code URLs garbled by PDF extraction with the corrected ones in curation.URL_FIX.
clone_status: cloned | not_cloned (exists, not cloned: new repositories since 2026-12-01, see clone.sh)
              | not_found (repo deleted/private/wrong) | invalid_url (garbled or org-only URL)
              | not_attempted (data_only papers, which list_repos.py leaves out; or urls.txt older
              than the CSV) | '' (no repo URL). Since 2026-11-30 promised papers are cloned too."""
import re
import pandas as pd
from common import CSV, REPOS, curation, repo_root

FIX = curation('URL_FIX', {})

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})  # keep step 6's counts as integers
log = pd.read_csv(f'{REPOS}/clone_log.tsv', sep='\t', names=['url', 'folder', 'result']).set_index('url')

k['code_url'] = k['code_url'].replace(FIX)
k['code_url'] = k['code_url'].mask(k['code_url'] == '')  # a URL_FIX to '' removes a wrong URL
if 'code_url_source' in k:
    k.loc[k.code_url.isna(), 'code_url_source'] = ''
folders, status = [], []
for _, r in k.iterrows():
    u = r.code_url
    if pd.isna(u):
        folders.append(''); status.append(''); continue
    root = repo_root(u)
    if root in log.index:
        res = log.loc[root, 'result']
        ok = res in ('ok', 'exists', 'partial')
        folders.append(log.loc[root, 'folder'] if ok else '')
        status.append('cloned' if ok else 'not_cloned' if res == 'not_cloned' else 'not_found')
    else:
        folders.append('')
        # list_repos.py leaves out URLs without owner/repo (invalid_url) and data_only papers.
        ok_url = re.match(r'^https://[^/]+/[^/]+/[^/]+', u)
        status.append('not_attempted' if r.code_status == 'data_only' or ok_url else 'invalid_url')
k['repo_folder'] = folders
k['clone_status'] = status
k.to_csv(CSV, index=False)
print(pd.crosstab(k.code_status, k.clone_status.replace('', 'no_repo_url')))
