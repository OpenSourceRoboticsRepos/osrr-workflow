#!/usr/bin/env bash
# 2026-12-17: after the IROS run queue, the arXiv versions of the papers that are not keyword hits, for RA-L 2016-2021 and
# T-RO (the venues whose code links sit in the first-page footnote that Xplore does not index, see xplore_check.md);
# only the arXiv-metadata and page-1 picks are added (add_fulltext.py via finish.sh).
B=/home/ecervera/Desktop/OSRR/2.0; L=$B/chain.log
while pgrep -f "[r]un_queue.sh" > /dev/null; do sleep 300; done
for f in RAL/2016 RAL/2017 RAL/2018 RAL/2019 RAL/2020 RAL/2021 TRO/2015 TRO/2016 TRO/2017 TRO/2018 TRO/2019 TRO/2020 TRO/2021 TRO/2022 TRO/2023 TRO/2024 TRO/2025 TRO/2026; do
  echo "$(date '+%d %H:%M') arxiv_all $f" >> $L
  (cd $B/$f && python3 ../../pipeline/arxiv_all.py > arxiv_all.log 2>&1 && python3 ../../pipeline/arxiv_page1.py >> arxiv_all.log 2>&1)
  echo "$(date '+%d %H:%M') arxiv_all $f done ($?): $(tail -1 $B/$f/arxiv_all.log | cut -c1-120)" >> $L
  (cd $B/$f && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') finish $f done ($?)" >> $L
done
echo "$(date '+%d %H:%M') arXiv queue (RA-L 2016-2021, T-RO) finished" >> $L
