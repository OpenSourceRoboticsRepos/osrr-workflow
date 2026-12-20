#!/usr/bin/env python3
"""Numbers for the report and the arXiv paper (workflow 2.0). Run from 2.0/: python3 pipeline/paper_stats.py
Prints the corpus, the searches, the sources of the links, the hand review, the repository contents and the
copies, per venue and in all."""
import glob, json, os, re, runpy
import pandas as pd

V = ['ICRA', 'IROS', 'RAL', 'TRO', 'RAM']
rows, cur = [], {}
for f in sorted(glob.glob('*/20*/*_code_available.csv')):
    v, y = f.split('/')[:2]
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    d['venue'], d['year'] = v, int(y)
    d['papers_folder'] = json.load(open(f'{v}/{y}/counts.json'))['papers']
    d['arxiv_pdf_on_disk'] = d.arxiv_id != ''
    d['ieee_pdf'] = d['PDF Link'].str.extract(r'arnumber=(\d+)')[0].map(lambda a: os.path.isfile(f'{v}/{y}/pdfs/{a}.pdf'))
    d['ieee_html'] = d['PDF Link'].str.extract(r'arnumber=(\d+)')[0].map(lambda a: os.path.isfile(f'{v}/{y}/pdfs/{a}.html'))
    rows.append(d)
    c = runpy.run_path(f'{v}/{y}/curation.py')
    cur[f'{v}/{y}'] = (c.get('URL_REVIEW', {}), c.get('PICK', {}))
a = pd.concat(rows, ignore_index=True)
papers = a.groupby(['venue', 'year']).papers_folder.first().groupby('venue').sum()


def src(s):
    s = s.replace('_reviewed', '')
    return ('' if not s else 'GitHub search' if s.startswith('github_search') else 'abstract' if s == 'abstract' else 'website' if s == 'website' or s.endswith('_website')
            else 'arxiv metadata' if s == 'arxiv_metadata' else 'arxiv text' if s.startswith('arxiv') else 'IEEE text')


a['src'] = a.code_url_source.map(src)
a['route'] = a.hit_by.map(lambda h: 'xplore' if re.search(r'q\d', h) else h.split('+')[0])
a['gh'] = a.src == 'GitHub search'      # step 10: found by searching GitHub, not named by the paper (counted apart)
L = a[a.code_url != '']
print('== corpus and hits (with link: given by the paper; + GitHub search: found by step 10, counted apart)')
for v in V + ['all']:
    s = a if v == 'all' else a[a.venue == v]
    p = papers.sum() if v == 'all' else papers[v]
    l = s[(s.code_url != '') & ~s.gh]
    g = s[(s.code_url != '') & s.gh]
    print(f'{v:5} papers {p:6,} hits {len(s):5,} ({100*len(s)/p:.1f}%) | routes {s.route.value_counts().to_dict()} | '
          f'with link {len(l):5,} ({100*len(l)/p:.1f}% of papers, {100*len(l)/len(s):.0f}% of hits) | '
          f'sources {l.src.value_counts().to_dict()} | + GitHub search {len(g):4,} (all links {len(l)+len(g):,}, '
          f'{100*(len(l)+len(g))/p:.1f}% of papers)')
print('\n== link given by the paper, by route that found the paper:', L[~L.gh].route.value_counts().to_dict())
print('GitHub search links by route:', L[L.gh].route.value_counts().to_dict())
print('GitHub search: papers searched (github_wanted.csv)', sum(len(pd.read_csv(w)) for w in glob.glob('*/20*/github_wanted.csv')))
print('hits without link by route:', a[a.code_url == ''].route.value_counts().to_dict())
print('\n== full texts read: arXiv versions found', (a.arxiv_id != '').sum(), '| IEEE PDFs on disk', a.ieee_pdf.sum(),
      '| IEEE HTML pages', a.ieee_html.sum())
print('links from the IEEE text by venue:', L[L.src == 'IEEE text'].venue.value_counts().to_dict())
print('\n== hand review: URL_REVIEW entries', sum(len(u) for u, p in cur.values()), '(rejections',
      sum(sum(1 for x in u.values() if not x) for u, p in cur.values()), ') PICK', sum(len(p) for u, p in cur.values()))
print('reviewed sources among links:', L.code_url_source.str.endswith('_reviewed').sum())
print('\n== per year share with link')
a['plink'] = (a.code_url != '') & ~a.gh
t = a.groupby(['venue', 'year']).agg(papers=('papers_folder', 'first'), hits=('DOI', 'size'), links=('plink', 'sum'),
                                     all_links=('code_url', lambda x: (x != '').sum()))
t['share'] = (100 * t.links / t.papers).round(1)
t['share_all'] = (100 * t.all_links / t.papers).round(1)
print('given by the paper:'); print(t.share.unstack(0).to_string())
print('with the GitHub search:'); print(t.share_all.unstack(0).to_string())
print('\n== repositories (cloned rows; distinct repo_folder)')
c = a[a.clone_status == 'cloned']
for v in V + ['all']:
    s = c if v == 'all' else c[c.venue == v]
    dd = s.drop_duplicates('repo_folder')
    dock = (dd.readme_docker == 'yes'); files = dock | (dd.own_docker == 'True')
    ros = dd.readme_ros == 'yes'
    print(f'{v:5} papers cloned {len(s):5,} distinct {len(dd):5,} | README Docker {dock.sum()} ({100*dock.mean():.0f}%) '
          f'Docker files {files.sum()} ({100*files.mean():.0f}%) own {(dd.own_docker == "True").sum()} ({100*(dd.own_docker == "True").mean():.0f}%) | README ROS {ros.sum()} ({100*ros.mean():.0f}%) '
          f'versions {dd[ros].ros_version.value_counts().to_dict()} | optional {(dd.readme_ros=="optional").sum()} '
          f'data {(dd.readme_ros=="data").sum()} | pixi {(dd.readme_pixi=="yes").sum()}')
print('not_found', (a.clone_status == 'not_found').sum(), 'invalid', (a.clone_status == 'invalid_url').sum())
dd = c.drop_duplicates('repo_folder')
ros = dd[dd.readme_ros == 'yes']
print('\n== ROS 2 share of README-ROS repos by year (all venues):')
print(ros.groupby('year').ros_version.apply(lambda x: f"{x.isin(['ROS2','ROS1+ROS2']).sum()}/{len(x)}").to_string())
print('\n== copies: papers with fork_url', (a.fork_url != '').sum() if 'fork_url' in a else 'n/a', 'of cloned', len(c))
f = pd.read_csv('../forks.tsv', sep='\t', dtype=str)
print('forks.tsv', len(f), f.kind.value_counts().to_dict())
