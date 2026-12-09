#!/usr/bin/env python3
"""Build the public GitHub Pages copy of the browser in ../pages/ from index.html and papers.json.

https://opensourceroboticsrepos.github.io/ (repository OpenSourceRoboticsRepos/OpenSourceRoboticsRepos.github.io,
of which ../pages/ is a git clone). Differences from web/ (first written for the claude.ai artifact, retired 2026-12-06):
  - index.html becomes a complete document (doctype, <html>, <head>, <body>); the artifact host adds
    those itself, so web/index.html has none.
  - a private visit counter: GoatCounter (https://osrr.goatcounter.com, dashboard visible only to its owner;
    no cookies, no IP addresses stored), counting page views and, as events, the filter values chosen.
  - papers.json leaves out the abstracts (IEEE's copyrighted text); the page then shows the evidence
    sentence and links to the DOI and IEEE Xplore instead.

Run from anywhere after build_data.py:  python3 web/build_pages.py
Then publish:  git -C pages add -A && git -C pages commit -m "Update data" && git -C pages push
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'pages'

html = (HERE / 'index.html').read_text(encoding='utf-8')
cut = html.index('<header class="top">')
head, body = html[:cut].strip(), html[cut:].strip()
for a, b in [
    ('placeholder="Title, author, abstract, repo…"', 'placeholder="Title, author, keyword, repo…"'),
    ('<meta name="claude:viewport-fit-sides" content="cover">\n', ''),
    ('<p>Forks are copies in',
     '<p>Abstracts are not included; follow each paper\'s DOI. Forks are copies in'),
    ('following instructions from Enric Cervera · November 2026.</p>',
     'following instructions from Enric Cervera · November 2026. Visits are counted with GoatCounter, without cookies or personal data.</p>'),
]:
    assert a in head + body, a
    head, body = head.replace(a, b), body.replace(a, b)
head += '\n<script data-goatcounter="https://osrr.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
page = f'<!doctype html>\n<html lang="en">\n<head>\n{head}\n</head>\n<body>\n{body}\n</body>\n</html>\n'

rows = json.loads((HERE / 'papers.json').read_text(encoding='utf-8'))
for r in rows:
    r.pop('ab', None)

OUT.mkdir(exist_ok=True)
(OUT / 'index.html').write_text(page, encoding='utf-8')
with open(OUT / 'papers.json', 'w', encoding='utf-8') as f:
    f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows) + '\n]\n')
(OUT / '.nojekyll').write_text('')
print(f"{len(rows)} papers -> {OUT} (papers.json {(OUT / 'papers.json').stat().st_size / 1e6:.1f} MB, no abstracts)")
