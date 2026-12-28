#!/usr/bin/env python3
"""wanted.csv as a page with direct PDF links, without the PDFs already in ieee_pdfs/ -> wanted.html"""
import html, os
import pandas as pd
from common import P
w = pd.read_csv(P('wanted.csv'), dtype=str, keep_default_na=False).reindex(columns=['DOI', 'venue', 'year', 'xplore', 'Document Title', 'save_as'])
t = w.loc[[not os.path.isfile(P('ieee_pdfs', s)) for s in w.save_as]]
E = html.escape; body = ''; n = 0; nav = []
for (v, y), g in t.groupby(['venue', 'year']):
    nav.append(f'<a href="#{v}{y}">{v} {y}</a> ({len(g)})')
    body += f'<h2 id="{v}{y}">{v} {y}: {len(g)}</h2><table><tr><th>#</th><th>Paper</th><th>PDF</th><th>Save as</th><th>Done</th></tr>'
    for r in g.to_dict('records'):
        n += 1; a = r['save_as'][:-4]
        body += (f'<tr><td>{n}</td><td>{E(r["Document Title"])}<br><small><a href="{E(r["xplore"])}" target="_blank">Xplore page</a></small></td>'
                 f'<td><a href="https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&amp;arnumber={a}" target="_blank">PDF</a></td>'
                 f'<td><code>{a}.pdf</code></td><td><input type="checkbox" id="c{a}"></td></tr>')
    body += '</table>'
open(P('wanted.html'), 'w').write(
    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>IEEE PDFs wanted (workflow 3.0)</title><style>'
    'body{font-family:system-ui,sans-serif;max-width:1000px;margin:2em auto;padding:0 1em}table{border-collapse:collapse;width:100%}'
    'td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}td:nth-child(2){width:70%}small a{color:#666}'
    'tr:has(input:checked){opacity:.45}</style></head><body>'
    f'<h1>IEEE PDFs wanted (workflow 3.0)</h1><p>{n} papers. The PDF link opens the file directly (needs your institutional access). '
    'Save the files in <code>~/Desktop/OSRR/3.0/ieee_pdfs/</code>. Ticks are remembered in this browser.</p>'
    f'<p>{" · ".join(nav)}</p>{body}<script>document.querySelectorAll("input").forEach(c=>{{try{{c.checked=localStorage[c.id]==="1"}}catch(e){{}}'
    'c.onchange=()=>{try{localStorage[c.id]=c.checked?"1":"0"}catch(e){}}})</script></body></html>')
print(n, 'papers -> wanted.html;', t.groupby('venue').size().to_dict())
