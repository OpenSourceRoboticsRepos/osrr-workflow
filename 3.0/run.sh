#!/usr/bin/env bash
# Workflow 3.0, steps 3 to 5, from searches/ to papers.csv and summary.md. Resumable: everything fetched is kept in cache/.
# --api: step 2 as well, through the IEEE Xplore API (a free key is needed: pipeline/step2_search.py), instead of searches/.
set -e; cd "$(dirname "$0")"
if [ "$1" = --api ]; then shift; python3 pipeline/step2_search.py; export SEARCHES=searches_api; fi
python3 pipeline/step3_links.py "$@"       # --cached: no new arXiv requests
python3 pipeline/step4_projects.py
python3 pipeline/decide.py                 # one repository per paper, corrections.csv, repository health
[ -f pipeline/compare_2_0.py ] && python3 pipeline/compare_2_0.py   # only in the working copy
python3 pipeline/export.py                 # the database (../database/) and numbers.json
python3 pipeline/summary.py > summary.md
python3 pipeline/plot.py                   # summary_chart.svg
