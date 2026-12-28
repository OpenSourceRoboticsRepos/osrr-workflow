#!/usr/bin/env python3
"""Workflow 3.0: the share of each year's papers that link their own code repository, by venue, from numbers.json (export.py).
    python3 pipeline/plot.py                 # -> summary_chart.svg (README files, profile; follows the reader's light or dark theme)
    python3 pipeline/plot.py --pdf FILE      # the paper's figure: no titles or notes, 7 x 3.6 in"""
import json, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from common import *

PDF = sys.argv[sys.argv.index('--pdf') + 1] if '--pdf' in sys.argv else None; OUT = PDF or P('summary_chart.svg')
STYLE = [('ICRA', 'ICRA', '#257de0', '-', 2.4), ('IROS', 'IROS', '#f47230', '-', 2.4), ('RAL', 'RA-L', '#00b894', (0, (8, 3, 2, 3)), 1.8),
         ('TRO', 'T-RO', '#8e5fd6', (0, (5, 4)), 1.8), ('RAM', 'RAM', '#c8457f', (0, (1.5, 3)), 1.8)]          # the browser's venue colours
DARK = {'#257de0': '#338ced', '#f47230': '#e76624', '#00b894': '#00a888', '#8e5fd6': '#a57ce8', '#c8457f': '#e0679c', '#ffffff': '#1c1f23',
        '#222222': '#ececea', '#555555': '#a8abb2', '#666666': '#a8abb2', '#aaaaaa': '#474a50', '#e6e6e6': '#2a2d32'}


def add_dark_mode(path):
    rules = ''.join(f'[style*="{p}: {a}"]{{{p}:{b}!important}}' for a, b in DARK.items() for p in ('fill', 'stroke')); svg = open(path).read()
    w, h = (float(svg.split(f'{k}="', 1)[1].split('pt"', 1)[0]) for k in ('width', 'height'))
    svg = svg.replace(f'width="{w:g}pt" height="{h:g}pt"', f'width="468pt" height="{468 * h / w:.1f}pt"', 1); i = svg.index('>', svg.index('<svg')) + 1
    open(path, 'w').write(svg[:i] + f'\n <style>@media (prefers-color-scheme: dark){{{rules}}}</style>' + svg[i:])


def main():
    N = json.load(open(P('numbers.json'))); C = N['cell']; X = range(2016, 2027); ends = []
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'svg.fonttype': 'path', 'svg.hashsalt': 'osrr'})
    fig, ax = plt.subplots(figsize=(7, 3.6) if PDF else (9, 5.2), dpi=100); fig.patch.set_facecolor('white')
    for v, lab, col, ls, lw in STYLE:
        y = [100 * C[f'{v} {x}']['linked'] / C[f'{v} {x}']['papers'] for x in X]
        ax.plot(X, y, color=col, linestyle=ls, linewidth=lw, marker='o', markersize=4 if lw > 2 else 3.5, markerfacecolor='white' if v == 'RAM' else col, zorder=3 if v == 'ICRA' else 2)
        ends.append([y[-1], y[-1], f'{lab} {y[-1]:.1f}%', col, v == 'ICRA'])
    ends.sort(key=lambda e: e[0])
    for i in range(1, len(ends)): ends[i][1] = max(ends[i][1], ends[i - 1][1] + (1.7 if PDF else 1.3))
    for y, ly, s, col, b in ends: ax.annotate(s, (2026, y), xytext=(2026.25, ly), va='center', color=col, fontweight='bold' if b else 'normal', annotation_clip=False)
    top = 5 * (int(ax.get_ylim()[1] // 5) + 1); ax.set_xlim(2015.6, 2026.4); ax.set_ylim(0, top); ax.set_xticks(list(X)); ax.set_yticks(range(0, top + 1, 5)); ax.set_yticklabels([f'{t}%' for t in range(0, top + 1, 5)])
    ax.grid(axis='y', color='#e6e6e6', linewidth=0.8); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.spines['bottom'].set_color('#aaaaaa'); ax.tick_params(colors='#555555', length=0)
    if PDF: fig.subplots_adjust(left=0.08, right=0.83, top=0.95, bottom=0.09)
    else:
        fig.text(0.035, 0.955, f"{N['linked']:,} of {N['papers']:,} papers link their own code repository", fontsize=12.5, color='#222222')
        fig.text(0.035, 0.915, "Share of each year's papers, by venue", color='#666666')
        fig.text(0.035, 0.045, "Lower bounds: IEEE Xplore's full-text search misses links in first-page footnotes and, in some years, in all footnotes.", color='#666666', fontsize=9)
        fig.text(0.035, 0.012, 'RAM (dotted, open dots) has 115 to 145 papers a year, so its shares jump.', color='#666666', fontsize=9)
        fig.subplots_adjust(left=0.07, right=0.86, top=0.87, bottom=0.14)
    fig.savefig(OUT, facecolor='white', metadata={'CreationDate': None} if PDF else {'Date': None})
    if not PDF: add_dark_mode(OUT)


if __name__ == '__main__': main()
