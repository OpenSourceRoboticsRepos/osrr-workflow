"""Repository health, without cloning: GitHub through its GraphQL API (`gh api graphql`, 40 repositories a request),
other hosts with `git ls-remote` (SourceForge: the project page). Cached in health.jsonl, one line per address with the date checked."""
import json, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
from common import P

F = P('health.jsonl')
Q = '''r%d: repository(owner: %s, name: %s) { nameWithOwner isEmpty isArchived isDisabled isFork diskUsage stargazerCount createdAt pushedAt
 licenseInfo { spdxId } primaryLanguage { name } languages(first: 1) { totalSize } issues(states: OPEN) { totalCount } releases { totalCount }
 defaultBranchRef { target { ... on Commit { history { totalCount } tree { entries { name type } } } } }
 a: object(expression: "HEAD:README.md") { ... on Blob { text byteSize } } }'''
CODE = re.compile(r'\.(py|c|cc|cpp|cxx|h|hpp|m|ipynb|jl|rs|java|js|ts|lua|sh|launch|cu|go|cs|f90|slx|mlx|zip|rar|7z|tar|gz)$', re.I)
SOON = re.compile(r'(coming soon|will be (released|available|made|published|open|uploaded|updated)|to be released|code (is )?(under|in) (preparation|review)|'
                  r'release[d]? (the code )?(soon|upon|after)|stay tuned|\bTBD\b|under construction)', re.I)


def load():
    d = {}
    if os.path.isfile(F):
        for l in open(F):
            r = json.loads(l); d[r['url'].lower()] = r
    return d


def github(urls):
    q = 'query {' + '\n'.join(Q % (i, *map(json.dumps, u.rstrip('/').split('/')[-2:])) for i, u in enumerate(urls)) + '}'
    for _ in range(3):
        p = subprocess.run(['gh', 'api', 'graphql', '-f', 'query=' + q], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except ValueError: continue
        if 'data' in j and j['data']: break
    else:                                                    # a batch too heavy for the API: halve it
        if len(urls) == 1: return [dict(url=urls[0], state='error', note=p.stderr[:200])]
        h = len(urls) // 2; return github(urls[:h]) + github(urls[h:])
    err = {e['path'][0]: e.get('type', '') for e in j.get('errors', []) if e.get('path')}
    out = []
    for i, u in enumerate(urls):
        d = j['data'].get(f'r{i}')
        if d is None:
            out.append(dict(url=u, state='gone' if err.get(f'r{i}') == 'NOT_FOUND' else 'error', note=err.get(f'r{i}', ''))); continue
        t = (d['defaultBranchRef'] or {}).get('target') or {}
        ent = (t.get('tree') or {}).get('entries') or []; rd = (d['a'] or {}).get('text') or ''
        dirs = [e['name'] for e in ent if e['type'] == 'tree' and not e['name'].startswith('.')]
        files = [e['name'] for e in ent if e['type'] != 'tree']; size = d['languages']['totalSize'] if d['languages'] else 0
        code = size > 0 or any(CODE.search(f) for f in files) or any(e['type'] == 'commit' for e in ent)
        docs_only = not code and (not dirs or all(re.fullmatch(r'(assets?|images?|imgs?|figs?|figures?|docs?|media|videos?|static|pics?|gifs?|resources?)', x, re.I) for x in dirs))
        html = code and d['primaryLanguage'] and d['primaryLanguage']['name'] in ('HTML', 'CSS', 'SCSS', 'TeX') and not any(CODE.search(f) and not f.endswith('.js') for f in files)
        state = ('empty' if d['isEmpty'] else 'no_code' if docs_only else 'web_page?' if html else 'data_or_design?' if not code else 'code')
        out.append(dict(url=u, state=state, name=d['nameWithOwner'], moved=d['nameWithOwner'].lower() != '/'.join(u.rstrip('/').split('/')[-2:]).lower(),
                        archived=d['isArchived'], fork=d['isFork'], stars=d['stargazerCount'], created=d['createdAt'][:10], pushed=(d['pushedAt'] or '')[:10],
                        commits=(t.get('history') or {}).get('totalCount', 0), license=(d['licenseInfo'] or {}).get('spdxId', ''), language=(d['primaryLanguage'] or {}).get('name', ''),
                        code_kb=size // 1024, size_kb=d['diskUsage'], releases=d['releases']['totalCount'], open_issues=d['issues']['totalCount'],
                        readme=len(rd), soon=bool(SOON.search(rd[:3000])) and state in ('no_code', 'web_page?', 'data_or_design?', 'empty'), dirs=dirs[:12], files=files[:12]))
    return out


CAD = re.compile(r'\.(stl|step|stp|sldprt|sldasm|f3d|f3z|iges|igs|dxf|kicad_pcb|sch|brd|gbr|3mf|scad|ipt|iam|fcstd|x_t)$', re.I)


def deep(r):
    """The state of a repository whose top level does not settle it, from its full list of files."""
    p = subprocess.run(['gh', 'api', f"repos/{'/'.join(r['url'].rstrip('/').split('/')[-2:])}/git/trees/HEAD?recursive=1"], capture_output=True, text=True, timeout=60)
    if p.returncode: return r
    t = json.loads(p.stdout)['tree']; f = [x['path'] for x in t if x['type'] == 'blob']; sub = [x for x in t if x['type'] == 'commit']
    arch = re.compile(r'\.(zip|rar|7z|tar|gz)$', re.I); web = re.compile(r'(^|/)(static|js|javascripts?|assets|_includes|_layouts|css)/|\.js$', re.I)
    code = [x for x in f if CODE.search(x) and not arch.search(x) and not web.search(x)]
    return {**r, 'state': 'code' if code or sub else 'design' if any(CAD.search(x) for x in f) else 'web_page' if any(re.search(r'\.html?$', x, re.I) for x in f)
            else 'archive' if any(arch.search(x) for x in f) else 'data', 'code_files': len(code)}


def other(u):
    if 'sourceforge.net' in u:
        try: s = requests.get(u + '/', timeout=30, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) research-link-checker'}).status_code
        except requests.RequestException as e: return dict(url=u, state='error', note=type(e).__name__)
        return dict(url=u, state={200: 'code', 404: 'gone'}.get(s, 'error'), note=f'HTTP {s}')
    try: p = subprocess.run(['git', 'ls-remote', u], capture_output=True, text=True, timeout=25, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GIT_ASKPASS': 'true'})
    except subprocess.TimeoutExpired: return dict(url=u, state='error', note='timeout')
    if p.returncode == 0: return dict(url=u, state='code' if p.stdout.strip() else 'empty')
    gone = re.search(r'not found|could not read|Authentication failed|does not exist|denied|40[134]', p.stderr)
    return dict(url=u, state='gone' if gone else 'error', note=p.stderr.strip()[-150:])


def settle(urls):
    return [deep(r) if r['state'].endswith('?') else r for r in github(urls)]


def check(urls, today):
    """{address: health} for the addresses, asking only about those not in the cache."""
    d = load(); new = [u for u in dict.fromkeys(urls) if d.get(u.lower(), {}).get('state', 'error') == 'error' or d[u.lower()]['state'].endswith('?')]
    gh = [u for u in new if '//github.com/' in u.lower()]; ot = [u for u in new if u not in set(gh)]
    jobs = [(settle, gh[i:i + 10] if len(gh) < 400 else gh[i:i + 40]) for i in range(0, len(gh), 10 if len(gh) < 400 else 40)] + [(lambda us: [other(u) for u in us], [u]) for u in ot]
    with open(F, 'a') as f, ThreadPoolExecutor(8) as ex:
        for t in as_completed([ex.submit(g, b) for g, b in jobs]):           # saved batch by batch: an interrupted run resumes
            for r in t.result():
                r['checked'] = today; f.write(json.dumps(r) + '\n'); d[r['url'].lower()] = r
            f.flush()
    return d
