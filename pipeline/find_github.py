#!/usr/bin/env python3
"""Search GitHub for the repositories of the papers in inbox/wanted.csv. Run from the top level:

    python3 pipeline/find_github.py [--limit N]     # resumable; ~2.5 s per paper (GitHub allows 30 searches/min)
    python3 pipeline/find_github.py --input LIST.csv --out RESULTS.csv   # another list (columns doi, venue, year,
                                                    # code_status, title, and optionally authors), e.g. workflow 2.0's

For each paper it searches GitHub's repositories by the title's distinctive words (name,
description and README) and reads the README of the top 5 results. A repository is a match only if
  - the paper's title appears in its README or description (a line at least 90% similar to the
    title, after removing case, punctuation and LaTeX), and
  - one of the IEEE authors' surnames is the owner's account or appears in the README (or, for a
    title that starts with a system name, the repository and its owner are both named after it),
and it is not a list of papers (names with 'awesome', 'papers', 'list', 'survey', or a README that
quotes many titles). Results, matches and near misses, go to inbox/github_search.csv; nothing is
added to the database: every match is checked by hand first. A repository found this way is not
the paper's own statement (the paper gives no link), so it is recorded as such."""
import base64, csv, json, os, re, subprocess, sys, time, unicodedata
from difflib import SequenceMatcher
import pandas as pd

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOP)
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'inbox/github_search.csv'
WANTED = sys.argv[sys.argv.index('--input') + 1] if '--input' in sys.argv else 'inbox/wanted.csv'
FIELDS = ['doi', 'venue', 'year', 'code_status', 'title', 'result', 'repo', 'similarity', 'author_match', 'stars', 'pushed', 'candidates']
STOP = {'a', 'an', 'the', 'and', 'or', 'for', 'of', 'in', 'on', 'with', 'to', 'from', 'via', 'by', 'using', 'based',
        'towards', 'toward', 'through', 'into', 'its', 'is', 'are', 'at', 'as', 'how', 'can', 'we', 'our'}
LIST = re.compile(r'awesome|papers?\b|paper-?list|reading|survey|list\b|collection|resources', re.I)


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'\$[^$]*\$', ' ', s)
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s.lower()).split())


def gh(*args):
    for attempt in range(6):
        p = subprocess.run(['gh', 'api', *args], capture_output=True, text=True)
        if p.returncode == 0: return json.loads(p.stdout) if p.stdout.strip() else None
        err = p.stderr + p.stdout
        if re.search(r'rate limit|secondary|abuse|403|429|502|503', err, re.I) and 'Not Found' not in err:
            time.sleep(30 * (attempt + 1)); continue
        return None
    return None


def readme(full):
    r = gh(f'repos/{full}/readme')
    if not r or 'content' not in r: return ''
    try: return base64.b64decode(r['content']).decode('utf-8', 'ignore')
    except Exception: return ''


def title_sim(title, text):
    t = norm(title)
    best = 0.0
    for line in re.split(r'[\n#*>|]|(?<=[.!?])\s', text):
        l = norm(line)
        if not l or abs(len(l) - len(t)) > 0.5 * len(t): continue
        best = max(best, SequenceMatcher(None, t, l).ratio())
        if best > 0.98: break
    if t and t in norm(text): best = 1.0
    return best


def main():
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    w = pd.read_csv(WANTED, dtype=str, keep_default_na=False)
    db = pd.read_csv('database/code_available_2015_2026.csv', dtype=str, keep_default_na=False).set_index('DOI')
    done = set(pd.read_csv(OUT, dtype=str).doi) if os.path.isfile(OUT) else set()
    new = not os.path.isfile(OUT)
    f = open(OUT, 'a', newline=''); out = csv.DictWriter(f, FIELDS)
    if new: out.writeheader()
    todo = [r for r in w.itertuples() if r.doi not in done][:limit]
    print(f'{len(todo)} papers to search ({len(done)} done before)', flush=True)
    for i, r in enumerate(todo, 1):
        authors = getattr(r, 'authors', '') or (db.loc[r.doi, 'Authors'] if r.doi in db.index else '')
        surnames = {norm(a).split()[-1] for a in authors.split(';') if norm(a)} - {''}
        words = [x for x in norm(r.title).split() if x not in STOP and len(x) > 2][:8]
        res = gh('-X', 'GET', 'search/repositories', '-f', f"q={' '.join(words)} in:name,description,readme", '-f', 'per_page=5') or {}
        time.sleep(2.2)
        row = dict(doi=r.doi, venue=r.venue, year=r.year, code_status=r.code_status, title=r.title, result='none')
        cands = []
        for it in res.get('items', [])[:5]:
            full = it['full_name']
            if LIST.search(it['name']): continue
            text = (it.get('description') or '') + '\n' + readme(full)
            if len(re.findall(r'arxiv\.org/abs/', text)) > 15: continue        # a list of papers
            sim = title_sim(r.title, text)
            owner = it['owner']['login'].lower()
            am = any(len(s) >= 3 and (s in owner or re.search(r'\b' + re.escape(s) + r'\b', norm(text))) for s in surnames)
            cands.append((sim, am, it, full))
        # Titles that start with a system name ('RoboSherlock: ...'): also search for that name; a
        # repository named after it counts as a title match (the author check still applies).
        m = re.match(r'\s*([A-Za-z][\w\-+]{2,30})(?:\s*\d(?:\.\d)?)?\s*[:–—-]\s', r.title)
        sysname = re.sub(r'[^a-z0-9]', '', m.group(1).lower()) if m else ''
        if sysname and len(sysname) >= 4 and not any(c[0] >= 0.9 and c[1] for c in cands):
            res2 = gh('-X', 'GET', 'search/repositories', '-f', f'q={m.group(1)} in:name', '-f', 'per_page=5') or {}
            time.sleep(2.2)
            seen = {c[3] for c in cands}
            for it in res2.get('items', [])[:5]:
                full = it['full_name']
                if full in seen or LIST.search(it['name']): continue
                if re.sub(r'[^a-z0-9]', '', it['name'].lower()) != sysname: continue
                text = (it.get('description') or '') + '\n' + readme(full)
                owner = it['owner']['login'].lower()
                am = any(len(s) >= 3 and (s in owner or re.search(r'\b' + re.escape(s) + r'\b', norm(text))) for s in surnames)
                am = am or re.sub(r'[^a-z0-9]', '', owner) == sysname      # an organization named after the system
                cands.append((max(0.9, title_sim(r.title, text)), am, it, full))
        cands.sort(key=lambda c: (c[0] >= 0.9 and c[1], c[0]), reverse=True)
        if cands:
            sim, am, it, full = cands[0]
            row.update(repo=f'https://github.com/{full}', similarity=f'{sim:.2f}', author_match=am,
                       stars=it.get('stargazers_count'), pushed=(it.get('pushed_at') or '')[:10],
                       result='match' if sim >= 0.9 and am else 'title_only' if sim >= 0.9 else 'weak')
            row['candidates'] = ' '.join(f'{c[3]}({c[0]:.2f}{"+a" if c[1] else ""})' for c in cands)
        out.writerow(row); f.flush()
        print(f"{i}/{len(todo)} {row['result']:10} {r.venue} {r.year} {r.title[:55]}" + (f"  -> {row.get('repo','')}" if row['result'] != 'none' else ''), flush=True)
    f.close()
    print(pd.read_csv(OUT).result.value_counts().to_string())


if __name__ == '__main__':
    main()
