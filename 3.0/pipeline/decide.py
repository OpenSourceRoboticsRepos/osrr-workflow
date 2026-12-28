#!/usr/bin/env python3
"""Workflow 3.0: one repository per paper, from links.csv (step 3) and projects.csv (step 4), and its health (step 5).

    python3 pipeline/decide.py             # writes papers.csv, wanted.csv, summary.json; resumable (health.jsonl)

Order of trust, the first that gives a repository that exists wins (one that is gone is kept only if nothing else is found):
  1 abstract            a repository in the abstract
  2 abstract_project    the repository linked by the project page that the abstract names
  3 arxiv_abstract      a repository, or a project page's, in the arXiv abstract or comments
  4 arxiv_pdf, ieee_pdf a repository in the text: score 2 or more and ahead of the next one (pdf_links.py)
  5 pdf_project         the repository of a project page in the text, if it is labelled as code or named after the paper
Names that the PDF cut at an underscore ('foon api') are completed with the words that follow, if the owner has that repository. Addresses that the PDF broke are repaired: if owner/name does not exist, the owner's one repository whose name is the same
without punctuation, or that the broken name begins, is taken (column repaired).
corrections.csv (doi, code_url, reason), the hand review, is applied last; code_url_auto keeps the automatic answer."""
import collections, datetime, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import health
from common import *
from pdf_links import flat, named
RF = P('cache', 'owner_repos.json')
OWN = json.load(open(RF)) if os.path.isfile(RF) else {}


def owner_repos(o):
    """The names of an owner's repositories (the 300 pushed last)."""
    if o not in OWN:
        names = []
        for n in (1, 2, 3):
            p = subprocess.run(['gh', 'api', f'users/{o}/repos?per_page=100&sort=pushed&page={n}', '--jq', '.[].name'], capture_output=True, text=True, timeout=60)
            if p.returncode and '404' not in p.stderr: return []                # not cached: asked again next time
            names += p.stdout.split() if not p.returncode else []
            if p.returncode or len(p.stdout.split()) < 100: break
        OWN[o] = names
    return OWN[o]


def repair(u):
    if '//github.com/' not in u: return ''
    o, n = u.rstrip('/').split('/')[-2:]; names = owner_repos(o)
    same = [x for x in names if flat(x) == flat(n)]
    pre = [x for x in names if len(flat(n)) >= 3 and flat(x).startswith(flat(n))] or [x for x in names if len(flat(x)) >= 5 and flat(n).startswith(flat(x))]
    hit = same if len(same) == 1 else pre if len(pre) == 1 else []
    return f'https://github.com/{o}/{hit[0]}' if hit else ''


def extend(u, after):
    """'owner/foon' followed by 'api cup drinking' -> 'owner/foon_api', if the owner has it."""
    if '//github.com/' not in u or not after: return u
    o, n = u.rstrip('/').split('/')[-2:]; names = {flat(x): x for x in owner_repos(o)}; w = after.split()
    for k in range(min(7, len(w)), 0, -1):
        x = names.get(flat(n + ''.join(w[:k])))
        if x and flat(x) != flat(n): return f'https://github.com/{o}/{x}'
    return u


def options(C):
    """doi -> [(source, url, context)] in order of trust."""
    k = pd.read_csv(P('links.csv'), dtype=str, keep_default_na=False); p = pd.read_csv(P('projects.csv'), dtype=str, keep_default_na=False)
    kr = {g: d for g, d in k[k.kind == 'repo'].groupby(['doi', 'source'], sort=False)}; pr = {g: d for g, d in p[p.repo != ''].groupby(['doi', 'source'], sort=False)}
    todo = list({(x.url, x.after) for x in k[(k.kind == 'repo') & (k.after != '')].itertuples() if float(x.score) >= 1})
    with ThreadPoolExecutor(8) as ex: full = dict(zip(todo, ex.map(lambda t: extend(*t), todo)))
    json.dump(OWN, open(RF, 'w'))
    out = collections.defaultdict(list)
    for d, r in C.iterrows():
        add = lambda s, u, c='': out[d].append((s, u, c))
        for u in kr[d, 'abstract'].url if (d, 'abstract') in kr else []: add('abstract', u)
        for x in pr[d, 'abstract'].itertuples() if (d, 'abstract') in pr else []: add('abstract_project', x.repo, x.site)
        for u in kr[d, 'arxiv_abstract'].url if (d, 'arxiv_abstract') in kr else []: add('arxiv_abstract', u)
        for x in pr[d, 'arxiv_abstract'].itertuples() if (d, 'arxiv_abstract') in pr else []: add('arxiv_project', x.repo, x.site)
        for s in ('arxiv_pdf', 'ieee_pdf'):
            if (d, s) in kr:
                q = {}
                for x in kr[d, s].itertuples():                       # a cut name and the full one are the same candidate
                    u = full.get((x.url, x.after), x.url)
                    if u.lower() not in q or float(x.score) > q[u.lower()][1]: q[u.lower()] = (u, float(x.score), x.context)
                q = sorted(q.values(), key=lambda c: -c[1])
                if q[0][1] >= 2 and (len(q) == 1 or q[0][1] > q[1][1]): add(s, q[0][0], q[0][2])
        for s in ('arxiv_pdf', 'ieee_pdf'):
            for x in pr[d, s].itertuples() if (d, s) in pr else []:
                n, a = named(x.site.rstrip('/') if x.site.count('/') > 3 else x.site.rstrip('/') + '/x', r['Document Title'], r.Authors); m, b = named(x.repo, r['Document Title'], r.Authors)
                if x.labelled == 'True' or n or a or m or b: add('pdf_project', x.repo, x.site)
    return out


def main():
    today = datetime.date.today().isoformat(); C = candidates().set_index('DOI'); O = options(C)
    H = health.check([u for v in O.values() for _, u, _ in v], today); st = lambda u: H[u.lower()]['state']
    broken = list(dict.fromkeys(u for v in O.values() for _, u, _ in v if st(u) == 'gone'))
    with ThreadPoolExecutor(6) as ex: fix = dict(zip(broken, ex.map(repair, broken)))
    json.dump(OWN, open(RF, 'w')); H = health.check([u for u in fix.values() if u], today)
    rows = []
    for d, r in C.iterrows():
        best = None
        for s, u, c in O.get(d, []):
            v, rep = (fix[u], u) if fix.get(u) and st(fix[u]) != 'gone' else (u, '')
            if best is None or (st(best[1]) == 'gone' and st(v) != 'gone'): best = (s, v, c, rep)
        rows.append((best or ('', '', '', '')))
    C['code_url_auto'] = [x[1] for x in rows]; C['source'] = [x[0] for x in rows]; C['context'] = [x[2] for x in rows]; C['repaired_from'] = [x[3] for x in rows]
    C['agree'] = [sum(u.lower() == x[1].lower() for u in {(s, u) for s, u, _ in O.get(d, [])} for u in [u[1]]) if x[1] else 0 for d, x in zip(C.index, rows)]
    C['code_url'] = C.code_url_auto; C['correction'] = ''
    if os.path.isfile(P('corrections.csv')):
        for x in pd.read_csv(P('corrections.csv'), dtype=str, keep_default_na=False).itertuples():
            if x.doi in C.index: C.loc[x.doi, ['code_url', 'correction']] = [x.code_url, x.reason]
        H = health.check([u for u in C.code_url if u], today)
    for f in ('state', 'moved', 'archived', 'fork', 'stars', 'created', 'pushed', 'commits', 'license', 'language', 'code_kb', 'size_kb', 'releases', 'open_issues', 'soon', 'checked'):
        C['repo_' + f] = [H[u.lower()].get(f, '') if u else '' for u in C.code_url]
    arx = pd.read_csv(P('arxiv.csv'), dtype=str, keep_default_na=False).set_index('doi'); C['arxiv_id'] = arx.arxiv_id.reindex(C.index).fillna('')
    k = pd.read_csv(P('links.csv'), dtype=str, keep_default_na=False); read = k[k.kind == 'read'].groupby('doi').source.agg('+'.join)
    C['pdf_read'] = read.reindex(C.index).fillna('')
    keep = ['venue', 'year', 'arnumber', 'Document Title', 'Authors', 'found_by', 'arxiv_id', 'pdf_read', 'code_url', 'code_url_auto', 'source', 'agree', 'repaired_from', 'correction', 'context'] + [c for c in C if c.startswith('repo_')]
    C[keep].to_csv(P('papers.csv'))
    w = C[(C.code_url == '') & ~C.pdf_read.str.contains('ieee') & (C.arxiv_id == '') & (C.correction == '')]
    # found only by the Google Sites search and with a project page in the abstract: that page was read, and Xplore sees no code host in the text
    j = pd.read_csv(P('projects.csv'), dtype=str, keep_default_na=False); seen = set(j[(j.source == 'abstract') & (j.status == 'ok')].doi)
    w = w[~((w.found_by == 'google_sites') & w.index.isin(seen))]
    w.assign(xplore='https://ieeexplore.ieee.org/document/' + w.arnumber, save_as=w.arnumber + '.pdf')[['venue', 'year', 'xplore', 'Document Title', 'save_as']].to_csv(P('wanted.csv'))
    print(len(C), 'papers;', (C.code_url != '').sum(), 'with a repository;', C.source.value_counts().to_dict()); print('repaired', (C.repaired_from != '').sum(), '; IEEE PDFs wanted', len(w)); print(C.repo_state.value_counts().to_dict())


if __name__ == '__main__': main()
