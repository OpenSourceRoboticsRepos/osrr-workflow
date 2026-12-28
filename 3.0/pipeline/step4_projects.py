#!/usr/bin/env python3
"""Workflow 3.0, step 4: open the project pages found in step 3 and look for the repository they link.
Only papers with no repository in the abstract. Pages are kept in cache/pages/ (one gzipped JSON per address), so
reruns are offline; pages saved by workflow 2.0 are reused. Writes projects.csv: doi, source, site, status, repo, labelled (the link says Code, GitHub or Source), candidates.

    python3 pipeline/step4_projects.py [--source abstract]     # --source: only the pages named in that source"""
import glob, gzip, hashlib, html as H, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from urllib.parse import urljoin, unquote
import pandas as pd, requests
from bs4 import BeautifulSoup
from common import *
from pdf_links import flat

HEAD = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) research-link-checker'}
# Links that are not the paper's code: page templates and their credits, common tools
IGNORE = re.compile(r'nerfies|google/safevalues|page[\w\-]*template|jekyll|jgthms/bulma|/awesome-|\.github\.io$|facebookresearch/(sam2|dinov2|segment-anything)$|'
                    r'IsaacGymEnvs|ManiSkill-Learn|whatwg/|/al-folio|/-folio\b|[-_]theme$|/bulma|academic-project|dcloudio|twbs/', re.I)
OLD = {os.path.basename(f): f for f in glob.glob(P('..', '2.0', '*', '*', 'websites', '*.json.gz'))}


def private(d):
    """Google answers 200 with its sign-in form for a private or deleted Google Site: that page was not read."""
    return dict(final=d['final'], status='sign-in') if d['status'] == 'ok' and re.match(r'https?://accounts\.google\.', d['final']) else d


def page(url):
    k = hashlib.sha1(url.encode()).hexdigest() + '.json.gz'; c = P('cache', 'pages', k)
    for f in (c, OLD.get(k)):
        if f and os.path.isfile(f): return private(json.load(gzip.open(f, 'rt')))
    try:
        r = requests.get(url, headers=HEAD, timeout=30)
        d = dict(final=r.url, status=f'HTTP {r.status_code}') if r.status_code >= 400 else dict(final=r.url, status='ok', html=r.text[:3_000_000])
        if repo(r.url): d = dict(final=r.url, status='redirect')            # a short link to a repository
    except Exception as e: d = dict(final='', status=type(e).__name__)
    json.dump(d, gzip.open(c + '.tmp' + str(id(d)), 'wt')); os.replace(c + '.tmp' + str(id(d)), c)
    return private(d)


def pick(final, text, site, title):
    """The page's links to repositories, best first: one labelled Code / GitHub / Source, then the name most like the project's."""
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S); c = {}
    for a in BeautifulSoup(text, 'html.parser').find_all('a', href=True):
        h = unquote(urljoin(final, a['href'])); q = re.search(r'[?&]q=(https?://[^&]+)', h); u = repo(q.group(1) if q else h)
        if u and not IGNORE.search(u): c.setdefault(u, a.get_text(' ', strip=True)[:40])
    for m in REPO.finditer(unquote(H.unescape(text.replace('\\u003d', '=').replace('\\/', '/')))):
        u = repo(m.group(0)) if m.group(0).startswith('http') else ''
        if u and not IGNORE.search(u): c.setdefault(u, '')
    host, path = re.match(r'(?:https?://)?([^/]+)/?([^/]*)', site.lower()).groups()
    def score(u):
        owner, name = u.rstrip('/').split('/')[-2:]; t = c[u]
        if host == owner.lower() + '.github.io' and name.lower() in (path, owner.lower()) and re.fullmatch(r'\W*(website\s+)?source(\s+code)?\W*', t, re.I):
            return -1                                                       # the page's own source
        w = {flat(x) for x in re.split(r'[-_.\s]+|(?<=[a-z])(?=[A-Z])', name) + [name] if len(flat(x)) >= 4}
        return 10 * bool(re.search(r'\b(code|github|source)\b', t, re.I)) + sum(2 * (x in flat(site)) + (x in flat(title)) for x in w) + (flat(t) == flat(name))
    r = sorted(c, key=lambda u: -score(u)); return r, bool(r) and score(r[0]) >= 10


def parse(job):
    u, title = job; g = page(u)
    return ([repo(g['final'])], True) if g['status'] == 'redirect' else pick(g['final'], g['html'], u, title) if g['status'] == 'ok' else ([], False)


def main():
    C = candidates(need_abstracts=True).set_index('DOI'); k = pd.read_csv(P('links.csv'), dtype=str, keep_default_na=False) if os.path.isfile(P('links.csv')) else None
    if '--source' in sys.argv:                                              # before links.csv exists: the abstracts
        from step3_links import abstract_links
        jobs = [(d, 'abstract', u) for d, a in C.Abstract.items() for r, s in [abstract_links(a)] if not r for u in s]
    else:
        got = set(k[(k.kind == 'repo') & (k.source == 'abstract')].doi); s = k[(k.kind == 'site') & ~k.doi.isin(got) & ~k.url.str.contains(NOT_SITE)]
        s = s[s.groupby(['doi', 'source']).cumcount() < 4]                   # the first four pages of each source
        jobs = [(r.doi, r.source, r.url) for r in s.itertuples()]
    urls = list(dict.fromkeys(j[2] for j in jobs)); print(len(jobs), 'links to', len(urls), 'project pages', flush=True)
    with ThreadPoolExecutor(24) as ex: pages = dict(zip(urls, ex.map(lambda u: page(u)['status'], urls)))
    out = []
    with ProcessPoolExecutor(6) as ex:
        for (d, src, u), (g, lab) in zip(jobs, ex.map(parse, [(u, C.loc[d, 'Document Title']) for d, src, u in jobs], chunksize=25)):
            out.append((d, src, u, pages[u], g[0] if g else '', lab, ' '.join(g[:8])))
    o = pd.DataFrame(out, columns=['doi', 'source', 'site', 'status', 'repo', 'labelled', 'candidates']); o.to_csv(P('projects.csv'), index=False)
    print(o.groupby('source').agg(pages=('site', 'size'), ok=('status', lambda s: s.isin(['ok', 'redirect']).sum()), repo=('repo', lambda s: (s != '').sum())).to_string())


if __name__ == '__main__': main()
