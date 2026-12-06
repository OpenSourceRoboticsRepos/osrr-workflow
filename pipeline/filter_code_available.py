"""Step 1. Filter the papers whose abstract states that source code is (or will be) available.

A paper is kept if its abstract either
  * contains a code-repository URL (github.com, any *gitlab.* server, gitee, a few institutional
    hosts, bitbucket, codeberg, sourceforge), or
  * has a sentence pairing a code word (code, codebase, software, implementation)
    with an availability word (available, released, open-sourced, public, can be found, ...), or
  * describes the paper's own contribution as open-source (curation.OPEN_SOURCE_OWN), or
  * is listed by DOI in curation.ADD_BY_HAND (code release stated only in the PDF, as in RAM's R-articles).
Bare project-page links (github.io, sites.google.com) without mention of code are NOT kept.
Sentences containing a substring of curation.EXCLUDE_SUBSTR are ignored.

Output: <CONF>_<YEAR>_code_available.csv with the export columns plus
  code_url    repository URL found in the abstract (may be garbled by PDF extraction)
  code_status 'available', 'promised' (future tense: "will be released", "upon acceptance", "intend to", "plan to"),
              or 'data_only' (repository link that only hosts a dataset/design files)
  evidence    the abstract sentence(s) that triggered the match
This rewrites the CSV from scratch: rerun all later steps after it.
"""
import glob, re
import pandas as pd
from common import CSV, EXTRA_HOSTS, curation

REPO = re.compile(r'(https?://)?(www\.)?(github\.com|[\w\-]*gitlab\.(?!io\b)[a-z.\-]+|' + EXTRA_HOSTS +
                  r'|bitbucket\.org|codeberg\.org|sourceforge\.net)/[\w.\-]+(/[\w.\-]+)?', re.I)
CODE = re.compile(r'\b(source[- ]?codes?|codes?|codebase|software|implementations?)(?=\b|\d)', re.I)  # allow footnote digits: 'code1'
NOTCODE = re.compile(r'\b(binary|policy|executable|task|reward|generating|translat\w*)\s+codes?\b|codes? (of object|or algorithm)|malicious code|text, code', re.I)
AVAIL = re.compile(r'\b(available|avaliable|availability|release[ds]?|releasing|open[- ]?sourc\w*|publicly|public|accessible|can be (found|accessed)|found (at|on|here)|provided|provide|publish(ed)?|share[ds]?|make|made|see|website|page|https?(?=:)|github)\b', re.I)  # 'https' then ':', so 'Code: https://...' counts
FUTURE = re.compile(r'\b(will|soon|upon acceptance|in the future|to be released|intend to|plan(s|ned)? to)\b', re.I)
NOT_DATA_ONLY = re.compile(r'\b(source[- ]?codes?|codes?|codebase|software|implementations?|open[- ]?sourc\w*|simulat\w*|tools?|framework)\b|'
                           r'\b(provide|release|share|publish)\w*\s+(the|our)\s+[\w\- ]{0,30}\bsystem\b', re.I)  # 'we provide the navigation system'

EXCLUDE_SUBSTR = curation('EXCLUDE_SUBSTR', [])
# DOI -> note: papers whose code release is stated outside the abstract (RAM's R-articles, checked in the
# PDF); kept as 'available' with the note as evidence, prefixed 'Added by hand:'. Since 2026-12-06.
ADD_BY_HAND = curation('ADD_BY_HAND', {})
OPEN_SOURCE_OWN = curation('OPEN_SOURCE_OWN', [])

def sentences(text):
    return re.split(r'(?<=[.!?])\s+(?=[A-Z\[])', text)

def classify(abstract):
    # undo PDF-extraction spaces inside URLs: 'github.com/ owner/repo', 'https: //', 'github. io'
    abstract = re.sub(r'(https?:)\s*//\s*', r'\1//', abstract)
    abstract = re.sub(r'(github\.com|gitlab\.com|bitbucket\.org)/\s+', r'\1/', abstract)
    abstract = re.sub(r'(\w)\.\s+(io|com)\b/', r'\1.\2/', abstract)
    abstract = re.sub(r'https?://\S+', lambda u: u.group(0).replace('\u2013', '-'), abstract)  # en dash for '-' inside URLs
    m = REPO.search(abstract)
    ev = [s for s in sentences(abstract)
          if REPO.search(s) or (CODE.search(s) and not NOTCODE.search(s) and AVAIL.search(s))]
    ev = [s for s in ev if not any(x in s for x in EXCLUDE_SUBSTR)]
    ev += [s for s in sentences(abstract) if s not in ev and any(re.search(p, s) for p in OPEN_SOURCE_OWN)]
    if not ev and not m:
        return None
    url = ''
    if m:
        url = m.group(0).rstrip('.')
        if url.lower().endswith('.git'):
            url = url[:-4]
        if not url.lower().startswith('http'):
            url = 'https://' + url
    status = 'promised' if ev and all(FUTURE.search(s) for s in ev) else 'available'
    # Repository link that only hosts a dataset / design files, with no mention of code.
    joined = ' '.join(ev)
    if m and not NOT_DATA_ONLY.search(joined) and re.search(r'\b(data|datasets?|design files)\b', joined, re.I):
        status = 'data_only'
    return url, status, ' | '.join(s.strip() for s in ev)

def main():
    files = sorted(glob.glob('export*.csv'))
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).drop_duplicates('DOI')
    res = df['Abstract'].fillna('').map(classify)
    res = pd.Series([('', 'available', 'Added by hand: ' + ADD_BY_HAND[d]) if r is None and d in ADD_BY_HAND else r
                     for d, r in zip(df.DOI, res)], index=df.index, dtype=object)
    keep = df[res.notna()].copy()
    keep[['code_url', 'code_status', 'evidence']] = (  # no match at all (RAM 2016): empty columns
        pd.DataFrame(res[res.notna()].tolist(), index=keep.index) if len(keep) else '')
    keep.to_csv(CSV, index=False)
    print(f'{len(df)} papers read from {len(files)} files; {len(keep)} mention code availability '
          f'({keep.code_status.value_counts().to_dict()}; '
          f'{(keep.code_url != "").sum()} with a repository URL) -> {CSV}')

if __name__ == '__main__':
    main()
