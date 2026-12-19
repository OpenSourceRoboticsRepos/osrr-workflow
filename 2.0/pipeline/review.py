#!/usr/bin/env python3
"""Workflow 2.0, review step: list every repository the PDFs name for the papers still without one,
with the sentence around each link, so that they can be picked by hand. Run from a venue folder after
add_ieee_pdfs.py and add_github.py:

    python3 ../../pipeline/review.py

Writes review.csv and review.html (one block per paper: title, Xplore link, the IEEE and arXiv PDFs'
candidates with their score and context, and the GitHub search's best guess). A decision goes into
curation.py as PICK = {DOI: repository URL}; add_github.py applies it (code_url_source pdf_reviewed).
The automatic picks are listed too, for the check that ended in curation.URL_REVIEW."""
import glob, html, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_code as F
S = F.S

k = pd.read_csv(F.W.CSV, dtype=str, keep_default_na=False)
k['arn'] = k['PDF Link'].str.extract(r'arnumber=(\d+)')[0]
g = pd.read_csv('github_search.csv', dtype=str, keep_default_na=False).set_index('doi') if os.path.isfile('github_search.csv') else None
rows = []
for _, r in k.iterrows():
    pdfs = [('IEEE', f'pdfs/{r.arn}.pdf')] + [('arXiv', p) for p in glob.glob(os.path.join(F.ARXIV, f'{r.arn}_arXiv_*.pdf'))]
    for kind, p in pdfs:
        if not os.path.isfile(p): continue
        ranked, sites = S.find_links(S.pdf_text(p), r['Document Title'], r.Authors, S.pdf_hyperlinks(p))
        for u, score, ctx in ranked:
            rows.append(dict(doi=r.DOI, title=r['Document Title'], xplore=f'https://ieeexplore.ieee.org/document/{r.arn}',
                             current=r.code_url, current_source=r.code_url_source, pdf=kind, candidate=u, score=score, context=ctx))
        for s in sites:
            rows.append(dict(doi=r.DOI, title=r['Document Title'], xplore=f'https://ieeexplore.ieee.org/document/{r.arn}',
                             current=r.code_url, current_source=r.code_url_source, pdf=kind, candidate=s, score='', context='project page'))
v = pd.DataFrame(rows, columns=['doi', 'title', 'xplore', 'current', 'current_source', 'pdf', 'candidate', 'score', 'context'])
v.to_csv('review.csv', index=False)

def block(doi, d):
    h = f"<h3>{html.escape(d.title.iloc[0])}</h3><p><a href='{d.xplore.iloc[0]}'>{doi}</a> · current: " + \
        (f"<b>{d.current.iloc[0]}</b> ({d.current_source.iloc[0]})" if d.current.iloc[0] else '<i>none</i>')
    if g is not None and doi in g.index and g.loc[doi, 'repo']:
        h += f" · GitHub search: {g.loc[doi, 'repo']} ({g.loc[doi, 'result']})"
    h += '</p><ul>' + ''.join(f"<li>[{x.pdf}, {x.score}] <a href='{x.candidate}'>{x.candidate}</a><br><small>{html.escape(str(x.context))}</small></li>"
                             for x in d.itertuples()) + '</ul>'
    return h

todo = v[v.current == '']
done = v[v.current != '']
page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><title>Review of PDF candidates</title><style>body{font-family:system-ui;'
        'max-width:1000px;margin:2em auto}small{color:#555}h3{margin-bottom:.2em}</style></head><body>'
        f'<h1>{F.PREFIX}: PDF candidates to review</h1><h2>No repository yet ({todo.doi.nunique()} papers)</h2>'
        + ''.join(block(doi, d) for doi, d in todo.groupby('doi', sort=False))
        + f'<h2>Automatic picks, for checking ({done.doi.nunique()} papers)</h2>'
        + ''.join(block(doi, d) for doi, d in done.groupby('doi', sort=False)) + '</body></html>')
open('review.html', 'w').write(page)
print(f'{todo.doi.nunique()} papers without a repository have PDF candidates; {done.doi.nunique()} with one -> review.html')
