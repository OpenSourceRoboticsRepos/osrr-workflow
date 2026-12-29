#!/usr/bin/env python3
"""Workflow 3.0: the database and the numbers, from papers.csv.

    python3 pipeline/export.py        # -> ../database/code_available_2016_2026.csv and numbers.json

The CSV has one row per candidate paper: venue, year, code_status (available or no_link), the IEEE Xplore export
fields, then found_by (the searches that returned it), code_url, code_url_source (abstract, project_page,
arxiv_record, arxiv_pdf, ieee_pdf), evidence, arxiv_id, the repository's health (repo_*), what an inspection of its files found
(repo_folder ... pixi_text, from inspection.csv: clones made in December 2026; empty for repositories not cloned),
fork_url (its copy, ../forks.tsv) and replication (the result of its Docker replication, ../inbox/replications.csv).
numbers.json holds every number that the browser, the README files, the report and the paper quote."""
import json, sys
import pandas as pd
from common import *

R = lambda *a, **k: pd.read_csv(P(*a), dtype=str, keep_default_na=False, **k)
key = lambda u: re.sub(r'\.git$', '', re.sub(r'^https?://(www\.)?', '', u.lower()).rstrip('/'))
SRC = {'abstract': 'abstract', 'abstract_project': 'project_page', 'arxiv_project': 'project_page', 'pdf_project': 'project_page',
       'arxiv_abstract': 'arxiv_record', 'arxiv_pdf': 'arxiv_pdf', 'ieee_pdf': 'ieee_pdf'}
ORDER = ['abstract', 'project_page', 'arxiv_record', 'arxiv_pdf', 'ieee_pdf']
INSP = ['readme_docker', 'docker_files', 'own_docker', 'readme_ros', 'ros_version', 'ros_packages', 'readme_pixi', 'pixi_files', 'pixi_text']


def sources(p):
    """Where each link was found: the automatic source, or for a link set by hand the first place that names it (link_sources.csv for those the scripts did not read)."""
    k = R('links.csv'); j = R('projects.csv'); s = {}
    for x in k[k.kind == 'repo'].itertuples(): s.setdefault((x.doi, key(x.url)), []).append(SRC[x.source])
    for x in j.itertuples():
        for u in x.candidates.split(): s.setdefault((x.doi, key(u)), []).append('project_page')
    hand = R('link_sources.csv').set_index('doi').source.to_dict(); out = []
    for d, u, a, c in zip(p.DOI, p.code_url, p.code_url_auto, p.source):
        w = s.get((d, key(u)))
        out.append('' if not u else SRC[c] if u == a else min(w, key=ORDER.index) if w else hand.get(d, 'unknown'))   # unknown: a link of corrections.csv in a PDF that is not here
    return out


def replications(p):
    """DOI -> row of the replication of the paper's repository: same venue, year and repository, also if it was renamed."""
    x = R('..', 'inbox', 'replications.csv', encoding='utf-8-sig'); ren = R('replications_renamed.csv')
    new = {(a, b, c): d for a, b, c, d in ren.itertuples(index=False)}; at = {}
    for v, y, f, d in zip(p.venue, p.year, p.repo_folder, p.DOI):
        if f: at.setdefault((v, y, f.lower()), []).append(d)
    out = {}
    for i, r in x.iterrows():
        k = (r.venue, r.year, r.repo)
        for d in ([new[k]] if k in new else at.get((r.venue, r.year, r.repo.lower()), [])): out[d] = r
    return out, x


def main():
    C = candidates(); p = R('papers.csv').set_index('DOI').reindex(C.DOI).reset_index(); fields = list(C.columns[:C.columns.get_loc('Document Identifier') + 1])
    o = pd.concat([pd.DataFrame({'venue': C.venue, 'year': C.year, 'code_status': ['available' if u else 'no_link' for u in p.code_url]}), C[fields]], axis=1)
    o['found_by'] = p.found_by; o['code_url'] = p.code_url; o['code_url_source'] = sources(p); o['evidence'] = p.context; o['arxiv_id'] = p.arxiv_id
    for c in p.columns:
        if c.startswith('repo_'): o[c] = p[c]
    ins = R('inspection.csv'); ins.index = ins.code_url.map(key); has = o.code_url.map(key).where(o.code_url != '', '')
    o['repo_folder'] = [ins.repo_folder.get(k) or '__'.join(k.split('/')[1:]) if k else '' for k in has]
    for c in INSP: o[c] = has.map(ins[c]).fillna('')
    f = pd.read_csv(P('..', 'forks.tsv'), sep='\t', dtype=str, keep_default_na=False); fk = dict(zip(f.source.map(key), f.fork_url)); o['fork_url'] = has.map(fk).fillna('')
    rep, x = replications(o); o['replication'] = [rep[d].result if d in rep else '' for d in o.DOI]; o['replication_repo'] = [rep[d].repo if d in rep else '' for d in o.DOI]
    o.to_csv(P('..', 'database', 'code_available_2016_2026.csv'), index=False)

    L = o[o.code_url != '']; t = pd.read_csv(P('totals.csv'), dtype={'year': str}); T = t.set_index(['venue', 'year']).papers; V = ['ICRA', 'IROS', 'RAL', 'TRO', 'RAM']
    n = lambda s: int(len(s)); vc = lambda s: {k: int(v) for k, v in s.value_counts().items()}
    def table(col, vals, tot): return {v: dict(papers=int(tot[v]), candidates=n(o[o[col] == v]), linked=n(L[L[col] == v]), code=n(L[(L[col] == v) & (L.repo_state == 'code')]), gone=n(L[(L[col] == v) & (L.repo_state == 'gone')])) for v in vals}
    N = dict(papers=int(t.papers.sum()), candidates=n(o), linked=n(L), code=n(L[L.repo_state == 'code']))
    N['venue'] = table('venue', V, t.groupby('venue').papers.sum()); N['year'] = table('year', sorted(set(t.year)), t.groupby('year').papers.sum())
    N['cell'] = {f'{v} {y}': dict(papers=int(T[v, y]), linked=n(L[(L.venue == v) & (L.year == y)])) for v, y in T.index}
    N['found_by'] = {h: n(o[o.found_by.str.split('+').map(lambda s: h in s)]) for h in sorted({h for s in o.found_by for h in s.split('+')})}
    N['found_only_by'] = vc(o[~o.found_by.str.contains('+', regex=False)].found_by); N['linked_only_by'] = vc(L[~L.found_by.str.contains('+', regex=False)].found_by)
    N['source'] = {s: dict(total=n(L[L.code_url_source == s]), **{v: n(L[(L.code_url_source == s) & (L.venue == v)]) for v in V}) for s in ORDER}
    u = L.assign(k=L.code_url.map(key)).drop_duplicates('k'); N['repos'] = n(u); N['state'] = vc(u.repo_state); N['paper_state'] = vc(L.repo_state)
    N['host'] = vc(u.code_url.str.extract(r'//(?:www\.)?([^/]+)')[0].map(lambda h: h if h in ('github.com', 'bitbucket.org') else 'gitlab' if 'gitlab' in h else 'other'))
    g = u[(u.repo_state == 'code') & (u.repo_stars != '')]; pu = pd.to_datetime(g.repo_pushed, errors='coerce'); now = pd.Timestamp(u.repo_checked.max()); lic = g.repo_license.replace('NOASSERTION', '')
    N['github_code'] = dict(repos=n(g), no_licence=n(g[lic == '']), licences={a: int(b) for a, b in lic[lic != ''].value_counts().head(6).items()}, archived=n(g[g.repo_archived == 'True']), fork=n(g[g.repo_fork == 'True']),
        pushed_1y=int((pu > now - pd.DateOffset(years=1)).sum()), not_3y=int((pu < now - pd.DateOffset(years=3)).sum()), release=int((g.repo_releases.astype(float) > 0).sum()),
        stars_median=float(g.repo_stars.astype(float).median()), stars_100=int((g.repo_stars.astype(float) >= 100).sum()), languages={a: int(b) for a, b in g.repo_language.value_counts().head(6).items()})
    N['renamed'] = n(u[u.repo_moved == 'True']); N['soon'] = n(u[u.repo_soon == 'True'])
    a = p[p.code_url_auto != '']; same = (a.code_url_auto.map(key) == a.code_url.map(key)).sum()
    N['auto'] = dict(links=n(a), right=int(same), precision=round(same / len(a), 3), recall=round(same / len(L), 3), corrections=len(R('corrections.csv')), rejected=int((a.code_url == '').sum()), changed=int(((a.code_url != '') & (a.code_url_auto.map(key) != a.code_url.map(key))).sum()), added=int(((p.code_url_auto == '') & (p.code_url != '')).sum()))
    N['read'] = dict(arxiv_found=n(p[p.arxiv_id != '']), arxiv_pdf=n(p[p.pdf_read.str.contains('arxiv')]), ieee_pdf=n(p[p.pdf_read.str.contains('ieee')]), none=n(p[(p.code_url == '') & (p.pdf_read == '')]))
    ins_u = u[u.readme_docker != '']; N['inspected'] = dict(papers=n(L[L.readme_docker != '']), repos=n(ins_u), docker=n(ins_u[ins_u.readme_docker == 'yes']), own_docker=n(ins_u[ins_u.own_docker == 'True']), ros=n(ins_u[ins_u.readme_ros == 'yes']), ros_versions=vc(ins_u[ins_u.readme_ros == 'yes'].ros_version), pixi=n(ins_u[ins_u.readme_pixi == 'yes']))
    N['forked'] = dict(papers=n(L[L.fork_url != '']), repos=n(u[u.fork_url != '']), all=len(f))
    N['replication'] = dict(papers=len(rep), repos=len({r.repo for r in rep.values()}), all=len(x), result=vc(pd.Series([r.result for r in rep.values()])), venue=vc(pd.Series([r.venue for r in rep.values()])))
    json.dump(N, open(P('numbers.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps({k: v for k, v in N.items() if k != 'cell'}, ensure_ascii=False))


if __name__ == '__main__': main()
