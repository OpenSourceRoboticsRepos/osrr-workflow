#!/usr/bin/env bash
cd "$(dirname "$(readlink -f "$0")")/.."
for y in 2015 2016 2018 2019 2020 2021; do (cd ICRA/$y && ../../pipeline/finish.sh > finish.log 2>&1); echo "$(date '+%d %H:%M') finish ICRA/$y after hand review ($?)" >> chain.log; done
echo "$(date '+%d %H:%M') icra_early_finish done" >> chain.log
