"""Where the query terms sit in IEEE PDFs: p1fn (first-page footnote: affiliations, e-mail, DOI), refs (references), pN (body page N).
Usage: python3 pipeline/xplore_where.py PDF...   (2026-12-16, for the Xplore check of RA-L 2025)"""
import re,subprocess,sys
FN=re.compile(r'Manuscript received|Digital Object Identifier|e-mail|This article has supplementary|Recommended for publication',re.I)
TERMS=r'github|gitlab|bitbucket|sourceforge|code\s+is\s+available|code\s+will\s+be\s+available|code\s+is\s+publicly\s+available'
for p in sys.argv[1:]:
    t=subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
    ref=max(t.rfind('\nREFERENCES'),t.rfind('\nReferences'))
    out=[];pos=0
    for i,pg in enumerate(t.split('\f')):
        for x in re.finditer(TERMS,pg,re.I):
            a=pos+x.start(); win=pg[max(0,x.start()-500):x.end()+300]
            loc='p1fn' if i==0 and FN.search(win) else ('refs' if ref>0 and a>ref else f'p{i+1}')
            out.append(f'{x.group(0).lower()[:6]}@{loc}')
        pos+=len(pg)+1
    print(p.split('/')[-1], sorted(set(out)))
