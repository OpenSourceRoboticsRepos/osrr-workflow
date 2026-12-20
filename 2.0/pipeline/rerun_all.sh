#!/usr/bin/env bash
# Rerun finish.sh in every 2.0 folder, one after another (2026-12-19: GitHub-search links dropped, old Docker/ROS overrides carried over; 2026-12-20: GitHub search back for papers without an arXiv version)
cd "$(dirname "$(readlink -f "$0")")/.."
for d in */20*/; do d=${d%/}; [ -f $d/curation.py ] || continue
  (cd $d && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') rerun $d ($?)" >> chain.log
done
echo "$(date '+%d %H:%M') rerun_all done" >> chain.log
