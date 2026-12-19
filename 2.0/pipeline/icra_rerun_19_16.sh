#!/usr/bin/env bash
cd "$(dirname "$(readlink -f "$0")")/.."
for y in 2019 2016; do (cd ICRA/$y && python3 ../../pipeline/add_ieee_pdfs.py > ieee_pdfs2.log 2>&1 && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') pdfs/html+finish ICRA/$y ($?)" >> chain.log; done
