#!/usr/bin/env bash
# Run workflow 2.0 for the venue folders given as arguments (e.g. RAL/2023 IROS/2015), one after the other
# (one arXiv client at a time); progress in 2.0/chain.log. Each run is resumable (caches), so after an
# interruption the same command can simply be started again.
B=/home/ecervera/Desktop/OSRR/2.0
for f in "$@"; do
  echo "$(date '+%d %H:%M') starting $f" >> $B/chain.log
  (cd $B/$f && ../../pipeline/run.sh > run.log 2>&1); echo "$(date '+%d %H:%M') $f run done ($?)" >> $B/chain.log
done
