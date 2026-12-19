#!/usr/bin/env bash
# 2026-12-18: apply the hand review (finish.sh) to the folders listed in review_queue.txt, one at a time, as the
# reviewers finish; stops at a line END.
B=/home/ecervera/Desktop/OSRR/2.0; L=$B/chain.log; Q=$B/review_queue.txt; D=$B/review_queue.done; touch $Q $D
while true; do
  f=$(grep -vxFf $D $Q | head -1)
  if [ -z "$f" ]; then sleep 60; continue; fi
  [ "$f" = END ] && break
  (cd $B/$f && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') finish $f after hand review ($?)" >> $L
  echo "$f" >> $D
done
echo "$(date '+%d %H:%M') hand review applied to every folder" >> $L
