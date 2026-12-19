#!/usr/bin/env python3
"""Compare a 2.0 venue folder with the old workflow's folder (../../../<CONF>/<YEAR>). Run from the
2.0 folder, e.g. 2.0/ICRA/2017, after find_code.py. Writes compare_old.csv (one row per paper that
either workflow links to code, or that the old one lists) and prints the summary."""
import os, re, sys
import pandas as pd

here = os.getcwd()
conf, year = here.split(os.sep)[-2:]
top = os.path.dirname(os.path.dirname(os.path.dirname(here)))
new = pd.read_csv(f'{conf}_{year}_code_available.csv', dtype=str, keep_default_na=False).set_index('DOI')
old = pd.read_csv(f'{top}/{conf}/{year}/{conf}_{year}_code_available.csv', dtype=str, keep_default_na=False).set_index('DOI')
key = lambda u: re.sub(r'(\.git)?/*$', '', u.lower().replace('http://', 'https://').replace('www.', ''))

rows = []
for doi in sorted(set(old.index) | set(new[new.code_url != ''].index)):
    o = old.loc[doi] if doi in old.index else None
    n = new.loc[doi] if doi in new.index else None
    ou = o.code_url if o is not None else ''
    nu = n.code_url if n is not None else ''
    if ou and nu:
        cat = 'both, same repository' if key(ou) == key(nu) else 'both, different repository'
    elif ou:
        cat = 'old only: not a keyword hit' if n is None else 'old only: hit, no link found'
    elif nu:
        cat = 'new only' if o is None else 'new only (old: listed, no link)'
    else:
        cat = 'neither (old lists it without a link)' + ('' if n is not None else ', not a hit')
    t = (o if o is not None else n)['Document Title']
    rows.append(dict(doi=doi, category=cat, title=t, old_status=o.code_status if o is not None else '',
                     old_source=o.code_url_source if o is not None else '', old_url=ou,
                     new_source=n.code_url_source if n is not None else '', new_url=nu,
                     new_check=n.url_check if n is not None else ''))
c = pd.DataFrame(rows, columns=['doi', 'category', 'title', 'old_status', 'old_source', 'old_url', 'new_source', 'new_url', 'new_check'])
c.to_csv('compare_old.csv', index=False)
print(c.category.value_counts().to_string(), '\n')
print('old:', (old.code_url != '').sum(), 'with a link of', len(old), 'listed;  new:', (new.code_url != '').sum(), 'with a link of', len(new), 'hits')
print(pd.crosstab(c.old_source.replace('', '-'), c.new_source.replace('', '-')).to_string())
