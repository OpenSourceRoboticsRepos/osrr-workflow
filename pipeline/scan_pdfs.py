#!/usr/bin/env python3
"""Find repository links in the PDFs of 'available' and 'promised' papers that have no code_url (for
'promised' ones, whether the promise was kept). Run from the top level:

    python3 pipeline/scan_pdfs.py          # write inbox/wanted.csv, scan the PDFs in inbox/
    python3 pipeline/scan_pdfs.py --run    # ... and run steps 2b-8 in the folders that changed,
                                           #     then regenerate the database CSV, papers.json and pages/
    python3 pipeline/scan_pdfs.py --inbox inbox/arxiv   # scan another folder (the arXiv PDFs that
                                           #     find_arxiv.py downloads); wanted.csv is still written in inbox/

1. inbox/wanted.csv lists the papers to download (venue, year, IEEE Xplore page, DOI, title, code_status),
   with the file name to save each PDF as: <arnumber>.pdf. Other names work too.
2. Each PDF in inbox/ is matched to its paper: by the arnumber in the file name, else by a DOI in the
   text, else by the title on the first page. Unmatched PDFs stay in inbox/ and are listed.
3. Repository links are collected from the text before the References section (links in the
   bibliography are other people's code), after rejoining URLs that the PDF breaks across lines. Each
   link is scored by the sentence that leads to it: a code word (+2), the authors' own code ("our",
   "this paper", "developed", "can be found": +3), someone else's ("we used", "version 3.1",
   "based on", "alternative": -3), first page (+1), a title word in the repository name (+1). The
   pick needs a score of 3 or more and a clear lead; otherwise code_url stays empty and the candidates
   are listed for a look by hand. Project pages (github.io, sites.google.com) are listed as
   websites, not picked.
4. The result goes to <CONF>/<YEAR>/pdf_links.csv (doi, code_url, candidates, websites, context, pdf),
   which step 2b (add_pdf_links.py) reads; rows already there are kept (edit them by hand to fix a
   pick; delete a row to rescan that PDF). The PDF is moved to <CONF>/<YEAR>/pdfs/<arnumber>.pdf
   (local only: IEEE's copyrighted files, not to be published).
Every pick should be looked at (the summary prints each one with its context) before relying on it,
and the Docker/ROS results of newly cloned repositories reviewed by hand as for any new repository."""
import csv, glob, os, re, shutil, subprocess, sys
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOP)
INBOX = 'inbox'
# Keep in sync with REPO in filter_code_available.py and EXTRA_HOSTS in common.py.
EXTRA_HOSTS = (r'gitee\.com|cau-git\.rz\.uni-kiel\.de|collaborating\.tuhh\.de|gitsvn-nt\.oru\.se|'
               r'git-amd\.tuebingen\.mpg\.de|rgit\.acin\.tuwien\.ac\.at')
REPO = re.compile(r'(?:https?://)?(?:www\.)?((?:github\.com|[\w\-]*gitlab\.(?!io\b)[a-z.\-]+|' + EXTRA_HOSTS +
                  r'|bitbucket\.org|codeberg\.org|huggingface\.co)/[\w.\-]+/[\w.\-]+)', re.I)
SITE = re.compile(r'(?:https?://)?((?:[\w\-]+\.github\.io|sites\.google\.com/view)(?:/[\w.\-~%#/]*)?)', re.I)
NEAR = re.compile(r'\b(source[- ]?codes?|codes?|codebase|implementation|software|available|release[ds]?|'
                  r'open[- ]?sourc\w*|github|repository|package|toolbox|library|project page|website)\b', re.I)
# In the same sentence as the link: the authors' own code ...
OWN = re.compile(r'\b(our|ours|we (provide|release|make|publish|share|open[- ]?source|develop\w*|buil[dt]|implement\w*|creat\w*|wr[io]te)|this (paper|work|letter|article)|'
                 r'(the )?(proposed|presented|developed)|can be (found|downloaded|accessed))\b', re.I)
# ... or someone else's (a tool used, compared with or built upon).
OTHER = re.compile(r'\b(we used|used the|using the|version \d|v\d+\.\d|based on|buil[dt] (on|upon)|provided by|'
                   r'alternative|originally|baseline|official implementation of|third[- ]party|we (compare|adopt|employ|utili[sz]e))\b', re.I)
SENT_END = re.compile(r'[.!?:;]\s+(?=[A-Z0-9(\[])')
NOT_REPO = re.compile(r'/(issues|pulls|wiki|releases|blob|tree)$', re.I)


def targets():
    rows = []
    for f in sorted(glob.glob('*/[12][0-9][0-9][0-9]/*_code_available.csv')):
        conf, year = f.split(os.sep)[:2]
        k = pd.read_csv(f, dtype=str, keep_default_na=False)
        k = k[k.code_status.isin(['available', 'promised']) & (k.code_url == '')]
        for _, r in k.iterrows():
            ar = re.search(r'arnumber=(\d+)', r['PDF Link'])
            rows.append(dict(folder=f'{conf}/{year}', venue=conf, year=year, doi=r['DOI'],
                             arnumber=ar.group(1) if ar else '', title=r['Document Title'], authors=r['Authors'],
                             code_status=r.code_status))
    return pd.DataFrame(rows)


def words(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).split()


def pdf_text(path):
    p = subprocess.run(['pdftotext', '-enc', 'UTF-8', path, '-'], capture_output=True, text=True)
    return p.stdout


def match(path, text, T):
    base = os.path.basename(path)
    m = re.search(r'(?<!\d)(\d{7,8})(?!\d)', base)
    if m and (T.arnumber == m.group(1)).any():
        return T[T.arnumber == m.group(1)].iloc[0], 'file name'
    for doi in re.findall(r'10\.1109/[\w.\-]+\d', text[:20000]):
        hit = T[T.doi.str.lower() == doi.lower()]
        if len(hit): return hit.iloc[0], 'DOI'
    head = ' ' + ' '.join(words(text[:4000])) + ' '
    fname = ' ' + ' '.join(words(os.path.splitext(base)[0])) + ' '
    best = None
    for r in T.itertuples():
        t = ' '.join(words(r.title))
        if len(t) > 15 and (f' {t} ' in head or f' {t} ' in fname):
            if best is None or len(t) > len(' '.join(words(best.title))): best = r
    if best is not None:
        return T.loc[best.Index], 'title'
    return None, ''


def body(text):
    """Text before the bibliography, with URLs broken across lines rejoined."""
    cut = [m.start() for m in re.finditer(r'\n\s*(R\s?EFERENCES|References|Bibliography)\s*\n', text)]
    t = text[:cut[-1]] if cut else text
    hosts = r'(?:github\.com|[\w\-]*gitlab\.[a-z.]+|bitbucket\.org|huggingface\.co)'
    for _ in range(2):  # only where the URL is clearly unfinished:
        t = re.sub(r'(' + hosts + r'/(?:[\w.\-]+/)?)[ \t]*\n[ \t]*(?=\w)', r'\1', t)       # 'github.com/owner/' + 'repo'
        t = re.sub(r'((?:https?://|' + hosts + r')\S*[\-_])[ \t]*\n[ \t]*(?=\w)', r'\1', t)  # 'my-' + 'repo'
    t = re.sub(r'(https?:)\s*//\s*', r'\1//', t)
    t = re.sub(r'\b(github|gitlab|bitbucket)\.\s*\n\s*(com|org)\b', r'\1.\2', t)   # 'https://github.' + 'com/...'
    t = re.sub(r'(github\.com|gitlab\.com|bitbucket\.org)\s*/\s*', r'\1/', t)
    return t


def sentence_before(t, i):
    before = t[max(0, i - 250): i]
    cut = list(SENT_END.finditer(before))
    return ' '.join((before[cut[-1].end():] if cut else before).split())


def footnote_sentence(t, start):
    """For a link on a footnote line ('1 Available at https://...'), the sentence that carries the
    footnote marker ('...a succession of waypoints.1 We use...'), or ''."""
    line_start = t.rfind('\n', 0, start) + 1
    m = re.match(r'\s*(\d{1,2})\s+\S', t[line_start:start + 1])
    if not m: return ''
    n = m.group(1)
    for mk in re.finditer(r'(?<=[A-Za-z.)\]])' + n + r'(?=[\s,.;:])', t):
        if abs(mk.start() - start) < 10: continue           # the footnote itself
        s0 = max(t.rfind('. ', 0, mk.start() - 2), t.rfind('\n\n', 0, mk.start())) + 1
        return ' '.join(t[s0: mk.start() + 1].split())
    return ''


def pdf_hyperlinks(path):
    """The PDF's link annotations as (page, url), from poppler's `pdfinfo -url`. Many papers (arXiv
    versions especially) link their code only through a hyperlink, which the text does not show."""
    p = subprocess.run(['pdfinfo', '-url', path], capture_output=True, text=True)
    out = []
    for line in p.stdout.splitlines()[1:]:
        f = line.split(None, 2)
        if len(f) == 3 and f[0].isdigit(): out.append((int(f[0]), f[2].strip()))
    return out


def find_links(text, title='', authors='', hyperlinks=()):
    t = body(text)
    tw = {w for w in words(title) if len(w) >= 4}
    tcat = ''.join(words(title))                                   # 'robotwebtoolsefficient...'
    surnames = {w for a in authors.split(';') for w in words(a.split()[-1] if a.split() else '') if len(w) >= 4}
    first_page = t.split('\f', 1)[0]
    cands, sites = {}, []
    for m in REPO.finditer(t):
        u = 'https://' + m.group(1).rstrip('.,;:)')
        u = re.sub(r'\.git$', '', u)
        if NOT_REPO.search(u): continue
        ctx = ' '.join(t[max(0, m.start() - 160): m.end() + 60].split())
        sent = sentence_before(t, m.start()) + ' ' + footnote_sentence(t, m.start())
        owner, repo = (m.group(1).split('/') + [''])[1:3]
        name = set(words(owner + ' ' + repo))
        project = any(len(x) >= 6 and x in tcat for x in (re.sub(r'[^a-z0-9]', '', owner.lower()),
                                                          re.sub(r'[^a-z0-9]', '', re.sub(r'\.(jl|py|git)$', '', repo.lower()))))
        author = any(sn in owner.lower() for sn in surnames)
        score = (2 * bool(NEAR.search(sent)) + 3 * bool(OWN.search(sent)) - 3 * bool(OTHER.search(sent))
                 + (m.start() < len(first_page)) + (2 if project else bool(tw & name)) + 2 * author)
        key = u.lower()
        if key not in cands or score > cands[key][1]:
            cands[key] = (u, score, ctx)
    # Links that exist only as hyperlinks have no sentence to score, so only the name counts: named after
    # the paper (+2) or a title word in it (+1), the author's account (+1), first page (+1), +1 base. A pick
    # still needs 3 and a clear lead; an author's account alone is not enough (their earlier tools).
    for page, link in hyperlinks:
        m = REPO.match(link)
        if not m:
            ms = SITE.match(link)
            if ms:
                u = 'https://' + ms.group(1).rstrip('.,;:)/')
                if u not in sites: sites.append(u)
            continue
        u = re.sub(r'\.git$', '', 'https://' + m.group(1).rstrip('.,;:)'))
        if NOT_REPO.search(u) or u.lower() in cands: continue
        owner, repo = (m.group(1).split('/') + [''])[1:3]
        name = set(words(owner + ' ' + repo))
        project = any(len(x) >= 6 and x in tcat for x in (re.sub(r'[^a-z0-9]', '', owner.lower()),
                                                          re.sub(r'[^a-z0-9]', '', re.sub(r'\.(jl|py|git)$', '', repo.lower()))))
        author = any(sn in owner.lower() for sn in surnames)
        score = 1 + (2 if project else bool(tw & name)) + author + (page == 1)
        cands[u.lower()] = (u, score, f'hyperlink in the PDF (page {page}), not in its text')
    # The only repository the paper names at all, and only as a hyperlink: +1 (usually the code link
    # behind "available here" or "[Code]"; occasionally a tool the authors used, so check these picks).
    if len(cands) == 1:
        (k, (u, sc, ctx)), = cands.items()
        if ctx.startswith('hyperlink'): cands[k] = (u, sc + 1, ctx + '; the only repository in the PDF')
    for m in SITE.finditer(t):
        u = 'https://' + m.group(1).rstrip('.,;:)/')
        if u not in sites: sites.append(u)
    ranked = sorted(cands.values(), key=lambda c: -c[1])  # stable: page order among equal scores
    return ranked, sites


def main():
    run = '--run' in sys.argv
    src = sys.argv[sys.argv.index('--inbox') + 1] if '--inbox' in sys.argv else INBOX
    os.makedirs(INBOX, exist_ok=True)
    T = targets()
    T.assign(xplore='https://ieeexplore.ieee.org/document/' + T.arnumber, save_as=T.arnumber + '.pdf')[
        ['venue', 'year', 'xplore', 'doi', 'title', 'code_status', 'save_as']].to_csv(f'{INBOX}/wanted.csv', index=False)
    pdfs = sorted(glob.glob(f'{src}/*.pdf') + glob.glob(f'{src}/*.PDF'))
    n = T.code_status.value_counts()
    print(f"{len(T)} papers without a link ({n.get('available', 0)} available, {n.get('promised', 0)} promised; "
          f'list: {INBOX}/wanted.csv); {len(pdfs)} PDFs in {src}/')
    changed, unmatched, done = set(), [], []
    for path in pdfs:
        text = pdf_text(path)
        if not text.strip():
            unmatched.append((path, 'no text (scanned image?)')); continue
        r, how = match(path, text, T)
        if r is None:
            unmatched.append((path, 'no matching paper (already has a link, data_only, or not in the data)')); continue
        out = f"{r.folder}/pdf_links.csv"
        old = pd.read_csv(out, dtype=str, keep_default_na=False) if os.path.isfile(out) else None
        is_arxiv = bool(re.search(r'_arXiv_[\w.\-]+\.pdf$', os.path.basename(path)))
        if old is not None and (old.doi == r.doi).any():
            # An arXiv version may give the link an earlier scan (of the IEEE PDF) did not find: it
            # replaces a row without a link; a row with one is kept.
            if is_arxiv and (old.loc[old.doi == r.doi, 'code_url'] == '').all():
                old = old[old.doi != r.doi]
            else:
                unmatched.append((path, f'already scanned ({out}); delete its row to rescan')); continue
        ranked, sites = find_links(text, r.title, r.authors, pdf_hyperlinks(path))
        # A pick needs a code word in its sentence and nothing pointing to someone else's code (score >= 3),
        # and must beat the runner-up, or the PDF is left for a look by hand (candidates are still listed).
        pick = ranked[0] if ranked and ranked[0][1] >= 3 and (len(ranked) == 1 or ranked[0][1] > ranked[1][1]) else None
        # arXiv copies (find_arxiv.py: <arnumber>_arXiv_<id>.pdf) are kept apart from the IEEE PDFs.
        ax = re.search(r'_arXiv_([\w.\-]+?)\.pdf$', os.path.basename(path))
        if ax: how += f', arXiv {ax.group(1)}'
        dest = f"{r.folder}/pdfs/{r.arnumber or re.sub(r'[^0-9A-Za-z]+', '_', r.doi)}{'_arXiv' if ax else ''}.pdf"
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.move(path, dest)
        row = dict(doi=r.doi, code_url=pick[0] if pick else '', candidates=' '.join(c[0] for c in ranked),
                   websites=' '.join(sites), context=pick[2] if pick else (ranked[0][2] if ranked else ''),
                   pdf=os.path.relpath(dest, r.folder), matched_by=how)
        new = pd.DataFrame([row])
        (pd.concat([old, new]) if old is not None else new).to_csv(out, index=False, quoting=csv.QUOTE_MINIMAL)
        done.append((r, row)); changed.add(r.folder)
    for r, row in done:
        print(f"\n{r.folder}  {r.doi}  {r.title[:70]}" + ("  [promised]" if r.code_status == 'promised' else ''))
        print(f"  pick: {row['code_url'] or '-'}" + (f"   (other candidates: {len(row['candidates'].split()) - bool(row['code_url'])})" if row['candidates'] else ''))
        if row['websites']: print(f"  websites: {row['websites'][:150]}")
        if row['context']: print(f"  context: …{row['context'][:220]}…")
    for path, why in unmatched:
        print(f'\nleft in {src}: {os.path.basename(path)}: {why}')
    picked = sum(bool(row['code_url']) for _, row in done)
    print(f'\n{len(done)} PDFs scanned, {picked} with a repository link; {len(unmatched)} left in {src}/')
    # --run covers every folder with a pdf_links.csv (picks scanned earlier or edited by hand too);
    # the steps are safe to repeat.
    changed |= {os.path.dirname(f) for f in glob.glob('*/[12][0-9][0-9][0-9]/pdf_links.csv')}
    changed |= {os.path.dirname(f) for f in glob.glob('*/[12][0-9][0-9][0-9]/search_links.csv')}
    if run and changed:
        steps = ['add_pdf_links.py', 'add_search_links.py', 'list_repos.py', 'clone.sh', 'add_clone_status.py', 'check_docker.py',
                 'check_ros.py', 'check_pixi.py', 'add_forks.py']
        for d in sorted(changed):
            for s in steps:
                cmd = ['../../pipeline/' + s] if s.endswith('.sh') else ['python3', '../../pipeline/' + s]
                p = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
                if p.returncode: sys.exit(f'{d}: {s} failed:\n{p.stderr[-2000:]}')
            print(f'{d}: steps 2b-8 done')
        for cmd in (['python3', 'pipeline/export_all.py', 'database/code_available_2015_2026.csv'],
                    ['python3', 'database/web/build_data.py'], ['python3', 'database/web/build_pages.py']):
            subprocess.run(cmd, check=True)
        print('Now review the Docker/ROS matches of the new clones by hand, update the folder READMEs, '
              'push database/pages and republish the artifact (see database/CLAUDE.md).')


if __name__ == '__main__':
    main()
