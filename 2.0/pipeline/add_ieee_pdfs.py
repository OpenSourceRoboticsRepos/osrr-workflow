#!/usr/bin/env python3
"""Workflow 2.0, step 9d after the download: scan the IEEE PDFs of the papers still without a
repository. Run from a venue folder (e.g. 2.0/ICRA/2017) after find_code.py:

    python3 ../../pipeline/add_ieee_pdfs.py [--inbox DIR] [--also DIR ...]

PDFs in ../../inbox/ (any name) are matched to the keyword hits by arnumber in the file name, else a
DOI in the text, else the title on the first page or in the file name (the old scan_pdfs.match), and
moved to pdfs/<arnumber>.pdf. --also DIR copies matching <arnumber>*.pdf files from DIR too (IEEE PDFs
downloaded for the old workflow). Each PDF is scanned with the old scan_pdfs rule (see find_code.py);
a github.io / Google Sites page it names goes through step 8. Picks go into the CSV with
code_url_source ieee_pdf (or ieee_pdf_website) and are checked with git ls-remote; every PDF's
candidates are kept in ieee_pdf_links.csv for the hand review."""
import glob, os, re, shutil, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F          # imports the old pipeline (and restores the cwd)
import ieee_html               # full-text pages saved from Xplore when the PDF is denied
S, W = F.S, F.W

k = pd.read_csv(W.CSV, dtype=str, keep_default_na=False)
k['arnumber'] = k['PDF Link'].str.extract(r'arnumber=(\d+)')[0]
T = pd.DataFrame(dict(arnumber=k.arnumber, doi=k.DOI, title=k['Document Title']))
os.makedirs('pdfs', exist_ok=True)

unmatched = []
INBOX = sys.argv[sys.argv.index('--inbox') + 1] if '--inbox' in sys.argv else F.INBOX   # e.g. a folder of PDFs held for one year
for path in sorted(glob.glob(os.path.join(INBOX, '*.pdf')) + glob.glob(os.path.join(INBOX, '*.PDF'))):
    text = S.pdf_text(path)
    r, how = S.match(path, text, T) if text.strip() else (None, '')
    if r is None:
        unmatched.append(os.path.basename(path)); continue
    shutil.move(path, f'pdfs/{r.arnumber}.pdf')
# Xplore pages saved as HTML (INBOX/html/*.html, 2026-12-19), matched by article number -> pdfs/<arnumber>.html
for path in sorted(glob.glob(os.path.join(INBOX, 'html', '*.htm*'))):
    arn = ieee_html.html_article(path)[0]
    if arn in set(k.arnumber):
        shutil.move(path, f'pdfs/{arn}.html')
    else:
        unmatched.append('html/' + os.path.basename(path))
for d in [a for a in sys.argv[sys.argv.index('--also') + 1:] if not a.startswith('--')] if '--also' in sys.argv else []:
    for a in k.arnumber:
        src = [p for p in glob.glob(os.path.join(d, '**', f'{a}*.pdf'), recursive=True) if '_arXiv' not in p]
        if src and not os.path.isfile(f'pdfs/{a}.pdf'):
            shutil.copy(src[0], f'pdfs/{a}.pdf')

rows = []
for i, r in k.iterrows():
    p = f'pdfs/{r.arnumber}.pdf'
    if not os.path.isfile(p) and os.path.isfile(f'pdfs/{r.arnumber}.html'):
        p = f'pdfs/{r.arnumber}.html'
    if r.code_url or not os.path.isfile(p):
        continue
    if p.endswith('.html'):
        _, _, text, links = ieee_html.html_article(p)
        ranked, sites = F.S.find_links(text, r['Document Title'], r.Authors, links)
        pk = ranked[0] if ranked and ranked[0][1] >= 3 and (len(ranked) == 1 or ranked[0][1] > ranked[1][1]) else None
        pick, cands, ctx = (pk[0] if pk else ''), ' '.join(c[0] for c in ranked), (pk or (ranked[0] if ranked else ('', 0, '')))[2]
    else:
        pick, cands, sites, ctx = F.scan(p, r)
    kind = 'ieee_html' if p.endswith('.html') else 'ieee_pdf'
    src = kind if pick else ''
    if not pick:
        for s in sites:
            pick = F.from_page(s, r['Document Title'])[0]
            if pick:
                src = kind + '_website'; break
    rows.append(dict(doi=r.DOI, code_url=pick, source=src, candidates=cands, websites=' '.join(sites), context=ctx, pdf=p))
    if pick:
        k.loc[i, ['code_url', 'code_url_source', 'url_check', 'code_status']] = [pick, src, F.exists(pick), 'available']
    k.loc[i, 'candidates'], k.loc[i, 'context'] = cands, ctx
pd.DataFrame(rows).to_csv('ieee_pdf_links.csv', index=False)
k.drop(columns='arnumber').to_csv(W.CSV, index=False)
print(f'{len(rows)} IEEE PDFs scanned, {sum(bool(r["code_url"]) for r in rows)} with a repository; '
      f'{len(unmatched)} PDFs not matched, left in the inbox: {unmatched}')
for r in rows:
    if r['code_url']: print(f"  {r['code_url']}  ({r['source']})  …{r['context'][:150]}…")
