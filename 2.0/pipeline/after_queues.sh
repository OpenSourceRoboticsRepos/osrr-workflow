#!/usr/bin/env bash
# 2026-12-16: (1) the old full-text scan's papers added to the folders already run (finish.sh); (2) after both
# run queues, the arXiv version of every paper that is not a keyword hit (arxiv_all.py), then finish.sh.
B=/home/ecervera/Desktop/OSRR/2.0; L=$B/chain.log
fin() { echo "$(date '+%d %H:%M') finish $1" >> $L; (cd $B/$1 && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') finish $1 done ($?)" >> $L; }
for f in RAL/2023 RAL/2025 ICRA/2017 ICRA/2026; do fin $f; done
until grep -q "RAL/2026 run done" $L; do sleep 120; done; fin RAL/2026
while pgrep -f "[r]un_queue.sh" > /dev/null; do sleep 300; done
echo "$(date '+%d %H:%M') both queues done; step 9e (arXiv version of every paper) starts" >> $L
for v in ICRA TRO RAM RAL IROS; do for d in $B/$v/20??; do
  f=$v/$(basename $d)
  case $f in RAL/2023|RAL/2024|RAL/2025|RAL/2026|ICRA/2026|IROS/2026) continue;; esac   # scanned in full by the old workflow
  echo "$(date '+%d %H:%M') arxiv_all $f" >> $L
  (cd $d && python3 ../../pipeline/arxiv_all.py > arxiv_all.log 2>&1); echo "$(date '+%d %H:%M') arxiv_all $f done ($?): $(tail -1 $d/arxiv_all.log | cut -c1-120)" >> $L
  fin $f
done; done
echo "$(date '+%d %H:%M') step 9e finished" >> $L
