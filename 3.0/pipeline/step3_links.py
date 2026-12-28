#!/usr/bin/env python3
"""Workflow 3.0, step 3: repository and project-page links of every candidate paper,
  a. in the abstract;  b. in the arXiv version (abstract, comments, PDF);  c. in the IEEE PDF, downloaded by hand.
Papers whose abstract gives a repository are not looked up on arXiv, and IEEE PDFs are only wanted for papers
that no other source resolves (wanted.csv). An arXiv PDF is downloaded only if the abstracts and their project pages give nothing. Writes links.csv: doi, source, kind (repo/site), url, score, context, after.

    python3 pipeline/step3_links.py [--cached]   # resumable (--cached: no new lookups); new arXiv lookups go 8 to a request, 3 s apart

PDFs are read from arxiv_pdfs/ and ieee_pdfs/ (named <arnumber>*.pdf) and from the folders of the earlier workflows."""
import csv, glob, os, re, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import xml.etree.ElementTree as ET
import pandas as pd
from common import *
import pdf_links as L
sys.path.insert(0, P('..', 'pipeline'))
cwd = os.getcwd()
import find_arxiv as A                       # the arXiv title search of the earlier workflows (changes directory)
os.chdir(cwd)
ARX = P('arxiv.csv')
FIELDS = ['doi', 'status', 'arxiv_id', 'links', 'urls']


def abstract_links(text):
    text = re.sub(r'(sites\.google\.com/)\s+', r'\1', text)
    text = re.sub(r'(github\.com|gitlab\.com|bitbucket\.org)\s*/\s*', r'\1/', text)
    repos = [repo(m.group(0)) for m in REPO.finditer(text)]
    sites = [re.sub(r'\s+', '', u).rstrip('.') for u in URL.findall(text) if not NOT_SITE.search(u) and not REPO.match(re.sub(r'\s+', '', u))]
    sites = [u if u.lower().startswith('http') else 'https://' + u for u in sites]
    return list(dict.fromkeys(r for r in repos if r)), list(dict.fromkeys(sites))


def terms(title):
    return '(' + ' AND '.join('ti:' + x for x in [w for w in A.norm(title).split() if len(w) > 2 and w not in A.STOP][:10]) + ')'


def lookup(rs, size=60):
    """The arXiv versions of up to 8 papers in one request (title at least 0.9 similar, a shared surname)."""
    for k in range(5):
        try:
            x = A.requests.get(A.API, params={'search_query': ' OR '.join(terms(r['Document Title']) for r in rs), 'max_results': size}, headers=A.HEAD, timeout=60)
            if x.status_code == 200: break
        except A.requests.RequestException: pass
        time.sleep(15 * (k + 1))
    else: return [dict(doi=r.DOI, status='error', arxiv_id='', links='', urls='') for r in rs]
    time.sleep(A.PAUSE)
    entries = ET.fromstring(x.text).findall('a:entry', A.NS)
    if len(entries) >= size and len(rs) > 1: return [y for r in rs for y in lookup([r])]       # cut short by a very common title
    out = []
    for r in rs:
        row = dict(doi=r.DOI, status='not_found', arxiv_id='', links='', urls=''); b = A.best_entry(x.text, r['Document Title'], r.Authors)
        for e in entries if b else []:
            if e.findtext('a:id', '', A.NS).endswith(b[0]):
                rp, st = abstract_links(e.findtext('a:summary', '', A.NS) + ' ' + e.findtext('x:comment', '', A.NS))
                row.update(status='found', arxiv_id=b[0], links=' '.join(rp), urls=' '.join(st))
        out.append(row)
    return out


def pdf_index():
    ax, ie = {}, {}
    for pat in ('arxiv_pdfs/*.pdf', 'ieee_pdfs/*.pdf', '../2.0/inbox/arxiv/*.pdf', '../inbox/arxiv*/**/*.pdf', '../2.0/*/*/pdfs/*.pdf', '../[IRT]*/*/pdfs/*.pdf'):
        for f in sorted(glob.glob(P(pat), recursive=True)):
            m = re.match(r'(\d{6,8})(_arXiv)?', os.path.basename(f))
            if m: (ax if m.group(2) or 'arxiv' in f.split('OSRR', 1)[1].lower() else ie).setdefault(m.group(1), f)
    return ax, ie


def scan(job):
    try: return L.find(*job)
    except Exception as e: return [], [], str(e)


def main():
    C = candidates(need_abstracts=True); out = []; need = []
    for _, r in C.iterrows():
        rp, st = abstract_links(r.Abstract)
        out += [(r.DOI, 'abstract', 'repo', u, '', '', '') for u in rp] + [(r.DOI, 'abstract', 'site', u, '', '', '') for u in st]
        if not rp: need.append(r)
    done = {}
    if os.path.isfile(ARX): done = {d['doi']: d for d in csv.DictReader(open(ARX))}
    todo = [r for r in need if done.get(r.DOI, {}).get('status', 'error') == 'error']
    if '--cached' in sys.argv:                                   # only what is on disk, no arXiv requests
        for r in todo: done[r.DOI] = dict(status='error', links='', urls='', arxiv_id='')
        todo = []
    print(f'{len(C)} candidates, {len(need)} without a repository in the abstract, {len(todo)} arXiv lookups to do', flush=True)
    for i in range(0, len(todo), 8):
        for x in lookup(todo[i:i + 8]): done[x['doi']] = x
        pd.DataFrame(done.values(), columns=FIELDS).to_csv(ARX, index=False); print('  arXiv', min(i + 8, len(todo)), len(todo), flush=True)
    ax, ie = pdf_index(); got = 0
    lack = [r for r in need if done[r.DOI]['status'] == 'found' and r.arnumber not in ax and not done[r.DOI]['links']] if '--cached' not in sys.argv else []
    from step4_projects import page, parse                                 # not downloaded if a project page in the abstracts gives a repository
    with ThreadPoolExecutor(16) as ex: list(ex.map(page, {u for r in lack for u in abstract_links(r.Abstract)[1] + done[r.DOI]['urls'].split()}))
    for r in lack:
        a = done[r.DOI]
        if not any(parse((u, r['Document Title']))[0] for u in abstract_links(r.Abstract)[1] + a['urls'].split()):
            try: p = A.requests.get('https://arxiv.org/pdf/' + a['arxiv_id'], headers=A.HEAD, timeout=120)
            except A.requests.RequestException: p = None
            time.sleep(A.PAUSE)
            if p is not None and p.content[:4] == b'%PDF':
                ax[r.arnumber] = P('arxiv_pdfs', f"{r.arnumber}_arXiv_{a['arxiv_id'].replace('/', '_')}.pdf"); open(ax[r.arnumber], 'wb').write(p.content); got += 1
    print(got, 'arXiv PDFs downloaded', flush=True)
    jobs, meta = [], []
    for r in need:
        a = done[r.DOI]
        out += [(r.DOI, 'arxiv_abstract', 'repo', u, '', '', '') for u in a['links'].split()] + [(r.DOI, 'arxiv_abstract', 'site', u, '', '', '') for u in a['urls'].split()]
        for src, d in (('arxiv_pdf', ax), ('ieee_pdf', ie)):
            if r.arnumber in d and (src == 'ieee_pdf' or a['status'] == 'found'):
                jobs.append((d[r.arnumber], f'{r.arnumber}_{src}', r['Document Title'], r.Authors)); meta.append((r.DOI, src))
    bad = []
    with ProcessPoolExecutor(6) as ex:
        for (doi, src), res in zip(meta, ex.map(scan, jobs, chunksize=20)):
            if len(res) == 3: bad.append((doi, res[2]))
            out.append((doi, src, 'read', '', '', '', ''))
            out += [(doi, src, 'repo', *c) for c in res[0]] + [(doi, src, 'site', u, '', '', '') for u in res[1]]
    pd.DataFrame(out, columns=['doi', 'source', 'kind', 'url', 'score', 'context', 'after']).to_csv(P('links.csv'), index=False)
    print(len(jobs), 'PDFs scanned;', len(bad), 'failed', bad[:5])


if __name__ == '__main__':
    main()
