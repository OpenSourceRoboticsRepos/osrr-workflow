#!/usr/bin/env bash
# Workflow 2.0, all automatic steps for one venue folder (run from it, e.g. 2.0/ICRA/2022). Resumable:
# arXiv lookups, PDFs, project pages and GitHub searches are cached (github_search.csv; find_github.py skips the papers in it). IEEE PDFs in ../../inbox/ are filed
# and scanned when present (PDF_INBOX=DIR ../../pipeline/run.sh reads them from DIR instead); the wanted list is ../../inbox/wanted.csv. Then review review.html, write the
# decisions into curation.py (URL_REVIEW, PICK) and run it again.
set -e
P2=$(dirname "$(readlink -f "$0")"); P1=$P2/../../pipeline
python3 $P2/find_code.py > find_code.log 2>&1
python3 $P2/add_ieee_pdfs.py ${PDF_INBOX:+--inbox "$PDF_INBOX"}
python3 $P2/add_fulltext.py
CSV=$(ls *_code_available.csv)
# step 10: GitHub search (back since 2026-12-20) for the hits still without a link and without an arXiv version
python3 $P2/add_github.py > /dev/null      # the hand review first, so the list leaves out the papers it gave a link
python3 $P2/github_wanted.py
python3 $P1/find_github.py --input "$PWD/github_wanted.csv" --out "$PWD/github_search.csv" > find_github.log 2>&1
python3 $P2/add_github.py
python3 $P1/list_repos.py && $P1/clone.sh > clone_steps.log 2>&1
for s in add_clone_status check_docker check_ros check_pixi; do python3 $P1/$s.py >> clone_steps.log 2>&1; done
python3 $P2/review.py
[ -d "$P1/../$(basename $(dirname $PWD))/$(basename $PWD)" ] && python3 $P2/compare_old.py | head -9
cat counts.json
