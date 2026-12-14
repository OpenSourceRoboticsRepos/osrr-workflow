#!/usr/bin/env python3
"""Chart for summary_2015_2026.md, the README of osrr-workflow and the organization profile: the share of
each year's papers whose code repository was found by any route (abstract, project website or page, the
paper's PDF or arXiv full text, the earlier study, the GitHub search; every code status), counting a paper
when it has a repository link that was not found to be missing (clone_status not_found or invalid_url), one
line per venue. Run from the top-level folder:
    python3 pipeline/plot_summary.py
Writes summary_2015_2026_chart_found.svg (embedded in the .odt copy of the summary by pandoc). Papers =
entries in each folder's IEEE Xplore exports, as in summarize.py. (--found is accepted and does the same.)

    python3 pipeline/plot_summary.py --abstract
DEPRECATED since 2026-12-14: writes summary_2015_2026_chart.svg, the share of each year's papers whose
abstract mentions code (code_status available, promised or data_only, as in summarize.py's "Code mentioned"
column). It leaves out the papers whose code is linked only in the full text, so RA-L looks as if it fell
from 2023; kept only to redraw the figure of arXiv v1.
"""
import glob, os, re, sys
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

FOUND = '--abstract' not in sys.argv
OUT = 'summary_2015_2026_chart_found.svg' if FOUND else 'summary_2015_2026_chart.svg'
# venue folder, label, colour, line style, width, marker; colours are the paper browser's venue
# colours (--icra, --iros, --ral, --tro, --ram in database/web/index.html, light theme)
STYLE = [('ICRA', 'ICRA', '#257de0', '-', 2.4, 'o'),
         ('IROS', 'IROS', '#f47230', '-', 2.4, 'o'),
         ('RAL', 'RA-L', '#00b894', (0, (8, 3, 2, 3)), 1.8, 'o'),
         ('TRO', 'T-RO', '#8e5fd6', (0, (5, 4)), 1.8, 'o'),
         ('RAM', 'RAM', '#c8457f', (0, (1.5, 3)), 1.8, 'o')]
# dark-mode colours: each light colour used in the chart -> the browser's dark-theme value
# (venue colours, --surface, --ink, --ink-2, --ink-3, --grid, --axis in database/web/index.html)
DARK = {'#257de0': '#338ced', '#f47230': '#e76624', '#00b894': '#00a888', '#8e5fd6': '#a57ce8',
        '#c8457f': '#e0679c', '#ffffff': '#1c1f23', '#222222': '#ececea', '#555555': '#a8abb2',
        '#666666': '#a8abb2', '#888888': '#7d8088', '#aaaaaa': '#474a50', '#e6e6e6': '#2a2d32'}
RAL_BREAK = 2022.5   # IEEE Xplore strips URLs from RA-L abstracts from 2023 on


def share(folder):
    conf, year = folder.split(os.sep)[-2:]
    papers = sum(len(pd.read_csv(f)) for f in glob.glob(f'{folder}/export*.csv'))
    k = pd.read_csv(f'{folder}/{conf}_{year}_code_available.csv', keep_default_na=False, dtype=str)
    if FOUND:
        f = k[(k.code_url != '') & ~k.clone_status.isin(['not_found', 'invalid_url'])]
        repos = set(f.code_url.str.lower().map(lambda u: re.sub(r'^(https?://[^/]+/[^/]+/[^/#?]+).*', r'\1', u)).str.replace(r'\.git$', '', regex=True))
        return int(year), papers, len(f), repos
    return int(year), papers, int((~k.code_status.isin(['page_code', 'paper_code', 'fulltext_code'])).sum())


def add_dark_mode(path):
    """Fit the SVG to a page's text width, and add a stylesheet that swaps every colour for its dark-theme value when the viewer prefers a
    dark colour scheme (browsers, GitHub); renderers without CSS media queries (LibreOffice) keep
    the light colours written in each element's style."""
    rules = ''.join(f'[style*="{prop}: {light}"]{{{prop}:{dark}!important}}'
                    for light, dark in DARK.items() for prop in ('fill', 'stroke'))
    svg = open(path).read()
    # print size: 6.5 in wide (the text width of a Letter or A4 page with 1-inch margins, as in
    # pandoc's .odt and .docx), so the chart fits the page there; the viewBox keeps the drawing
    w, h = (float(svg.split(f'{k}="', 1)[1].split('pt"', 1)[0]) for k in ('width', 'height'))
    svg = svg.replace(f'width="{w:g}pt" height="{h:g}pt"', f'width="468pt" height="{468 * h / w:.1f}pt"', 1)
    i = svg.index('>', svg.index('<svg')) + 1
    svg = svg[:i] + f'\n <style>@media (prefers-color-scheme: dark){{{rules}}}</style>' + svg[i:]
    open(path, 'w').write(svg)


def main():
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'svg.fonttype': 'path'})
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=100)
    fig.patch.set_facecolor('white')
    ends = []; total_p = 0; total_r = set()
    for conf, label, colour, ls, lw, mk in STYLE:
        rows = sorted(share(os.path.dirname(f)) for f in glob.glob(f'{conf}/[12][0-9][0-9][0-9]/{conf}_*_code_available.csv'))
        rows = [r for r in rows if r[1]]
        if FOUND:
            total_p += sum(r[2] for r in rows); total_r |= set().union(*(r[3] for r in rows))
        xs = [r[0] for r in rows]; ys = [100 * r[2] / r[1] for r in rows]
        hollow = conf == 'RAM'
        ax.plot(xs, ys, color=colour, linestyle=ls, linewidth=lw, marker=mk, markersize=4 if lw > 2 else 3.5,
                markerfacecolor='white' if hollow else colour, markeredgecolor=colour, zorder=3 if conf == 'ICRA' else 2)
        ends.append([ys[-1], ys[-1], f'{label} {ys[-1]:.1f}%', colour, conf == 'ICRA'])
        if conf == 'ICRA':
            i = max(range(len(ys)), key=ys.__getitem__)
            if i < len(ys) - 1:   # the end label already gives the last year's share
                ax.annotate(f'{ys[i]:.1f}%', (xs[i], ys[i]), textcoords='offset points', xytext=(0, 8),
                            ha='center', color=colour, fontweight='bold')
    # end labels, nudged apart so none overlaps
    ends.sort(key=lambda e: e[0])
    for i in range(1, len(ends)):
        ends[i][1] = max(ends[i][1], ends[i - 1][1] + 1.3)
    for y, ly, text, colour, bold in ends:
        ax.annotate(text, (2026, y), xytext=(2026.25, ly), va='center', color=colour,
                    fontweight='bold', annotation_clip=False)
    top = 25 if not FOUND else 5 * (int(max(e[0] for e in ends) // 5) + 2)
    top = max(top, 5 * (int(ax.get_ylim()[1] // 5) + 1))
    ax.axvline(RAL_BREAK, color='#888', linestyle=(0, (3, 3)), linewidth=1, zorder=1)
    ax.text(RAL_BREAK - 0.1, top - 0.8, 'RA-L abstracts lose their code sentence from 2023' if not FOUND else
            'RA-L from 2023: links from arXiv full texts', ha='right', va='center', color='#555')
    ax.set_xlim(2014.6, 2026.4); ax.set_ylim(0, top)
    ax.set_xticks(range(2015, 2027)); ax.set_yticks(range(0, top + 1, 5))
    ax.set_yticklabels([f'{t}%' for t in range(0, top + 1, 5)])
    ax.grid(axis='y', color='#e6e6e6', linewidth=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#aaa')
    ax.tick_params(colors='#555', length=0)
    if FOUND:
        fig.text(0.035, 0.955, f'Code repositories found for {total_p:,} papers ({len(total_r):,} distinct repositories)',
                 fontsize=12.5, color='#222')
        fig.text(0.035, 0.915, "Share of each year's papers with a repository found by any route, not only in the abstract", color='#666')
        fig.text(0.035, 0.045, 'RA-L (dash-dot): from 2023 its links come from arXiv full texts, found for 36% of its '
                 'papers: a lower bound.', color='#666', fontsize=9)
    else:
        fig.text(0.035, 0.955, 'Code mentions rose to about 20% at ICRA and IROS; the journals stay far lower',
                 fontsize=12.5, color='#222')
        fig.text(0.035, 0.915, "Share of each year's papers whose abstract says code is available or will be "
                 '(papers found otherwise not counted), 2015 to 2026', color='#666')
        fig.text(0.035, 0.045, 'RA-L (dash-dot): IEEE removes the code sentence from its abstracts from 2023, so its shares '
                 'after 2022 are not comparable.', color='#666', fontsize=9)
    fig.text(0.035, 0.078, 'ICRA and IROS 2026 are early snapshots (in IEEE Xplore since Sep. and Nov. 2026): '
             'some code was not yet released when checked.', color='#666', fontsize=9)
    fig.text(0.035, 0.012, 'RAM (dotted, open dots) has 65 to 141 articles a year, so its shares jump; it counts '
             '4 R-articles found from their PDFs.', color='#666', fontsize=9)
    fig.subplots_adjust(left=0.07, right=0.86, top=0.87, bottom=0.175)
    fig.savefig(OUT, facecolor='white')
    if OUT.endswith('.svg'):
        add_dark_mode(OUT)
    print(f'{OUT}: ' + ', '.join(e[2] for e in sorted(ends, key=lambda e: -e[0])) + ' in 2026')


if __name__ == '__main__':
    main()
