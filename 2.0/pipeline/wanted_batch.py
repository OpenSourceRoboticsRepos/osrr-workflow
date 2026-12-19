"""Combine the per-folder lists of wanted_html.py into one page. Run from 2.0/:
python3 pipeline/wanted_batch.py NAME VENUE...   -> inbox/wanted_missing_NAME.html/.csv"""
import sys, glob, html, pandas as pd
name, venues = sys.argv[1], sys.argv[2:]
fs = sorted(f for v in venues for f in glob.glob(f'inbox/wanted_missing_{v}_20??.csv'))
w = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True)
# most promising first: the share of earlier wanted PDFs (ICRA, T-RO, RAM, 694 papers, 2026-12-17) that gave a link, by year
# (2022-24 67%, 2025-26 57%, 2019-21 52%, 2015-18 40%); whether the abstract mentions code made no difference
YIELD = lambda y: 0.67 if 2022 <= y <= 2024 else 0.57 if y >= 2025 else 0.52 if y >= 2019 else 0.40
w['expected'] = w.year.astype(int).map(YIELD)
w = w.sort_values(['expected', 'year', 'venue'], ascending=[False, False, True], kind='stable').reset_index(drop=True)
w.to_csv(f'inbox/wanted_missing_{name}.csv', index=False)
rows = ''.join(f'<tr><td>{i+1}</td><td>{r.venue} {r.year}<br><small>{r.expected:.0%}</small></td><td>{html.escape(r.title)}<br><small><a href="{r.xplore}" target="_blank">Xplore page</a></small></td>'
               f'<td><a href="https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&amp;arnumber={r.save_as[:-4]}" target="_blank">PDF</a></td>'
               f'<td><code>{r.save_as}</code></td><td><input type="checkbox"></td></tr>' for i, r in w.iterrows())
counts = ', '.join(f'{v} {n}' for v, n in w.venue.value_counts().items())
open(f'inbox/wanted_missing_{name}.html', 'w').write(
    f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>IEEE PDFs wanted: {name}</title>'
    '<style>body{font-family:system-ui,sans-serif;max-width:1100px;margin:2em auto;padding:0 1em}table{border-collapse:collapse;width:100%}'
    'td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}small a{color:#666}tr:has(input:checked){opacity:.45}</style></head><body>'
    f'<h1>IEEE PDFs wanted ({len(w)}: {counts})</h1><p>Keyword hits with no code link found yet, no arXiv version and no IEEE PDF on disk. '
    'The PDF link opens the file directly (needs your institutional access); save it in <code>~/Desktop/OSRR/2.0/inbox/</code> '
    '(keep the name: it starts with the article number). Checkboxes are not saved. Sorted by the expected share of PDFs that give a link (under the venue, from the earlier batches: it depends on the year only), so the list can be stopped at any point.</p>'
    f'<table><tr><th>#</th><th>Venue</th><th>Paper</th><th>PDF</th><th>Save as</th><th>Done</th></tr>{rows}</table></body></html>')
print(len(w), counts, '->', f'inbox/wanted_missing_{name}.html')
