"""IEEE Xplore full-text pages saved from the browser (File > Save page), used when the PDF can't be had
(2026-12-19: Xplore denied further PDF downloads after a batch, but still showed the paper as HTML).
html_article(path) -> (arnumber, title, text, hyperlinks): the article only (from the full-text container on),
as text with a page break after the first section and a 'References' line before the bibliography, so
that scan_pdfs.find_links reads it like a PDF's text; hyperlinks as (page, url) with page 1 for the
first section and 2 for the rest."""
import html as H, re


def _text(fragment):
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', fragment, flags=re.S | re.I)
    t = re.sub(r'<(br|/p|/div|/h\d|/li|/section)\b[^>]*>', '\n', t, flags=re.I)
    t = H.unescape(re.sub(r'<[^>]+>', ' ', t))
    return '\n'.join(' '.join(l.split()) for l in t.splitlines() if l.strip())


def html_article(path):
    t = open(path, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<meta property="og:title" content="([^"]*)"', t)
    title = H.unescape(m.group(1)).strip() if m else ''
    m = re.search(r'"articleNumber":"(\d+)"', t)
    arnumber = m.group(1) if m else ''
    i = t.find('class="document-text')
    art = t[i:] if i >= 0 else t
    j = re.search(r'id="references-section-container"|class="[^"]*\breference-container|id="references"', art)
    refs = art[j.start():] if j else ''
    art = art[:j.start()] if j else art
    k = art.find('id="sec2"')
    first, rest = (art[:k], art[k:]) if k > 0 else (art, '')
    links = [(1, H.unescape(u)) for u in re.findall(r'href="(https?://[^"]+)"', first)] + \
            [(2, H.unescape(u)) for u in re.findall(r'href="(https?://[^"]+)"', rest)]
    links = [(p, u) for p, u in links if 'ieeexplore.ieee.org' not in u and 'ieee.org/' not in u]
    text = _text(first) + '\n\f' + _text(rest) + ('\nReferences\n' + _text(refs) if refs else '')
    return arnumber, title, text, links
