"""For the picks of arxiv_all.py: on which page of the arXiv PDF the picked link is (1 = would be found by a
page-1-only scan). Run from a venue folder; writes arxiv_all_pages.csv and prints the counts."""
import glob, re, subprocess, pandas as pd
o = pd.read_csv('arxiv_all.csv', dtype=str, keep_default_na=False)
p = o[o.code_url != ''].copy(); pages = []
for _, r in p.iterrows():
    if r.source == 'arxiv_metadata': pages.append('metadata'); continue
    f = glob.glob(f'../../inbox/arxiv/*_arXiv_{r.arxiv_id.replace("/", "_")}.pdf')
    t = subprocess.run(['pdftotext', f[0], '-'], capture_output=True, text=True).stdout.split('\f') if f else []
    k = re.sub(r'\.git$', '', r.code_url.rstrip('/')).split('/')[-1].lower()
    flat = [re.sub(r'[\s\-]+', '', x).lower() for x in t]
    kk = re.sub(r'[\s\-]+', '', k)
    pages.append(next((str(i + 1) for i, x in enumerate(flat) if kk in x), '?'))
p['page'] = pages; p.to_csv('arxiv_all_pages.csv', index=False)
print(len(o), 'papers;', len(p), 'picks; page:', p.page.map(lambda x: x if x in ('1', 'metadata', '?') else 'later').value_counts().to_dict())
