#!/usr/bin/env python3
"""Write (or rewrite) the section "Links found in arXiv versions and PDFs" of each folder README,
from the folder CSV and pdf_links.csv. Run from the top level after the folders have been updated:

    python3 pipeline/readme_pdf_section.py [<CONF>/<YEAR> ...]      # default: every folder with pdf_links.csv

The section goes just before '## Files' (or at the end) and is replaced on a rerun; it lists every
paper whose repository link comes from a scanned PDF (code_url_source 'pdf'; an IEEE PDF, or the
arXiv version found by find_arxiv.py), with where the link was found and the repository's status,
and gives the folder's updated totals. Hand-written notes about individual papers stay elsewhere in
the README."""
import glob, os, re, sys, textwrap
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOP)
START = '## Repositories found in PDFs, by GitHub search and on project pages'
OLD = ['## Links found in arXiv versions and PDFs', '## Repositories found in PDFs and by GitHub search']            # earlier names of the section, replaced too
STATUS = {'cloned': 'cloned', 'not_cloned': 'not cloned', 'not_found': '**not found**', 'invalid_url': 'invalid URL'}


def short(t, n=60):
    t = re.sub(r'\s+', ' ', t).strip()
    return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0] + ' …'


def section(folder):
    conf, year = folder.split('/')
    k = pd.read_csv(f'{folder}/{conf}_{year}_code_available.csv', dtype=str, keep_default_na=False)
    links = (pd.read_csv(f'{folder}/pdf_links.csv', dtype=str, keep_default_na=False).set_index('doi')
             if os.path.isfile(f'{folder}/pdf_links.csv') else pd.DataFrame(columns=['matched_by', 'context']))
    p = k[k.code_url_source.isin(['pdf', 'github_search', 'project_page'])]
    if not len(p): return None
    av = k[k.code_status == 'available']
    lines = [START + ' (2026-12-01)', '',
             "IEEE Xplore abstracts often give no link, so the PDFs of the papers without one were scanned "
             "(`pipeline/scan_pdfs.py`): IEEE PDFs downloaded by hand and the arXiv versions downloaded by "
             "`pipeline/find_arxiv.py`. Every pick was checked by hand (the reason for each is in "
             "`pdf_links.csv`). These repositories were first only linked and forked (2026-12-01), then "
             "cloned and inspected on 2026-12-02, with every Docker and ROS match reviewed by hand (overrides "
             "in `curation.py`); the tables above were written before these links were added, and the totals "
             "below include them. Links from the GitHub "
             "search (`pipeline/find_github.py`, list in `search_links.csv`) are **not given by the paper**: "
             "the repository has the paper's title in its README or description and is tied to an author, "
             "and each was checked by hand; they are counted apart from the authors' own links. Papers with "
             "code status `page_code` (since 2026-12-02) say nothing about code in their abstract but link a "
             "project page that links the paper's own repository (`pipeline/find_page_code.py`, checked by hand, "
             "list in `page_code.csv`); they are counted apart from the papers whose abstract mentions code.", '']
    if conf == 'TRO':   # added 2026-12-06 in one pass: the tables above already include these links
        lines[0] = START + ' (2026-12-06)'
        lines[2] = ("T-RO abstracts almost never contain a link (21 of the 2,603 in 2015–2026 name a code host), "
                    "so for the papers without one the arXiv versions (downloaded by `pipeline/find_arxiv.py`) and "
                    "the IEEE PDFs (downloaded by hand) were scanned (`pipeline/scan_pdfs.py`), and GitHub was "
                    "searched by title (`pipeline/find_github.py`). This was done on 2026-12-06, when T-RO was "
                    "added, so the tables above include these links. Every pick was checked by hand (`pdf_links.csv`), "
                    "and every Docker and ROS match of the clones reviewed (overrides in `curation.py`). Links from the "
                    "GitHub search (`search_links.csv`) are **not given by the paper**: the repository gives the "
                    "paper's title and is tied to an author, or was found by hand (the note in `search_links.csv` "
                    "says how); they are counted apart from the authors' own links. Papers with code status "
                    "`page_code` say nothing about code in their abstract but link a project page that links the "
                    "paper's own repository (`page_code.csv`).")
    if conf == 'RAM':   # added 2026-12-06 in one pass, like T-RO
        lines[0] = START + ' (2026-12-06)'
        lines[2] = ("Only 2 of the 1,319 RAM abstracts of 2015–2026 link a code repository, so for the papers "
                    "without a link the arXiv versions (`pipeline/find_arxiv.py`) and the IEEE PDFs of the four "
                    "R-articles were scanned (`pipeline/scan_pdfs.py`), and GitHub was searched by title "
                    "(`pipeline/find_github.py`), then by hand. This was done on 2026-12-06, when RAM was added, so "
                    "the tables above include these links. "
                    "Links from the GitHub search (`search_links.csv`) are **not given by the paper**: the repository "
                    "gives the paper's title and is tied to an author, or was found by hand (the note in "
                    "`search_links.csv` says how); they are counted apart from the authors' own links.")
    lines[2] = textwrap.fill(lines[2], 100)
    gs = p.code_url_source.isin(['github_search', 'project_page'])
    src = pd.Series({i: ('GitHub search' if p.loc[i, 'code_url_source'] == 'github_search' else 'project page') if gs[i]
                     else 'arXiv' if 'arXiv' in links.loc[d, 'matched_by'] else 'IEEE PDF' for i, d in p.DOI.items()})
    how = pd.Series({i: 'checked by hand' if gs[i] else 'by hand' if links.loc[d, 'context'].startswith(('Set by hand', 'Corrected by hand')) else 'scan'
                     for i, d in p.DOI.items()})
    pa, pp = p[p.code_status == 'available'], p[p.code_status == 'promised']
    cs = av.clone_status.value_counts()
    lines += ['| | Papers |', '|---|---|',
              f"| `available` papers with a link from a PDF | {int(src[pa.index].isin(['arXiv', 'IEEE PDF']).sum())} (arXiv {int((src[pa.index] == 'arXiv').sum())}, IEEE PDF {int((src[pa.index] == 'IEEE PDF').sum())}) |",
              f"| `available` papers with a link from the GitHub search | {int((src[pa.index] == 'GitHub search').sum())} |",
              f"| `promised` papers with a link from a PDF / the GitHub search | {int(src[pp.index].isin(['arXiv', 'IEEE PDF']).sum())} / {int((src[pp.index] == 'GitHub search').sum())} |",
              f"| `page_code` papers (code only on the project page) | {int((k.code_status == 'page_code').sum())} ({int(((k.code_status == 'page_code') & (k.clone_status == 'cloned')).sum())} cloned) |",
              f"| `available` papers with a repository link now (all sources) | {int((av.code_url != '').sum())} of {len(av)} |",
              f"| … cloned and inspected | {int(cs.get('cloned', 0))} |",
              f"| … linked, not cloned | {int(cs.get('not_cloned', 0))} |",
              f"| … repository not found | {int(cs.get('not_found', 0))} |"]
    c = av[av.clone_status == 'cloned'].drop_duplicates('repo_folder')
    if len(c):
        lines += [f"| Cloned `available` repositories with Docker in the README | {int((c.readme_docker == 'yes').sum())} of {len(c)} |",
                  f"| … that need ROS (README) | {int((c.readme_ros == 'yes').sum())} of {len(c)} |"]
    lines += ['', '| Paper | Code | Repository | Found in | Status |', '|---|---|---|---|---|']
    for i, r in p.sort_values(['code_status', 'Document Title']).iterrows():
        repo = re.sub(r'^https://(www\.)?github\.com/', '', r.code_url)
        lines.append(f"| {short(r['Document Title'])} | {r.code_status} | `{repo}` | {src[i]} ({how[i]}) | "
                     f"{STATUS.get(r.clone_status, r.clone_status)} |")
    return '\n'.join(lines) + '\n'


def main():
    folders = sys.argv[1:] or sorted({os.path.dirname(f) for f in glob.glob('*/[12][0-9][0-9][0-9]/pdf_links.csv') + glob.glob('*/[12][0-9][0-9][0-9]/search_links.csv') + glob.glob('*/[12][0-9][0-9][0-9]/page_code.csv')})
    for folder in folders:
        sec = section(folder)
        path = f'{folder}/README.md'
        s = open(path).read()
        for head in [START] + OLD:                                                       # drop an older copy
            s = re.sub(r'\n' + re.escape(head) + r'.*?(?=\n## |\Z)', '\n', s, flags=re.S)
        if sec:
            i = s.find('\n## Files')
            s = (s[:i] + '\n' + sec + s[i:]) if i >= 0 else (s.rstrip('\n') + '\n\n' + sec)
            s = re.sub(r'\n{3,}', '\n\n', s)
        open(path, 'w').write(s)
        print(folder, 'section written' if sec else 'no PDF or search links')


if __name__ == '__main__':
    main()
