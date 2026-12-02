"""Single CSV of every paper whose abstract says its code is available, from all folders.
Run from the top-level folder after steps 1-7:
    python3 pipeline/export_all.py            # -> code_available_2015_2026.csv
Reads every <CONF>/<YEAR>/<CONF>_<YEAR>_code_available.csv and keeps every row
(code_status available, promised or data_only). The leading columns are venue and year
(the folder) and code_status (moved to the front for filtering); then the IEEE Xplore
export fields and the rest of the pipeline's columns (code_url ... pixi_text)."""
import glob, os, sys
import pandas as pd

OUT = sys.argv[1] if len(sys.argv) > 1 else 'code_available_2015_2026.csv'
parts, cols = [], None
for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv')):
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    if cols is None:
        cols = list(d.columns)
    elif list(d.columns) != cols:
        sys.exit(f'{f}: columns differ from the other folders')
    conf, year = f.split(os.sep)[:2]
    d.insert(0, 'code_status', d.pop('code_status'))
    d.insert(0, 'year', year)
    d.insert(0, 'venue', conf)
    parts.append(d)

out = pd.concat(parts, ignore_index=True)
dup = out.DOI[out.DOI != ''].duplicated().sum()
out.to_csv(OUT, index=False)
print(f'{len(out)} papers from {len(parts)} folders -> {OUT} {out.code_status.value_counts().to_dict()}'
      + (f' ({dup} duplicate DOIs)' if dup else ''))
