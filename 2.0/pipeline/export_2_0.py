#!/usr/bin/env python3
"""Workflow 2.0: one CSV of every paper the searches found (all venues and years), for the database and the
paper browser. Run from 2.0/:

    python3 pipeline/export_2_0.py ../database/code_available_2015_2026.csv

Rows: every Xplore hit of every 2.0 folder (the full-text search, the old abstract filter, the arXiv scan of
the journals' other papers, and the papers whose project page links code). Leading columns venue, year and
code_status (available: a repository link was found; no_link: none). Then the IEEE Xplore export fields and:
  hit_by           the searches that found the paper: q1/q2 (Xplore full-text searches), abstract (the
                   abstract filter), page (project page), fulltext (arXiv scan), joined by '+'
  code_url         the repository link
  code_url_source  where it was found: abstract, website (the project page, also when reached from the
                   paper), arxiv (the arXiv metadata), pdf (the paper's text: IEEE or arXiv PDF),
                   github_search (found by searching GitHub, not named by the paper; since 2026-12-20)
  code_url_detail  the pipeline's own source label (ieee_pdf, arxiv_pdf, arxiv_metadata_website, ...;
                   '_reviewed' when the hand review corrected or picked it)
  evidence         the text around the link or the code statement
  arxiv_id, website, repo_folder, clone_status, readme_docker ... pixi_text, fork_url as in the folders."""
import glob, os, sys
import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else 'code_available_2015_2026.csv'


def source(s):
    s = s.replace('_reviewed', '')
    if not s:
        return ''
    if s == 'abstract':
        return 'abstract'
    if s == 'website' or s.endswith('_website'):
        return 'website'
    if s == 'arxiv_metadata':
        return 'arxiv'
    if s.startswith('github_search'):
        return 'github_search'      # found by searching GitHub: the paper does not name it (step 10)
    return 'pdf'


IEEE = None
parts = []
for f in sorted(glob.glob('*/20*/*_code_available.csv')):
    v, y = f.split('/')[:2]
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    if 'clone_status' not in d:
        sys.exit(f'{f}: not finished')
    if IEEE is None:
        IEEE = list(d.columns[:d.columns.get_loc('Document Identifier') + 1])
    for c in ['fork_url']:
        if c not in d:
            d[c] = ''
    o = pd.DataFrame({'venue': v, 'year': y, 'code_status': d.code_status}, index=d.index)
    o = pd.concat([o, d[IEEE]], axis=1)
    o['hit_by'] = d.hit_by
    o['code_url'] = d.code_url
    o['code_url_source'] = d.code_url_source.map(source)
    o['code_url_detail'] = d.code_url_source
    o['evidence'] = d.context
    for c in ['arxiv_id', 'website', 'repo_folder', 'clone_status', 'readme_docker', 'docker_files', 'own_docker',
              'readme_ros', 'ros_version', 'ros_packages', 'readme_pixi', 'pixi_files', 'pixi_text', 'fork_url']:
        o[c] = d[c]
    parts.append(o)
out = pd.concat(parts, ignore_index=True)
dup = out.DOI[out.DOI != ''].duplicated().sum()
out.to_csv(OUT, index=False)
print(f'{len(out)} papers from {len(parts)} folders -> {OUT} {out.code_status.value_counts().to_dict()}'
      + (f' ({dup} duplicate DOIs)' if dup else ''))
print(out[out.code_url != ''].code_url_source.value_counts().to_dict())
