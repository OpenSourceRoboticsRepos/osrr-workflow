#!/usr/bin/env python3
"""Step 2 through the IEEE Xplore API instead of the exports made by hand on its website: the papers of the five venues with a
code host in Xplore's "full text & metadata". Needs a free key (https://developer.ieee.org, "Metadata Search"), in the variable
XPLORE_API_KEY or the file ~/.xplore_key.

    python3 pipeline/step2_search.py [--years 2016-2026] [--out searches_api]

Writes OUT/<host>/<VENUE>.csv with the columns of Xplore's exports; `SEARCHES=searches_api ./run.sh`, or `./run.sh --api` for both,
reads them instead of searches/. A key allows 200 calls a day; 2016-2026 takes about 70. Every answer is kept in
cache/xplore_api/, so that a run cut by the limit goes on the next day; delete that folder to search again."""
import argparse, datetime, hashlib, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, requests
from common import P

API = 'https://ieeexploreapi.ieee.org/api/v1/search/articles'
# the term must name the field: a plain querytext=github finds about half of the papers
TERMS = {'github': 'github', 'gitlab': 'gitlab', 'bitbucket': 'bitbucket', 'sourceforge': 'sourceforge', 'google_sites': '"sites.google.com"'}
# title to search for, and the exact titles to keep (the API also returns publications with similar names)
VENUES = {'ICRA': ('International Conference on Robotics and Automation (ICRA)', r'\d{4} (IEEE )?International Conference on Robotics and Automation \(ICRA\)'),
          'IROS': ('International Conference on Intelligent Robots and Systems (IROS)', r'\d{4} IEEE/RSJ International Conference on Intelligent Robots and Systems \(IROS\)'),
          'RAL': ('IEEE Robotics and Automation Letters', r'IEEE Robotics and Automation Letters'),
          'RAM': ('IEEE Robotics & Automation Magazine', r'IEEE Robotics & Automation Magazine'),
          'TRO': ('IEEE Transactions on Robotics', r'IEEE Transactions on Robotics')}
calls = 0


def key():
    k = os.environ.get('XPLORE_API_KEY', '').strip(); f = os.path.expanduser('~/.xplore_key')
    if not k and os.path.isfile(f): k = open(f).read().strip()
    return k or sys.exit('No API key: set XPLORE_API_KEY or write it in ~/.xplore_key (free at https://developer.ieee.org).')


def page(params):
    """One page of results, from the cache or the API."""
    global calls
    f = P('cache', 'xplore_api', hashlib.md5(json.dumps(params, sort_keys=True).encode()).hexdigest() + '.json')
    if os.path.isfile(f): return json.load(open(f))
    k = key(); why = ''
    for wait in (5, 20, 60, 0):
        try: r = requests.get(API, params=dict(params, apikey=k, format='json'), timeout=90)
        except requests.RequestException as e: r = None; why = type(e).__name__          # never the message: it holds the key
        calls += 1
        if r is not None:
            if r.status_code == 200:
                j = r.json()
                if 'total_records' in j: break
            why = f"HTTP {r.status_code} {r.headers.get('X-Mashery-Error-Code', '')} {r.text[:200].replace(k, '***')}"
            if r.status_code in (400, 401, 403, 429) and 'QPS' not in why.upper().replace('PER_SECOND', 'QPS'):
                sys.exit(f'Xplore refused the search: {why}\nIf the daily limit is reached, run this again tomorrow: it goes on where it stopped.')
        time.sleep(wait)
    else: sys.exit(f'Xplore does not answer ({why}). Run this again: it goes on where it stopped.')
    os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(j, open(f + '.part', 'w')); os.replace(f + '.part', f); time.sleep(.3)
    return j


def search(term, title, first, last):
    rows, start = [], 1
    while True:
        j = page(dict(querytext=f'("Full Text & Metadata":{term})', publication_title=title, start_year=first, end_year=last,
                      sort_field='article_number', sort_order='asc', max_records=200, start_record=start))
        rows += j.get('articles', []); start += 200
        if start > j['total_records']:
            if len(rows) != j['total_records']: sys.exit(f"{term}, {title}: {len(rows)} papers received of {j['total_records']}. Delete cache/xplore_api/ and run again.")
            return rows


def row(a):
    """A record of the API with the column names of Xplore's CSV exports."""
    au = sorted((a.get('authors') or {}).get('authors', []), key=lambda x: x.get('author_order', 0)); t = a.get('index_terms') or {}
    try: added = datetime.datetime.strptime(str(a.get('insert_date', '')), '%Y%m%d').strftime('%d %b %Y')
    except ValueError: added = ''
    terms = lambda k: ';'.join((t.get(k) or {}).get('terms', []))
    return {'Document Title': a.get('title', ''), 'Authors': '; '.join(x.get('full_name', '') for x in au), 'Author Affiliations': '; '.join(x.get('affiliation') or 'NA' for x in au),
            'Publication Title': a.get('publication_title', ''), 'Date Added To Xplore': added, 'Publication Year': a.get('publication_year', ''),
            'Volume': a.get('volume', ''), 'Issue': a.get('issue', ''), 'Start Page': a.get('start_page', ''), 'End Page': a.get('end_page', ''), 'Abstract': a.get('abstract', ''),
            'ISSN': a.get('issn', ''), 'ISBNs': a.get('isbn', ''), 'DOI': a.get('doi', ''), 'PDF Link': f"https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber={a['article_number']}",
            'Author Keywords': terms('author_terms'), 'IEEE Terms': terms('ieee_terms'), 'Article Citation Count': a.get('citing_paper_count', ''),
            'Patent Citation Count': a.get('citing_patent_count', ''), 'Publisher': a.get('publisher', ''), 'Document Identifier': a.get('content_type', '')}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--years', default='2016-2026'); ap.add_argument('--out', default='searches_api')
    o = ap.parse_args(); first, last = (o.years.split('-') * 2)[:2]; seen = set()
    key() if not os.path.isdir(P('cache', 'xplore_api')) else None
    with ThreadPoolExecutor(4) as ex:                                  # Xplore allows 10 calls a second; each takes a few seconds
        jobs = {(h, v): ex.submit(search, t, VENUES[v][0], int(first), int(last)) for h, t in TERMS.items() for v in VENUES}
    for host in TERMS:
        for v, (title, keep) in VENUES.items():
            got = jobs[host, v].result(); d = [row(a) for a in got if re.fullmatch(keep, a.get('publication_title', '').strip()) and a.get('doi')]
            os.makedirs(P(o.out, host), exist_ok=True); f = P(o.out, host, v + '.csv')
            if d: pd.DataFrame(d).to_csv(f, index=False)
            elif os.path.isfile(f): os.remove(f)
            seen |= {x['DOI'] for x in d}; print(f'{host:13}{v:5}{len(d):6} papers' + (f'  ({len(got) - len(d)} from other publications left out)' if len(got) > len(d) else ''), flush=True)
    print(f'{len(seen)} papers in all -> {o.out}/ ({calls} calls to the API)')


if __name__ == '__main__': main()
