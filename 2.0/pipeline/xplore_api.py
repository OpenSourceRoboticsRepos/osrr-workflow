"""IEEE Xplore API search (key in ~/.xplore_key, never printed). 200 calls a day, 200 records a call.
python3 pipeline/xplore_api.py OUT.csv key=value ...   e.g. publication_title="IEEE Robotics and Automation Letters"
publication_year=2025 querytext='("Full Text & Metadata":github)'   (pages through all results)"""
import sys, os, json, time, requests, pandas as pd
KEY = open(os.path.expanduser('~/.xplore_key')).read().strip()
out, params = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
rows, start, total = [], 1, None
while total is None or start <= total:
    r = requests.get('https://ieeexploreapi.ieee.org/api/v1/search/articles',
                     params=dict(params, apikey=KEY, format='json', max_records=200, start_record=start), timeout=60)
    if r.status_code != 200:
        sys.exit(f'HTTP {r.status_code}: {r.text[:300].replace(KEY, "***")}')
    j = r.json(); total = j.get('total_records', 0)
    rows += j.get('articles', []); start += 200; time.sleep(0.5)
    print(f'{len(rows)}/{total}', file=sys.stderr)
pd.json_normalize(rows).to_csv(out, index=False)
print(total, 'records ->', out)
