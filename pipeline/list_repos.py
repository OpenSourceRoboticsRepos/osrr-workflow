"""Step 3a. Write repos/urls.txt: the repository roots (https://host/owner/repo) of the code_url
of 'available' and 'promised' papers, after applying curation.URL_FIX. 'data_only' repositories
are not cloned (datasets can take many GB); add_clone_status.py records them as not_attempted. URLs without an owner/repo path (organization
links, garbled URLs) are left out; add_clone_status.py records them as invalid_url.
Check new URLs with `git ls-remote` before cloning, and add corrections to curation.URL_FIX."""
import os, re
import pandas as pd
from common import CSV, REPOS, curation, repo_root

FIX = curation('URL_FIX', {})

k = pd.read_csv(CSV)
urls = [FIX.get(u, u) for u in k[(k.code_status != 'data_only') & k.code_url.notna()].code_url]
roots = list(dict.fromkeys(repo_root(u) for u in urls if re.match(r'^https://[^/]+/[^/]+/[^/]+', u)))
os.makedirs(REPOS, exist_ok=True)
open(os.path.join(REPOS, 'urls.txt'), 'w').write(''.join(r + '\n' for r in roots))
print(f'{len(roots)} repositories -> {REPOS}/urls.txt; {len(urls) - len(roots)} URLs without owner/repo left out')
