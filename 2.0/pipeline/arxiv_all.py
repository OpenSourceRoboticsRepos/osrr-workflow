#!/usr/bin/env python3
"""Workflow 2.0, step 9e: the arXiv version of every paper that is not a keyword hit (the old workflow's
full-text scan of RA-L 2023-2026 and ICRA/IROS 2026, extended to every venue and year): Xplore's full-text
search misses many papers whose arXiv version links the code. Run from a venue folder after run.sh.
Resumable: the arXiv lookups share the folder's arxiv_matches.csv cache (with find_code's 10-minute waits
when arXiv refuses requests) and the PDFs ../../inbox/arxiv/. Writes arxiv_all.csv (doi, title, arxiv_id,
code_url = the arXiv metadata link or the scan's pick, source, candidates, context); add_fulltext.py adds the
picks (code_url_source arxiv_fulltext_auto), reviewed like the others (curation.URL_REVIEW)."""
import csv, glob, os, re, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F

k = pd.read_csv(F.W.CSV, dtype=str, keep_default_na=False)
e = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob('export*.csv') + glob.glob('query*.csv'))])
e = e[(e.Authors.str.strip() != '') | (e.Abstract.str.strip() != '')].drop_duplicates('DOI')
todo = e[~e.DOI.isin(set(k.DOI))]
os.makedirs(F.ARXIV, exist_ok=True)
done = {d['doi']: d for d in csv.DictReader(open(F.MATCHES))} if os.path.isfile(F.MATCHES) else {}
prev = {d['doi']: d for d in csv.DictReader(open('arxiv_all.csv'))} if os.path.isfile('arxiv_all.csv') else {}
out = []
for i, (_, r) in enumerate(todo.iterrows(), 1):
    if r.DOI in prev and prev[r.DOI]['status'] != 'error':
        out.append(prev[r.DOI]); continue
    m = re.search(r'arnumber=(\d+)', r['PDF Link']) or re.search(r'(\d{7,8})', r['PDF Link'])
    arn = m.group(1) if m else r.DOI.split('.')[-1]
    a = F.arxiv(r, arn, done)
    rec = dict(doi=r.DOI, title=r['Document Title'], status=a['status'], arxiv_id=a.get('arxiv_id', ''),
               code_url='', source='', candidates='', context='')
    if a['status'] == 'found':
        if a['links']:
            rec.update(code_url=a['links'].split()[0], source='arxiv_metadata')
        else:
            pdf = F.arxiv_pdf(a['arxiv_id'], arn)
            if pdf:
                try:
                    pick, cands, sites, ctx = F.scan(pdf, r)
                except Exception as ex:                 # a PDF the parser cannot read
                    pick, cands, ctx = '', '', f'scan failed: {ex}'
                rec.update(code_url=pick, source='arxiv_pdf' if pick else '', candidates=cands, context=ctx)
            else:
                rec['status'] = 'found_no_pdf'
    out.append(rec)
    if i % 50 == 0 or rec['code_url']:
        print(f"{i}/{len(todo)} {rec['status']:12} {rec['code_url']}  | {r['Document Title'][:60]}", flush=True)
    if i % 200 == 0:
        pd.DataFrame(out).to_csv('arxiv_all.csv', index=False)
o = pd.DataFrame(out, columns=['doi', 'title', 'status', 'arxiv_id', 'code_url', 'source', 'candidates', 'context'])
o.to_csv('arxiv_all.csv', index=False)
print(f'{len(o)} papers not hit by the keyword search: {(o.status == "found").sum()} on arXiv, {(o.code_url != "").sum()} with a pick;',
      o.status.value_counts().to_dict())
