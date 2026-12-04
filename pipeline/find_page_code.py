"""Candidates for code_status 'page_code' (2026-12-02). Run from a conference folder, after step 1:

    python3 ../../pipeline/find_page_code.py      # -> page_code_candidates.csv (to be checked by hand)

Papers that step 1 did not select (the abstract says nothing about code) but whose abstract links a
web page, usually a project page: the page is fetched (and cached in websites/, like step 2) and the
paper's own repository picked with step 2's rules (find_repos_on_websites.best). The candidates are
checked by hand; the accepted ones go to page_code.csv, which step 1b (add_page_code.py) reads.
Videos, repository links themselves (those papers do not claim code either; they are rare) and
DOI or arXiv links are left out."""
import glob, re
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from common import CSV
import find_repos_on_websites as W

SKIP = re.compile(r'(youtu\.be|youtube\.com|vimeo\.com|bilibili\.com|doi\.org|arxiv\.org|ieee\.org|'
                  r'github\.com|gitlab\.com|bitbucket\.org|huggingface\.co/datasets)', re.I)


def main():
    files = sorted(glob.glob('export*.csv'))
    df = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False, encoding='utf-8-sig') for f in files]).drop_duplicates('DOI')
    sel = set(pd.read_csv(CSV, dtype=str, keep_default_na=False).DOI)
    unspace = lambda t: re.sub(r'(sites\.google\.com/)\s+', r'\1', t)
    jobs = []
    for _, r in df[~df.DOI.isin(sel)].iterrows():
        urls = [u for u in W.URL.findall(unspace(r.Abstract)) if not SKIP.search(u)]
        if urls:
            jobs.append((r.DOI, r['Document Title'], W.clean(urls[0]), r.Abstract))
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda j: W.find(j[2]), jobs))
    rows = []
    for (doi, t, u, ab), (_, final, status, cands) in zip(jobs, res):
        uniq = list(dict.fromkeys(c for c, _ in cands))
        sent = next((s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', ab) if u.split('//')[-1].split('/')[0] in s), '')
        rows.append(dict(doi=doi, title=t, website=u, final_url=final, status=status,
                         candidates=' '.join(uniq), best_repo=W.best(cands, u, t), evidence=sent.strip()))
    out = pd.DataFrame(rows, columns=['doi', 'title', 'website', 'final_url', 'status', 'candidates', 'best_repo', 'evidence'])
    out.to_csv('page_code_candidates.csv', index=False)
    print(f'{len(out)} unselected papers link a page; {out.status.isin(["ok", "redirect"]).sum()} fetched; '
          f'{(out.best_repo != "").sum()} with a repository link -> page_code_candidates.csv')


if __name__ == '__main__':
    main()
