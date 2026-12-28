"""Links in a PDF: the repositories, scored by the sentence that gives them, and the project pages.
Score, one point for each: the sentence says that code is available there; it says it is the authors' own; the link is on the
first page; the repository is named after the paper; its owner is an author; it is the only repository in the text.
Minus one if the sentence speaks of someone else's code. (The weights were fitted on half of workflow 2.0's hand-checked
links and came out about equal; the accuracy on the other half was the same.) The exact form of a link is taken from the
PDF's hyperlinks when they have it."""
import gzip, json, os, re, subprocess
from common import P, REPO, SITE, repo

THING = re.compile(r'\b(source[- ]?codes?|codes?|codebase|implementations?|software|package|toolbox|library|framework|simulator|plugin|'
                   r'algorithms?|scripts?|tools?|repository|source files|open[- ]?sourc\w*)\b', re.I)
GIVE = re.compile(r'\b(available|accessible|released?|found|accessed|downloaded|hosted|provided?|published|open[- ]?sourc\w*|public|see|visit|'
                  r'link|code|website|repository)\b[^.]{0,60}$', re.I)          # just before the link
OWN = re.compile(r'\b(our|ours|we (provide|release|make|publish|share|open[- ]?source|develop\w*|buil[dt]|implement\w*|creat\w*|wr[io]te)|'
                 r'this (paper|work|letter|article)|(the )?(proposed|presented|developed)|can be (found|downloaded|accessed))\b', re.I)
OTHER = re.compile(r'\b(we used|used the|using the|version \d|v\d+\.\d|based on|buil[dt] (on|upon)|provided by|alternative|originally|'
                   r'baseline|official implementation of|third[- ]party|we (compare|adopt|employ|utili[sz]e))\b', re.I)
SENT_END = re.compile(r'[.!?:;]\s+(?=[A-Z0-9(\[])')
words = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).split()
flat = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())


def read(path, key):
    """(text, hyperlinks) of a PDF, cached in cache/text/<key>.json.gz."""
    c = P('cache', 'text', key + '.json.gz')
    if os.path.isfile(c): return json.load(gzip.open(c, 'rt'))
    run = lambda *a: subprocess.run(a, capture_output=True, text=True, errors='replace').stdout
    text = run('pdftotext', '-enc', 'UTF-8', path, '-')
    links = []
    for l in run('pdfinfo', '-url', path).splitlines()[1:]:
        f = l.split(None, 2)
        if len(f) == 3 and f[0].isdigit(): links.append((int(f[0]), f[2].strip()))
    # hyphens that pdftotext drops when it joins two lines: 'my-' / 'repo'
    kept = [m.group(1) + m.group(2) for m in re.finditer(r'(\S*(?:github|gitlab|bitbucket)\S*-)[ \t]*\n[ \t]*(\S+)',
            run('pdftotext', '-raw', '-enc', 'UTF-8', path, '-'))]
    out = [text, links, kept]
    json.dump(out, gzip.open(c + f'.{os.getpid()}', 'wt')); os.replace(c + f'.{os.getpid()}', c)
    return out


def body(text):
    cut = [m.start() for m in re.finditer(r'\n\s*(R\s?EFERENCES|References|Bibliography)\s*\n', text)]
    t = text[:cut[-1]] if cut else text                       # the bibliography lists other people's code
    hosts = r'(?:github\.com|[\w\-]*gitlab\.[a-z.]+|bitbucket\.org)'
    for _ in range(2):
        t = re.sub(r'(' + hosts + r'/(?:[\w.\-]+/)?)[ \t]*\n[ \t]*(?=\w)', r'\1', t)
        t = re.sub(r'((?:https?://|' + hosts + r')\S*[\-_])[ \t]*\n[ \t]*(?=\w)', r'\1', t)
    t = re.sub(r'(https?:)\s*//\s*', r'\1//', t)
    t = re.sub(r'(sites\.google\.)\s*(com/)\s*(?:(view|site)\s*/\s*)?', lambda m: m[1] + m[2] + (m[3] + '/' if m[3] else ''), t)
    # sites.google.com/berkeley.edu/<break>name; a longer address goes on after a break only if the next word has a slash too
    t = re.sub(r'(sites\.google\.com/(?:a/)?[\w\-]+(?:\.[\w\-]+)+)\s*/\s*(?=\w)', r'\1/', t)
    t = re.sub(r'(sites\.google\.com/\S+/)[ \t]*\n?[ \t]*(?=[\w\-]+/\w)', r'\1', t)
    t = re.sub(r'\b(github|gitlab|bitbucket)\.\s*\n\s*(com|org)\b', r'\1.\2', t)
    return re.sub(r'(github\.com|gitlab\.com|bitbucket\.org)\s*/\s*', r'\1/', t)


def sentence(t, i):
    """(the text that leads to a link, the same plus the sentence with its footnote mark)"""
    b = re.sub(r'\[Online\]\.?|Available:|Accessed:.{0,20}', '', t[max(0, i - 300): i]); cut = list(SENT_END.finditer(b))
    s = ' '.join((b[cut[-1].end():] if cut else b).split())
    # a link on a footnote line: also the sentence that carries the footnote mark
    m = re.match(r'\s*(\d{1,2})\s+\S', t[t.rfind('\n', 0, i) + 1: i + 1])
    if m:
        for k in re.finditer(r'(?<=[A-Za-z.)\]])' + m.group(1) + r'(?=[\s,.;:])', t):
            if abs(k.start() - i) >= 10:
                a = max(t.rfind('. ', 0, k.start() - 2), t.rfind('\n\n', 0, k.start())) + 1
                return s, s + ' ' + ' '.join(t[a: k.start() + 1].split())
    return s, s


def named(url, title, authors):
    """(named after the paper, owned by an author), from a repository's address alone."""
    p = url.rstrip('/').split('/'); owner, name = p[-2], re.sub(r'\.(jl|py)$', '', p[-1])
    tw, tc = {w for w in words(title) if len(w) >= 4}, ''.join(words(title))
    sn = {w for a in authors.split(';') for w in words(a.split()[-1] if a.split() else '') if len(w) >= 4}
    proj = any(len(x) >= 6 and x in tc for x in (flat(owner), flat(name)))
    return proj or bool(tw & set(words(owner + ' ' + name))), any(s in owner.lower() for s in sn)


def find(path, key, title, authors):
    """([(url, score, context, the words after it)] best first, [project pages])."""
    text, hyper, kept = read(path, key)
    t = body(text); first = len(t.split('\f', 1)[0])
    exact = {}                                                # flattened address -> as written in a hyperlink or before joining lines
    for u in [h[1] for h in hyper] + kept:
        r = repo(u if u.startswith('http') else u[u.lower().find('git'):])
        if r: exact.setdefault(flat(r), r)
    cands = {}
    for m in REPO.finditer(t):
        r = repo(m.group(0))
        if not r: continue
        r = exact.get(flat(r), r)
        s, full = sentence(t, m.start()); n, a = named(r, title, authors)
        score = bool(THING.search(full) and GIVE.search(s)) + bool(OWN.search(full)) - bool(OTHER.search(full)) + (m.start() < first) + n + a
        if r.lower() not in cands or score > cands[r.lower()][1]:
            cands[r.lower()] = (r, score, ' '.join(t[max(0, m.start() - 160): m.end() + 60].split()), ' '.join(t[m.end(): m.end() + 60].split()) if t[m.end(): m.end() + 1].isspace() else '')
    sites = []
    for page, u in hyper:
        r = repo(u)
        if r:
            if r.lower() not in cands:
                n, a = named(r, title, authors)
                cands[r.lower()] = (r, n + a + (page == 1), f'hyperlink on page {page}', '')
        elif SITE.match(u): sites.append('https://' + SITE.match(u).group(1).rstrip('.,;:)/'))
    if len(cands) == 1:
        (k, c), = cands.items(); cands[k] = (c[0], c[1] + 1, *c[2:])
    sites += ['https://' + m.group(1).rstrip('.,;:)/') for m in SITE.finditer(t)]
    return sorted(cands.values(), key=lambda c: -c[1]), list(dict.fromkeys(sites))
