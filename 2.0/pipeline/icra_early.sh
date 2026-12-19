#!/usr/bin/env bash
# Workflow 2.0 on ICRA 2015, 2016, 2018-2021 (2026-12-19), one after another
cd "$(dirname "$(readlink -f "$0")")/.."
for y in 2015 2016 2018 2019 2020 2021; do
  (cd ICRA/$y && ../../pipeline/run.sh > run.log 2>&1); echo "$(date '+%d %H:%M') run ICRA/$y ($?)" >> chain.log
done
echo "$(date '+%d %H:%M') icra_early done" >> chain.log
