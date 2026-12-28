"""Workflow 3.0: matching a paper with its arXiv version (used by step3_links.py). An entry is accepted only if its title is at
least 0.9 similar after normalizing and one of the IEEE authors' surnames is among the arXiv authors."""
import re, unicodedata
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
import requests

API = 'https://export.arxiv.org/api/query'
NS = {'a': 'http://www.w3.org/2005/Atom', 'x': 'http://arxiv.org/schemas/atom'}
HEAD = {'User-Agent': 'osrr-paper-code-survey/1.0 (arXiv API client)'}
PAUSE = 3.1
# 'and', 'or', 'not' are query operators; the others are stopwords arXiv's title search drops.
STOP = {'and', 'or', 'not', 'the', 'for', 'with', 'from', 'via', 'into', 'its', 'are', 'how', 'can', 'using', 'based', 'towards', 'toward', 'through'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'\$[^$]*\$', ' ', s)                      # LaTeX in IEEE titles ($\mathcal{S}^{2}$Net)
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s.lower()).split())


def surnames(authors):
    out = set()
    for a in authors.split(';'):
        p = norm(a).split()
        if p: out.add(p[-1])
    return out


def best_entry(xml, title, authors):
    root = ET.fromstring(xml)
    best = None
    sn = surnames(authors)
    for e in root.findall('a:entry', NS):
        t = ' '.join(e.findtext('a:title', '', NS).split())
        sim = SequenceMatcher(None, norm(t), norm(title)).ratio()
        names = {norm(a.findtext('a:name', '', NS)).split()[-1] for a in e.findall('a:author', NS) if norm(a.findtext('a:name', '', NS))}
        if sim >= 0.9 and sn & names and (best is None or sim > best[1]):
            aid = e.findtext('a:id', '', NS).rsplit('/abs/', 1)[-1]
            best = (aid, sim, t)
    return best
