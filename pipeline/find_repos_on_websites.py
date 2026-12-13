"""Step 2. For 'available' papers without a repository URL in the abstract, fetch the project
website linked in the abstract and look for a code-repository link on it.
Writes website_repos.csv (idx, title, website, final_url, status, candidates, best_repo) and fills
the code_url column of the CSV, recording the origin in code_url_source ('abstract' or 'website').
Safe to rerun: URLs from an earlier run of this step are cleared first.

Fetched pages are kept in websites/ (one gzipped JSON file per URL), so a rerun gives the same
result without network access; pass --refresh to fetch every page again. A page that can't be
fetched keeps the candidates of the earlier website_repos.csv, if it had any."""
import gzip, hashlib, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, unquote
import pandas as pd, requests
from bs4 import BeautifulSoup
from common import CSV, EXTRA_HOSTS, curation

# The host part is greedy, so with these domains 'blog.airlab.re.kr' isn't cut at '.ai' nor 'evops.netlify.app' at
# '.net'. A domain may be followed by glued text ('github.comlowner', '/' read as 'l'), but not by '.<letter>'.
# Domains must be lower case, so '1.436.Compared' isn't a website.
URL = re.compile(r'(?:https?:\s*/\s*/\s*)?(?:www\.)?[a-z0-9][\w\-]*(?:\.[\w\-]+)*\.'
                 r'(?-i:io|com|org|edu|de|fr|ai|dev|me|ly|net|uk|ch|site|page|app|info|tech|xyz|co|ac|eu|kr|hk|fi|jp|cn|'
                 r'nl|se|es|au|ca|pl|cz|dk|pt|il|sg|tw|br|at|be|it|nz|ie|gr|ru|hu|ro|mx|za|ar|sk|si|tr|th|my|vn)(?!\.[a-z])(?:/[\w\-./~%#]*)?', re.I)
REPO = re.compile(r'https?://(?:www\.)?(github\.com|gitlab\.com|[\w\-]*gitlab\.[\w.\-]+|' + EXTRA_HOSTS +
                  r'|bitbucket\.org|huggingface\.co)/([\w.\-]+)/([\w.\-]+)', re.I)
# Links that are not the paper's own code: template credits, website repos, datasets, common dependencies.
IGNORE = re.compile(r'nerfies/nerfies\.github\.io|google/nerfies|google/safevalues|[\w\-]*page[\w\-]*template|'
                    r'jekyll|jgthms/bulma|/awesome-|\.github\.io$|github\.com/(sponsors|features|about|login|topics)\b|'
                    r'huggingface\.co/datasets/|facebookresearch/(sam2|dinov2|segment-anything)\b|'
                    r'NVIDIA-Omniverse/IsaacGymEnvs|haosulab/ManiSkill-Learn|whatwg/|'
                    r'/al-folio|/-folio\b|[\w\-]*[-_]theme\b', re.I)  # website themes (al-folio, bulma-clean-theme, sphinx_rtd_theme)
HEADERS = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) research-link-checker'}
FIX = curation('WEBSITE_FIX', {})  # typo'd or moved website URL -> corrected URL

def clean(u):
    u = re.sub(r'\s+', '', u).rstrip('.')
    if not u.lower().startswith('http'):
        u = 'https://' + u
    return FIX.get(u, u)

def repo(m):
    return f'https://{m.group(1)}/{m.group(2)}/{re.sub(r"[.]git$", "", m.group(3))}'

CACHE = 'websites'
REFRESH = '--refresh' in sys.argv

def find(url):
    path = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.json.gz')
    if os.path.exists(path) and not REFRESH:
        page = json.load(gzip.open(path, 'rt'))
    else:
        page = fetch(url)
        if page['status'] in ('ok', 'redirect'):
            os.makedirs(CACHE, exist_ok=True)
            json.dump(page, gzip.open(path, 'wt'))
    if page['status'] != 'ok':
        return url, page['final'], page['status'], page.get('cands', [])
    return url, page['final'], 'ok', candidates(page['final'], page['html'])

def fetch(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=30, allow_redirects=True)
        if r.status_code >= 400:
            return dict(final=r.url, status=f'HTTP {r.status_code}')
    except requests.RequestException as e:
        return dict(final='', status=type(e).__name__)
    if REPO.match(r.url):  # redirect straight to a repo (e.g. bit.ly -> github)
        return dict(final=r.url, status='redirect', cands=[(r.url, 'redirect')])
    return dict(final=r.url, status='ok', html=r.text)

def candidates(final, text):
    html = re.sub(r'<!--.*?-->', '', text, flags=re.S)  # template leftovers in HTML comments
    soup = BeautifulSoup(html, 'html.parser')
    cands = []
    for a in soup.find_all('a', href=True):
        href = unquote(urljoin(final, a['href']))
        q = re.search(r'[?&]q=(https?://[^&]+)', href)   # Google Sites redirect wrapper
        if q:
            href = q.group(1)
        m = REPO.match(href)
        if m and not IGNORE.search(href.rstrip('/')):
            cands.append((repo(m), a.get_text(' ', strip=True)[:40]))
    # Also raw text mentions (e.g. Google Sites, plain text)
    for m in REPO.finditer(unquote(html.replace('\\u003d', '=').replace('\\/', '/'))):
        if not IGNORE.search(repo(m)) and repo(m) not in [c[0] for c in cands]:
            cands.append((repo(m), ''))
    return [c for c in cands if not IGNORE.search(c[0])]

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def name_match(repo_url, website, title):
    """Score of the repository name's words (4+ letters) found in the website URL (2 each) or the paper
    title (1 each): pages often link dependencies or several repositories, and the paper's own is
    usually named after the project."""
    name = re.sub(r'\.(jl|py|git)$', '', repo_url.rstrip('/').rsplit('/', 1)[-1], flags=re.I)
    words = {norm(w) for w in re.split(r'[-_.\s]+|(?<=[a-z])(?=[A-Z])', name) + [name] if len(norm(w)) >= 4}  # + whole name: 'ViNL'
    return sum(2 * (w in norm(website)) + (w in norm(title)) for w in words)  # the website URL counts more

def best(cands, website='', title=''):
    """A link labelled as code ('Code', 'GitHub', 'Source') comes first; among those, and among the rest,
    the repository named after the project (name_match), plus 1 if the link text is the repository's
    name. Ties keep the page order; Hugging Face links only if nothing else is there."""
    if not cands:
        return ''
    host, path = re.match(r'(?:https?://)?([^/]+)/?([^/]*)', website.lower()).groups()
    def site_source(c, t):
        # 'source code' footer link of a page template (Nerfies) to the website's own repository:
        # https://owner.github.io/proj -> github.com/owner/proj (or github.com/org/org for org.github.io).
        owner, name = c.lower().rstrip('/').split('/')[-2:]
        return (host == f'{owner}.github.io' and name in (path, owner)
                and re.fullmatch(r'\W*(website\s+)?source(\s+code)?\W*', t, re.I) is not None)
    def score(c, t):
        if site_source(c, t):
            return -1
        name = c.rstrip('/').rsplit('/', 1)[-1]
        return (10 * bool(re.search(r'\b(code|github|source)\b', t, re.I)) + name_match(c, website, title)
                + (norm(t) == norm(name)))
    gh = [(c, t) for c, t in cands if 'huggingface' not in c]
    if not gh:
        return cands[0][0]
    return max(gh, key=lambda ct: score(*ct))[0]  # max() keeps the first of equal scores

def main():
    k = pd.read_csv(CSV)
    if 'code_url_source' in k:  # undo an earlier run of this step (and of steps 2b and 2c, which run after it)
        k.loc[k.code_url_source.isin(['website', 'pdf', 'github_search']), 'code_url'] = None
    before = k['code_url_source'] if 'code_url_source' in k else pd.Series('', index=k.index)
    k['code_url_source'] = k['code_url'].notna().map({True: 'abstract', False: ''})
    k.loc[before == 'earlier_study', 'code_url_source'] = 'earlier_study'  # step 1c's links
    for s in ('arxiv_fulltext', 'ieee_fulltext'):  # step 1d's links
        k.loc[before == s, 'code_url_source'] = s
    if 'code_status' in k:  # steps 1b and 1c's rows keep their source (project page, earlier study)
        k.loc[k.code_status == 'page_code', 'code_url_source'] = 'project_page'
    a = k[(k.code_status == 'available') & k.code_url.isna()]
    unspace = lambda t: re.sub(r'(sites\.google\.com/)\s+', r'\1', t)  # PDF extraction: 'sites.google.com/ view/x'
    VIDEO = re.compile(r'(youtu\.be|youtube\.com|vimeo\.com|bilibili\.com)\b', re.I)  # videos are not project pages
    sites = lambda t: [u for u in URL.findall(unspace(t)) if not VIDEO.search(u)]
    jobs = [(i, r['Document Title'], clean(sites(r.Abstract)[0])) for i, r in a.iterrows() if sites(r.Abstract)]
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda j: find(j[2]), jobs))
    prev = {}
    if os.path.exists('website_repos.csv'):
        p = pd.read_csv('website_repos.csv', keep_default_na=False)
        prev = {r.website: r for _, r in p.iterrows() if r.candidates}
    rows = []
    for (i, t, u), (_, final, status, cands) in zip(jobs, res):
        if status not in ('ok', 'redirect') and u in prev:  # unreachable now: keep the earlier candidates
            status = f'{status}; earlier result kept'
            final, cands = prev[u].final_url, [(c, '') for c in prev[u].candidates.split() if not IGNORE.search(c)]
        uniq = list(dict.fromkeys(c for c, _ in cands))
        rows.append(dict(idx=i, title=t, website=u, final_url=final, status=status,
                         candidates=' '.join(uniq), best_repo=best(cands, u, t)))
    out = pd.DataFrame(rows, columns=['idx', 'title', 'website', 'final_url', 'status', 'candidates', 'best_repo'])
    out.to_csv('website_repos.csv', index=False)
    for _, r in out[out.best_repo != ''].iterrows():
        k.loc[r.idx, ['code_url', 'code_url_source']] = [r.best_repo, 'website']
    k.to_csv(CSV, index=False)
    print(len(out), 'websites;', out.status.isin(['ok', 'redirect']).sum(), 'fetched;',
          (out.best_repo != '').sum(), 'with a repo link')

if __name__ == '__main__':
    main()
