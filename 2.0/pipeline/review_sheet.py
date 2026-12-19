"""Hand-review sheet of one venue folder (2026-12-18): every automatic pick (all sources but the abstract and the
already reviewed or old checked ones) and every paper without a link whose PDFs name candidates.
Picks whose cloned README shares most of the paper's title words, or whose repository name is the title's acronym,
are listed briefly (A1, a skim); the others in full with their context and README start (A2).
Run from a venue folder: python3 ../../pipeline/review_sheet.py > review_sheet.md"""
import glob, os, re, pandas as pd
k = pd.read_csv(glob.glob('*_code_available.csv')[0], dtype=str, keep_default_na=False)
SKIP = re.compile(r'^(abstract|arxiv_fulltext|ieee_fulltext|.*_reviewed)$')
STOP = set('a an the of for and with in on to via using from by based toward towards under its at as is are into'.split())
words = lambda s: {w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w) > 2}
short = lambda s, n: re.sub(r'\s+', ' ', s)[:n]


def readme(folder):
    fs = [f for f in sorted(glob.glob(f'repos/{folder}/README*') + glob.glob(f'repos/{folder}/readme*')) if os.path.isfile(f)] if folder else []
    if not fs: return '(no README)' if folder else ''
    t = open(fs[0], errors='replace').read(4000)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|!\[[^\]]*\]\([^)]*\)', ' ', t))


def clear(r, rd):
    if r.url_check != 'exists': return False
    tw = words(r['Document Title'])
    if tw and len(tw & words(rd[:3000])) >= 0.7 * len(tw): return True
    name = re.sub(r'[^a-z0-9]', '', r.code_url.rstrip('/').split('/')[-1].lower())
    acr = [re.sub(r'[^a-z0-9]', '', w.lower()) for w in re.findall(r'[A-Za-z0-9\-]+', r['Document Title'].split(':')[0])]
    return len(name) >= 4 and any(len(x) >= 4 and (x == name or x in name) for x in acr)


a = k[(k.code_url != '') & ~k.code_url_source.str.match(SKIP)].copy()
a['rd'] = a.repo_folder.map(readme)
a['clear'] = [clear(r, r.rd) for _, r in a.iterrows()]
print(f'# Review sheet: {os.getcwd().split("2.0/")[-1]}\n')
print(f'## A1. Automatic picks that clearly match the paper ({a.clear.sum()}): skim\n')
for _, r in a[a.clear].iterrows():
    print(f'- DOI {r.DOI} | {short(r["Document Title"], 90)} | {r.code_url} [{r.code_url_source}] | README: {short(r.rd, 110)}')
print(f'\n## A2. Automatic picks to check ({(~a.clear).sum()})\n')
for _, r in a[~a.clear].iterrows():
    print(f'- DOI {r.DOI} | {short(r["Document Title"], 110)}\n  authors: {short(r.Authors, 90)}\n'
          f'  pick: {r.code_url} [{r.code_url_source}; {r.url_check}; {r.clone_status}]\n'
          f'  context: {short(r.context, 260)}\n  other candidates: {short(r.candidates, 200)}\n  README: {short(r.rd, 300)}\n')
print('## B. Papers without a link whose PDFs name candidates\n')
if os.path.isfile('review.csv'):
    v = pd.read_csv('review.csv', dtype=str, keep_default_na=False)
    v = v[v.doi.isin(set(k.DOI[k.code_url == '']))]
    for doi, g in v.groupby('doi', sort=False):
        au = k.Authors[k.DOI == doi].iloc[0] if (k.DOI == doi).any() else ''
        print(f'- DOI {doi} | {short(g.title.iloc[0], 110)}\n  authors: {short(au, 90)}')
        for _, c in g.iterrows():
            print(f'  * {c.candidate} [{c.pdf}, score {c.score}]: {short(c.context, 220)}')
        print()
