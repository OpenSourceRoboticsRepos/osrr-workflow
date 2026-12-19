#!/usr/bin/env bash
# Workflow 2.0: redo the steps after the IEEE PDFs (full-text scan, GitHub matches and hand review, clones,
# checks, review page, comparison) without rerunning find_code or the searches. Run from a venue folder.
set -e
P2=$(dirname "$(readlink -f "$0")"); P1=$P2/../../pipeline
python3 $P2/add_fulltext.py
python3 $P2/add_github.py
python3 $P1/list_repos.py && $P1/clone.sh > clone_steps.log 2>&1
for s in add_clone_status check_docker check_ros check_pixi; do python3 $P1/$s.py >> clone_steps.log 2>&1; done
python3 $P2/review.py
[ -d "$P1/../$(basename $(dirname $PWD))/$(basename $PWD)" ] && python3 $P2/compare_old.py | head -9
