#!/usr/bin/env python3
"""Workflow 2.0, steps 3 and 6-9 (see ../workflow.md). Run from a venue folder, e.g. 2.0/ICRA/2017,
that holds the IEEE Xplore exports (steps 1-5, done by hand on the Xplore site; see query.md):
  - all papers of the venue and year, front matter left out (the larger export);
  - one or more exports of the papers whose full text or metadata matches the code keywords;
    the papers the old abstract filter keeps are added to them (step 4b), and those whose abstract links a
    project page that links a repository (step 4c); column hit_by.

    python3 ../../pipeline/find_code.py            # resumable: arXiv lookups and pages are cached

For each keyword hit:
  6. URLs in the abstract (videos left out).
  7. A repository URL is checked with `git ls-remote` (exists / not_found); cloning and the Docker,
     ROS and pixi checks are the old steps 3a-7, run afterwards on the same CSV.
  8. A project page (any other URL) is fetched (cached in websites/) and its repository links scored
     as in the old step 2; the pick goes through step 7.
  9. With no repository from 6-8: a. the arXiv version (title >= 0.9 similar, a shared surname);
     b. repository links or project pages in its abstract and comments; c. otherwise its PDF, scanned
     as in the old scan_pdfs.py (text before the references and hyperlinks, sentence scoring, a pick
     needs 3+ and a clear lead; github.io / Google Sites pages found go through step 8);
     d. no arXiv version -> ../../inbox/wanted.csv (Xplore page, save as <arnumber>.pdf).
 10. No GitHub search.
The old pipeline's functions are imported unchanged, so differences come from the workflow, not the rules.

Writes <CONF>_<YEAR>_code_available.csv (the hits plus code_url, code_url_source, url_check, website,
arxiv_id, candidates, context) and counts.json (papers, hits, with a repository)."""
import csv, glob, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd

HERE = os.getcwd()
OLD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'pipeline')
sys.path.insert(0, OLD)
import find_repos_on_websites as W           # needs the cwd (curation.py); the next two chdir to the top level
import filter_code_available as FA          # the old abstract filter (step 4b)
import find_arxiv as A
import scan_pdfs as S
os.chdir(HERE)

PREFIX = W.CSV.replace('_code_available.csv', '')
INBOX = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'inbox')
ARXIV = os.path.join(INBOX, 'arxiv')
MATCHES = 'arxiv_matches.csv'
VIDEO = re.compile(r'(youtu\.be|youtube\.com|vimeo\.com|bilibili\.com)\b', re.I)
PAGE_SKIP = re.compile(r'(huggingface\.co/datasets)', re.I)
NOT_PAGE = re.compile(r'(doi\.org|ieeexplore|arxiv\.org|creativecommons)', re.I)


def exports():
    """The largest export is all the papers; every other export is a keyword search (a subset of it), e.g.
    the reduced full-text query and a second one with more phrases. hit_by: the searches that found the
    paper (q1, q2, ... in file-name order) and 'abstract' for the old abstract filter."""
    e = [(f, pd.read_csv(f, dtype=str, keep_default_na=False)) for f in sorted(glob.glob('export*.csv'))]
    # Step 2: front matter (cover, welcome, committee, program, author index, table of contents) has neither
    # authors nor an abstract; it is dropped from every export, the keyword searches included.
    e = [(f, d[(d.Authors.str.strip() != '') | (d.Abstract.str.strip() != '')]) for f, d in e]
    # Xplore exports at most 1,000 rows, so all the papers may come in several files (disjoint parts); a
    # keyword search is an export whose papers are all in the other files.
    # Files named query*.csv are the keyword searches by name (IROS, RA-L, RAM, T-RO: the venue's search split by
    # year, the papers taken from the old workflow's exports, which may lack papers published since: those hits
    # are added to the papers).
    named = [(f, pd.read_csv(f, dtype=str, keep_default_na=False)) for f in sorted(glob.glob('query*.csv'))]
    named = [d[(d.Authors.str.strip() != '') | (d.Abstract.str.strip() != '')] for f, d in named]
    if named:
        qs, parts = named, [d for f, d in e]
    else:
        qs = [d for i, (f, d) in enumerate(e) if set(d.DOI) <= set().union(*(set(x.DOI) for j, (_, x) in enumerate(e) if j != i))]
        parts = [d for f, d in e if not any(d is q for q in qs)]
    if not qs or not parts:
        sys.exit('Expected the export(s) of all papers and at least one export of keyword hits')
    allp = pd.concat(parts + (qs if named else []), ignore_index=True).drop_duplicates('DOI')
    # 4b. Xplore's full-text search misses abstracts that say so in other words ('Videos and source code are
    # available at', 'an open source simulator'; 22 of the old workflow's 93 ICRA 2022 papers): add the papers
    # the old abstract filter keeps.
    ab = set(allp.DOI[allp.Abstract.map(lambda a: FA.classify(a) is not None)])
    # 4c. Abstracts that link only a project page, without a word about code (the old step 1b, page_code;
    # 6 of the old workflow's ICRA 2022 links): the page is fetched (cached in websites/) and the paper is a
    # hit if a repository is picked there. These picks are reviewed like the others (review.html).
    found = set().union(*(set(q.DOI) for q in qs)) | ab
    jobs = []
    for _, r in allp[~allp.DOI.isin(found)].iterrows():
        u = [x for x in urls(r.Abstract) if not NOT_PAGE.search(x) and not repo_of(x) and not PAGE_SKIP.search(x)]
        if u: jobs.append((r.DOI, r['Document Title'], u[0]))
    with ThreadPoolExecutor(8) as ex:
        picks = list(ex.map(lambda j: from_page(j[2], j[1])[0], jobs))
    page = {d for (d, _, _), p in zip(jobs, picks) if p}
    src = {d: [f'q{i}' for i, q in enumerate(qs, 1) if d in set(q.DOI)] + (['abstract'] if d in ab else []) +
              (['page'] if d in page else []) for d in allp.DOI}
    hits = allp[allp.DOI.map(lambda d: bool(src[d]))].copy()
    hits['hit_by'] = hits.DOI.map(lambda d: '+'.join(src[d]))
    return allp, hits


def urls(text):
    text = re.sub(r'(sites\.google\.com/)\s+', r'\1', text)
    return [W.clean(u) for u in W.URL.findall(text) if not VIDEO.search(u)]


def repo_of(u):
    m = W.REPO.match(u)
    return W.repo(m) if m and not W.IGNORE.search(W.repo(m)) else ''


def exists(u):
    try:
        p = subprocess.run(['git', 'ls-remote', '-h', u], capture_output=True, text=True, timeout=60,
                           env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
        return 'exists' if p.returncode == 0 else 'not_found'
    except subprocess.TimeoutExpired:
        return 'timeout'


def from_page(page, title):
    """Step 8: the best repository link on a project page, or ''."""
    _, final, status, cands = W.find(page)
    return (W.best(cands, page, title) if cands else ''), status


def arxiv(r, arn, done):
    """Step 9a: the cached or new arXiv match of one paper."""
    if r.DOI in done and done[r.DOI]['status'] != 'error':     # a lookup that failed is tried again
        return done[r.DOI]
    row = dict(doi=r.DOI, arnumber=arn, title=r['Document Title'], status='not_found', arxiv_id='', links='', urls='', pdf='')
    xml = A.query(r['Document Title']); time.sleep(A.PAUSE)
    for _ in range(3):                  # throttled (HTTP 429 after the 4 quick retries): wait 10 minutes
        if xml is not None: break
        print('arXiv refuses requests; waiting 10 minutes', flush=True); time.sleep(600)
        xml = A.query(r['Document Title']); time.sleep(A.PAUSE)
    if xml is None:
        row['status'] = 'error'
    else:
        b = A.best_entry(xml, r['Document Title'], r.Authors)
        if b:
            aid, sim, t, links = b
            row.update(status='found', arxiv_id=aid, links=links)
            # 9b also needs the project pages in the arXiv metadata, which best_entry does not keep
            import xml.etree.ElementTree as ET
            for e in ET.fromstring(xml).findall('a:entry', A.NS):
                if e.findtext('a:id', '', A.NS).endswith(aid):
                    meta = e.findtext('a:summary', '', A.NS) + ' ' + e.findtext('x:comment', '', A.NS)
                    row['urls'] = ' '.join(dict.fromkeys(u for u in urls(meta) if not NOT_PAGE.search(u)))
    new = not os.path.isfile(MATCHES)
    with open(MATCHES, 'a', newline='') as f:
        w = csv.DictWriter(f, list(row))
        if new: w.writeheader()
        w.writerow(row)
    done[r.DOI] = row
    return row


def arxiv_pdf(aid, arn):
    path = os.path.join(ARXIV, f"{arn}_arXiv_{aid.replace('/', '_')}.pdf")
    if not os.path.isfile(path):
        for k in range(3):                     # network hiccups (DNS, resets): retry, then give up on this PDF
            try:
                p = A.requests.get(f'https://arxiv.org/pdf/{aid}', headers=A.HEAD, timeout=120); break
            except A.requests.exceptions.RequestException:
                p = None; time.sleep(60)
        time.sleep(A.PAUSE)
        if p is None or p.status_code != 200 or p.content[:4] != b'%PDF':
            return None
        open(path, 'wb').write(p.content)
    return path


def scan(path, r):
    """Step 9c: (pick, candidates, websites, context) from a PDF, with the old scan_pdfs rule."""
    ranked, sites = S.find_links(S.pdf_text(path), r['Document Title'], r.Authors, S.pdf_hyperlinks(path))
    pick = ranked[0] if ranked and ranked[0][1] >= 3 and (len(ranked) == 1 or ranked[0][1] > ranked[1][1]) else None
    return (pick[0] if pick else ''), ' '.join(c[0] for c in ranked), sites, (pick or (ranked[0] if ranked else ('', 0, '')))[2]


def main():
    allp, hits = exports()
    os.makedirs(ARXIV, exist_ok=True)
    done = {d['doi']: d for d in csv.DictReader(open(MATCHES))} if os.path.isfile(MATCHES) else {}
    out, wanted = [], []
    for i, (_, r) in enumerate(hits.iterrows(), 1):
        arn = (re.search(r'arnumber=(\d+)', r['PDF Link']) or re.search(r'(\d{7,8})', r['PDF Link'])).group(1)
        rec = dict(code_url='', code_url_source='', url_check='', website='', arxiv_id='', candidates='', context='')
        # 6-8: the abstract
        for u in urls(r.Abstract):
            rp = repo_of(u)
            if rp:
                rec.update(code_url=rp, code_url_source='abstract'); break
            if not NOT_PAGE.search(u) and not rec['website']:
                rec['website'] = u
        if not rec['code_url'] and rec['website']:
            rp, st = from_page(rec['website'], r['Document Title'])
            if rp: rec.update(code_url=rp, code_url_source='website')
        # 9: arXiv
        if not rec['code_url']:
            m = arxiv(r, arn, done)
            if m['status'] == 'found':
                rec['arxiv_id'] = m['arxiv_id']
                if m['links']:
                    rec.update(code_url=m['links'].split()[0], code_url_source='arxiv_metadata')
                for u in ([] if rec['code_url'] else m['urls'].split()):
                    rp = repo_of(u) or from_page(u, r['Document Title'])[0]
                    if rp:
                        rec.update(code_url=rp, code_url_source='arxiv_metadata_website', website=u); break
                if not rec['code_url']:
                    pdf = arxiv_pdf(m['arxiv_id'], arn)
                    if pdf:
                        pick, cands, sites, ctx = scan(pdf, r)
                        rec.update(candidates=cands, context=ctx)
                        if pick:
                            rec.update(code_url=pick, code_url_source='arxiv_pdf')
                        else:
                            for s in sites:
                                rp = from_page(s, r['Document Title'])[0]
                                if rp:
                                    rec.update(code_url=rp, code_url_source='arxiv_pdf_website', website=s); break
            elif m['status'] == 'not_found':
                wanted.append(dict(venue=PREFIX.split('_')[0], year=PREFIX.split('_')[1],
                                   xplore=f'https://ieeexplore.ieee.org/document/{arn}', doi=r.DOI,
                                   title=r['Document Title'], save_as=f'{arn}.pdf'))
        if rec['code_url']:
            rec['url_check'] = exists(rec['code_url'])
        out.append({**r.to_dict(), **rec})
        print(f"{i}/{len(hits)} {rec['code_url_source'] or '-':22} {rec['code_url'] or ''}  | {r['Document Title'][:60]}", flush=True)
    k = pd.DataFrame(out)
    k['code_status'] = k.code_url.map(lambda u: 'available' if u else 'no_link')   # for the old steps 3a-7
    k.to_csv(W.CSV, index=False)
    wf = os.path.join(INBOX, 'wanted.csv')
    old = pd.read_csv(wf, dtype=str) if os.path.isfile(wf) else pd.DataFrame()
    w = pd.concat([old, pd.DataFrame(wanted)]).drop_duplicates('doi', keep='last') if wanted or len(old) else old
    w.to_csv(wf, index=False)
    counts = dict(papers=len(allp), hits=len(hits), hit_by=k.hit_by.value_counts().to_dict(), with_repository=int((k.code_url != '').sum()),
                  by_source=k.code_url_source.replace('', 'none').value_counts().to_dict(),
                  repository_exists=int((k.url_check == 'exists').sum()), wanted_pdfs=len(wanted))
    json.dump(counts, open('counts.json', 'w'), indent=1)
    print(json.dumps(counts, indent=1))


if __name__ == '__main__':
    main()
