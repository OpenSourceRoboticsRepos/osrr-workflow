#!/usr/bin/env bash
# File and scan the IEEE PDFs of ICRA 2015, 2016, 2018-2021 from inbox/, then redo the later steps (2026-12-19)
cd "$(dirname "$(readlink -f "$0")")/.."
for y in 2015 2016 2018 2019 2020 2021; do
  (cd ICRA/$y && python3 ../../pipeline/add_ieee_pdfs.py > ieee_pdfs.log 2>&1 && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') pdfs+finish ICRA/$y ($?)" >> chain.log
done
echo "$(date '+%d %H:%M') icra_early_pdfs done ($(ls inbox/*.pdf 2>/dev/null | wc -l) PDFs left in inbox)" >> chain.log
