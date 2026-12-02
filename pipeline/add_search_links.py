"""Step 2c. Repositories found by searching GitHub (pipeline/find_github.py, every match checked by
hand), for 'available' and 'promised' papers that still have no code_url after steps 1-2b. Reads
search_links.csv in the conference folder (doi, code_url, match, note) and sets code_url and
code_url_source = 'github_search'. These links are not given by the paper: the repository was
identified by its title (in the README or description) and an author, so they are counted apart from
the authors' own links. Run after step 2b (steps 2 and 2b undo this step when they run again), then
steps 3a-8."""
import os
import pandas as pd
from common import CSV

if not os.path.isfile('search_links.csv'):
    print('no search_links.csv; nothing to add'); raise SystemExit
links = pd.read_csv('search_links.csv', dtype=str, keep_default_na=False)
url_of = {d: u for d, u in zip(links.doi, links.code_url) if u}

k = pd.read_csv(CSV, dtype={'ros_packages': 'Int64'})
k.loc[k.code_url_source == 'github_search', ['code_url', 'code_url_source']] = [None, '']  # undo an earlier run
n = 0
for i, r in k.iterrows():
    if r.code_status in ('available', 'promised') and pd.isna(r.code_url) and r.DOI in url_of:
        k.loc[i, ['code_url', 'code_url_source']] = [url_of[r.DOI], 'github_search']; n += 1
k.to_csv(CSV, index=False)
print(f'{n} code URLs from the GitHub search ({len(url_of)} in search_links.csv) -> {CSV}')
