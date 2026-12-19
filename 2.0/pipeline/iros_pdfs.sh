#!/usr/bin/env bash
# 2026-12-17: the IROS IEEE PDF batch (inbox/hold_IROS_2026-12-17): match and scan them per year, then redo the later steps.
B=/home/ecervera/Desktop/OSRR/2.0; L=$B/chain.log; H=$B/inbox/hold_IROS_2026-12-17
for y in 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024 2025 2026; do
  f=IROS/$y; echo "$(date '+%d %H:%M') ieee pdfs $f" >> $L
  (cd $B/$f && python3 ../../pipeline/add_ieee_pdfs.py --inbox $H > ieee_pdfs.log 2>&1 && ../../pipeline/finish.sh > finish.log 2>&1)
  echo "$(date '+%d %H:%M') ieee pdfs $f done ($?): $(ls $H | wc -l) PDFs left" >> $L
done
