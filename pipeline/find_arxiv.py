#!/usr/bin/env python3
"""Look up the papers of inbox/wanted.csv on arXiv and download their PDFs. Run from the top level:

    python3 pipeline/find_arxiv.py [--limit N]      # resumable; ~6 s per paper (arXiv asks for 3 s between requests)
    python3 pipeline/scan_pdfs.py --inbox inbox/arxiv   # then scan the downloaded PDFs as usual
    python3 pipeline/find_arxiv.py --input LIST.csv --out DIR   # another list of papers (columns doi, venue, year,
                                                                # title, save_as, and optionally authors) into DIR

For each paper (title and authors from the database CSV) it queries the arXiv API by title and
accepts an entry only if its title matches (similarity >= 0.9 after normalizing) and one of the
IEEE authors' surnames is among the arXiv authors. It records the arXiv id and any repository
link in the arXiv abstract or comments in inbox/arxiv/arxiv_matches.csv, and saves the latest
arXiv version of the PDF as inbox/arxiv/<arnumber>_arXiv_<id>.pdf, which scan_pdfs.py matches by
the arnumber and files as pdfs/<arnumber>_arXiv.pdf. The arXiv version can differ from the
published one (links are often added after acceptance), so a link found there is the authors'
own statement, not the IEEE text. Papers already checked are skipped on a rerun."""
import csv, os, re, sys, time, unicodedata
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
import pandas as pd
import requests

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOP)
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'inbox/arxiv'
MATCHES = f'{OUT}/arxiv_matches.csv'
WANTED = sys.argv[sys.argv.index('--input') + 1] if '--input' in sys.argv else 'inbox/wanted.csv'
API = 'https://export.arxiv.org/api/query'
NS = {'a': 'http://www.w3.org/2005/Atom', 'x': 'http://arxiv.org/schemas/atom'}
HEAD = {'User-Agent': 'osrr-paper-code-survey/1.0 (arXiv API client)'}
REPO = re.compile(r'https?://(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org|huggingface\.co)/[\w.\-]+/[\w.\-]+', re.I)
FIELDS = ['doi', 'arnumber', 'venue', 'year', 'title', 'status', 'arxiv_id', 'arxiv_title', 'similarity', 'links', 'pdf']
PAUSE = 3.1
# 'and', 'or', 'not' are query operators; the others are stopwords arXiv's title search drops.
STOP = {'and', 'or', 'not', 'the', 'for', 'with', 'from', 'via', 'into', 'its', 'are', 'how', 'can', 'using', 'based', 'towards', 'toward', 'through'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'\$[^$]*\$', ' ', s)                      # LaTeX in IEEE titles ($\mathcal{S}^{2}$Net)
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s.lower()).split())


def surnames(authors):
    out = set()
    for a in authors.split(';'):
        p = norm(a).split()
        if p: out.add(p[-1])
    return out


def query(title):
    w = [x for x in norm(title).split() if len(x) > 2 and x not in STOP][:10]
    q = ' AND '.join(f'ti:{x}' for x in w)
    for attempt in range(4):
        try:
            r = requests.get(API, params={'search_query': q, 'max_results': 5}, headers=HEAD, timeout=60)
            if r.status_code == 200: return r.text
        except requests.RequestException:
            pass
        time.sleep(15 * (attempt + 1))
    return None


def best_entry(xml, title, authors):
    root = ET.fromstring(xml)
    best = None
    sn = surnames(authors)
    for e in root.findall('a:entry', NS):
        t = ' '.join(e.findtext('a:title', '', NS).split())
        sim = SequenceMatcher(None, norm(t), norm(title)).ratio()
        names = {norm(a.findtext('a:name', '', NS)).split()[-1] for a in e.findall('a:author', NS) if norm(a.findtext('a:name', '', NS))}
        if sim >= 0.9 and sn & names and (best is None or sim > best[1]):
            aid = e.findtext('a:id', '', NS).rsplit('/abs/', 1)[-1]
            text = e.findtext('a:summary', '', NS) + ' ' + e.findtext('x:comment', '', NS)
            links = ' '.join(dict.fromkeys(u.rstrip('.,;)') for u in REPO.findall(text)))
            best = (aid, sim, t, links)
    return best


def main():
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    os.makedirs(OUT, exist_ok=True)
    w = pd.read_csv(WANTED, dtype=str, keep_default_na=False)
    db = pd.read_csv('database/code_available_2015_2026.csv', dtype=str, keep_default_na=False).set_index('DOI')
    done = set(pd.read_csv(MATCHES, dtype=str).doi) if os.path.isfile(MATCHES) else set()
    new = not os.path.isfile(MATCHES)
    f = open(MATCHES, 'a', newline='')
    out = csv.DictWriter(f, FIELDS)
    if new: out.writeheader()
    todo = [r for r in w.itertuples() if r.doi not in done][:limit]
    print(f'{len(todo)} papers to look up ({len(done)} done before)', flush=True)
    for i, r in enumerate(todo, 1):
        authors = getattr(r, 'authors', '') or (db.loc[r.doi, 'Authors'] if r.doi in db.index else '')
        arn = r.save_as.replace('.pdf', '')
        row = dict(doi=r.doi, arnumber=arn, venue=r.venue, year=r.year, title=r.title, status='not_found')
        xml = query(r.title); time.sleep(PAUSE)
        if xml is None:
            row['status'] = 'error'
        else:
            b = best_entry(xml, r.title, authors)
            if b:
                aid, sim, t, links = b
                row.update(status='found', arxiv_id=aid, arxiv_title=t, similarity=f'{sim:.3f}', links=links)
                pdf = f"{OUT}/{arn}_arXiv_{aid.replace('/', '_')}.pdf"
                try:
                    p = requests.get(f'https://arxiv.org/pdf/{aid}', headers=HEAD, timeout=120)
                    if p.status_code == 200 and p.content[:4] == b'%PDF':
                        open(pdf, 'wb').write(p.content); row['pdf'] = os.path.basename(pdf)
                    else:
                        row['status'] = 'found_no_pdf'
                except requests.RequestException:
                    row['status'] = 'found_no_pdf'
                time.sleep(PAUSE)
        out.writerow(row); f.flush()
        print(f"{i}/{len(todo)} {row['status']:9} {r.venue} {r.year} {r.title[:60]}" +
              (f"  -> {row['arxiv_id']}" if row.get('arxiv_id') else '') + (f"  [{row['links']}]" if row.get('links') else ''), flush=True)
    f.close()
    m = pd.read_csv(MATCHES, dtype=str)
    print(m.status.value_counts().to_string())


if __name__ == '__main__':
    main()
