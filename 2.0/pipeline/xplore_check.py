"""Papers whose arXiv full text links the code but that the Xplore full-text query missed (hit_by == 'fulltext'):
the list of their IEEE PDFs to download by hand, to compare with the arXiv versions (why does the query miss them?).
Usage, from 2.0/: python3 pipeline/xplore_check.py RAL 2025  ->  inbox/xplore_check_RAL_2025.html/.csv"""
import sys, glob, re, os, html, subprocess, pandas as pd
V, Y = sys.argv[1], sys.argv[2]
d = pd.read_csv(f'{V}/{Y}/{V}_{Y}_code_available.csv', dtype=str, keep_default_na=False)
ft = d[d.hit_by == 'fulltext'].copy()
ft['arn'] = ft['PDF Link'].str.extract(r'arnumber=(\d+)')[0]
rows = []
for _, r in ft.sort_values('arn').iterrows():
    fs = glob.glob(f'../inbox/arxiv_*/{r.arn}_arXiv_*.pdf') + glob.glob(f'../inbox/arxiv/{r.arn}_arXiv_*.pdf')
    ax, page = '', ''
    if fs:
        ax = re.search(r'arXiv_(.+)\.pdf', fs[0]).group(1)
        pages = subprocess.run(['pdftotext', fs[0], '-'], capture_output=True, text=True).stdout.split('\f')
        page = next((str(i + 1) for i, p in enumerate(pages) if re.search('github|gitlab', p, re.I)), '')
    rows.append(dict(arnumber=r.arn, doi=r.DOI, title=r['Document Title'], online_date=r['Online Date'], code_url=r.code_url,
                     arxiv=ax, arxiv_pdf=fs[0] if fs else '', arxiv_link_page=page))
o = pd.DataFrame(rows); out = f'inbox/xplore_check_{V}_{Y}'
o.to_csv(out + '.csv', index=False)
tr = ''.join(f'<tr><td>{i+1}</td><td>{html.escape(r.title)}<br><small>{r.online_date} · <a href="https://ieeexplore.ieee.org/document/{r.arnumber}" target="_blank">Xplore page</a>'
             f' · <a href="https://arxiv.org/abs/{re.sub(r"v\d+$", "", r.arxiv)}" target="_blank">arXiv {r.arxiv}</a> (link on p. {r.arxiv_link_page or "?"})</small></td>'
             f'<td><a href="https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&amp;arnumber={r.arnumber}" target="_blank">PDF</a></td>'
             f'<td><small>{html.escape(r.code_url)}</small></td></tr>' for i, r in o.iterrows())
open(out + '.html', 'w').write(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Xplore check {V} {Y}</title>
<style>body{{font-family:sans-serif;margin:2em}}td{{border-bottom:1px solid #ddd;padding:4px;vertical-align:top}}</style></head><body>
<h1>{V} {Y}: {len(o)} papers the Xplore full-text query missed</h1>
<p>Their arXiv version links the code, but the Xplore query (github, gitlab, ... in "Full Text &amp; Metadata") did not return them.
Download the IEEE PDFs (keep the file names, they start with the article number) to compare them with the arXiv versions.</p>
<table><tr><th>#</th><th>Paper</th><th>IEEE PDF</th><th>Code link in the arXiv version</th></tr>{tr}</table></body></html>''')
print(len(o), 'papers ->', out + '.html')
