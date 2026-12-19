"""Compare the IEEE and arXiv PDFs of the papers the Xplore query missed (see xplore_check.py).
Usage, from 2.0/: python3 pipeline/xplore_compare.py RAL 2025  ->  inbox/xplore_check_RAL_2025_compare.csv"""
import sys, re, subprocess, collections, pandas as pd
V, Y = sys.argv[1], sys.argv[2]
base = f'inbox/xplore_check_{V}_{Y}'
o = pd.read_csv(base + '.csv', dtype=str, keep_default_na=False)
TERMS = {'github': r'github', 'gitlab': r'gitlab', 'bitbucket': r'bitbucket', 'sourceforge': r'sourceforge',
         'code is available': r'code\s+is\s+available', 'code will be available': r'code\s+will\s+be\s+available',
         'code is publicly available': r'code\s+is\s+publicly\s+available'}
def text(p):
    return subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
def annots(p):
    x = subprocess.run(['pdftohtml', '-xml', '-i', '-q', '-stdout', p], capture_output=True, text=True).stdout
    return [(0, u) for u in re.findall(r'<a href="(http[^"]*)"', x)]
def key(u):   # owner/repo, or the host path, to look for in the text
    m = re.search(r'(?:github|gitlab)\.(?:com|io)/([^/\s]+)(?:/([^/\s#?]+))?', u, re.I)
    return (m.group(2) or m.group(1)) if m else u.split('/')[-1]
rows = []
for _, r in o.iterrows():
    ie = f'{base}/{r.arnumber}.pdf'; t = text(ie); pages = t.split('\f'); flat = re.sub(r'[\s\-]+', '', t).lower()
    ax = text(r.arxiv_pdf) if r.arxiv_pdf else ''
    k = key(r.code_url).lower(); kf = re.sub(r'[\s\-]+', '', k)
    an = annots(ie); anc = [u for p, u in an if k in u.lower()]
    ctx = ''
    m = re.search(r'.{0,80}(github|gitlab).{0,80}', t, re.I | re.S)
    if m: ctx = re.sub(r'\s+', ' ', m.group(0))
    rows.append(dict(arnumber=r.arnumber, title=r.title, arxiv=r.arxiv, code_url=r.code_url,
        ieee_pages=len(pages) - 1, ieee_chars=len(t),
        ieee_terms=';'.join(k2 for k2, p in TERMS.items() if re.search(p, t, re.I)),
        arxiv_terms=';'.join(k2 for k2, p in TERMS.items() if re.search(p, ax, re.I)),
        ieee_repo_in_text=k in t.lower(), ieee_repo_in_text_dehyphenated=kf in flat,
        ieee_link_pages=';'.join(str(i + 1) for i, p in enumerate(pages) if re.search('github|gitlab', p, re.I)),
        arxiv_link_page=r.arxiv_link_page, ieee_repo_in_link_annotation=bool(anc), ieee_annotations=len(an),
        ieee_context=ctx[:200]))
c = pd.DataFrame(rows); c.to_csv(base + '_compare.csv', index=False)
print(c.ieee_terms.replace('', '(none)').value_counts().to_string())
print('repo name in IEEE text', c.ieee_repo_in_text.sum(), '| dehyphenated', c.ieee_repo_in_text_dehyphenated.sum(),
      '| in a link annotation', c.ieee_repo_in_link_annotation.sum(), '| empty text', (c.ieee_chars < 1000).sum())
print('IEEE link pages', c.ieee_link_pages.replace('', '(none)').str.split(';').str[0].value_counts().to_dict())
