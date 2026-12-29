"""Workflow 3.0: paths, URL patterns and the candidate list shared by the steps."""
import glob, os, re
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # 3.0/
P = lambda *a: os.path.join(TOP, *a)
for _d in ('cache/pages', 'cache/text', 'arxiv_pdfs', 'ieee_pdfs'): os.makedirs(P(_d), exist_ok=True)   # not in the public copy
VENUES = {'IEEE Robotics and Automation Letters': 'RAL', 'IEEE Transactions on Robotics': 'TRO',
          'IEEE Robotics & Automation Magazine': 'RAM'}
OTHER_HOSTS = (r'gitee\.com|codeberg\.org|cau-git\.rz\.uni-kiel\.de|collaborating\.tuhh\.de|gitsvn-nt\.oru\.se|'
               r'git-amd\.tuebingen\.mpg\.de|rgit\.acin\.tuwien\.ac\.at')
# A repository: owner/name on a code host. SourceForge projects have one name.
REPO = re.compile(r'(?:https?://)?(?:www\.)?(?:((?:github\.com|(?<![\w\-])[\w\-]{0,30}gitlab\.(?!io\b)[a-z][a-z.\-]{0,40}[a-z]|bitbucket\.org|' + OTHER_HOSTS +
                  r')/[\w.\-]+/[\w.\-]+)|(sourceforge\.net/(?:projects|p)/[\w.\-]+)|((?<![\w\-])[\w\-]{1,40}\.sourceforge\.(?:net|io)))', re.I)
NOT_REPO = re.compile(r'github\.com/(orgs|sponsors|open-source|solutions|resources|enterprise|customer-stories|collections|trending|features|about|login|topics|security|apps|marketplace|settings|users|search)/|gitlab\.[\w.]+/(users|explore|help|groups|-)/|github\.com/[^/]*github\.com|//[^/]*\.com/[^/]*github\.com|'
                      r'\.github\.io$|/(issues|pulls|wiki|releases|blob|tree)$|//(www|downloads?)\.sourceforge', re.I)
# A project page: any other site, except videos, publishers, datasets and social networks.
URL = re.compile(r'(?:https?:\s*/\s*/\s*)?(?:www\.)?[a-z0-9][\w\-]*(?:\.[\w\-]+)*\.'
                 r'(?-i:io|com|org|edu|de|fr|ai|dev|me|ly|net|uk|ch|site|page|app|info|tech|xyz|co|ac|eu|kr|hk|fi|jp|cn|'
                 r'nl|se|es|au|ca|pl|cz|dk|pt|il|sg|tw|br|at|be|it|nz|ie|gr|ru|hu|ro|mx|za|ar|sk|si|tr|th|my|vn|gl)(?!\.[a-z])(?:/[\w\-./~%#?=&]*)?', re.I)
SITE = re.compile(r'(?:https?://)?((?:[\w\-]+\.(?:github|gitlab)\.io|sites\.google\.com/(?:view|site|(?:a/)?[\w\-]+(?:\.[\w\-]+)+))(?:/[\w.\-~%#/]*)?)', re.I)
NOT_SITE = re.compile(r'(youtu\.be|youtube\.com|vimeo\.com|bilibili\.com|doi\.org|ieee\.org|arxiv\.org|creativecommons|huggingface\.co|'
                      r'zenodo\.org|kaggle\.com|linkedin\.com|twitter\.com|facebook\.com|drive\.google|dropbox\.com|github\.com|gitlab\.com|bitbucket\.org)', re.I)


def repo(url):
    """The normalized repository URL that a link starts with, or ''."""
    m = REPO.match(url.strip())
    if not m: return ''
    if m.group(1): u = 'https://' + '/'.join(m.group(1).split('/')[:3])
    elif m.group(2): u = 'https://sourceforge.net/projects/' + m.group(2).split('/')[2]
    else: u = 'https://sourceforge.net/projects/' + m.group(3).split('.')[0]
    u = re.sub(r'\.git$', '', u.rstrip('.,;:)'))
    return '' if NOT_REPO.search(u) or u.endswith('/') else u


def candidates(need_abstracts=False):
    """Step 2: the papers found by any of the searches (searches/<host>/*.csv, or the folder named in SEARCHES), one row per DOI."""
    d = []
    for f in sorted(glob.glob(P(os.environ.get('SEARCHES', 'searches'), '*', '*.csv'))):
        x = pd.read_csv(f, dtype=str, keep_default_na=False, encoding='utf-8-sig'); x['found_by'] = f.split(os.sep)[-2]; d.append(x)
    d = pd.concat(d)
    by = d.groupby('DOI').found_by.agg(lambda s: '+'.join(sorted(set(s))))
    d = d.drop_duplicates('DOI').copy(); d['found_by'] = d.DOI.map(by)
    if 'Abstract' in d: d = d[(d.Authors.str.strip() != '') | (d.Abstract.str.strip() != '')]  # front matter
    elif need_abstracts: raise SystemExit('Steps 3 and 4 read the abstracts, which the public copy leaves out: export the searches again from IEEE Xplore into searches/, or use its API: ./run.sh --api (README.md).')
    else: d = d[d.DOI.isin(pd.read_csv(P('papers.csv'), usecols=['DOI'], dtype=str).DOI)]      # the same papers, without the abstracts
    d['venue'] = d['Publication Title'].map(lambda t: VENUES.get(t) or ('IROS' if 'Intelligent Robots' in t else 'ICRA'))
    d['year'] = d['Publication Year']
    d['arnumber'] = d['PDF Link'].str.extract(r'arnumber=(\d+)')[0]
    return d.sort_values(['venue', 'year', 'arnumber']).reset_index(drop=True)
