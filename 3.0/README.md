# Workflow 3.0

A simpler version of the survey, meant to be easy to repeat. Run on 2026-12-28; on 2026-12-29, 18 T-RO papers missing from one of the exports were added.

1. **Totals** (`totals.csv`): the papers of ICRA, IROS, RA-L, RAM and T-RO, 2016-2026, counted by hand in IEEE Xplore (table "IEEE Xplore data").
2. **Candidates** (`searches/<host>/*.csv`): Xplore exports of the papers with github, gitlab, bitbucket, sourceforge or (added later the same day, `searches/google_sites/`) "sites.google.com" in "full text & metadata".
   `pipeline/step2_search.py` makes the same searches through the IEEE Xplore API, with a free key (see "Searching with the API").
3. **Links** (`pipeline/step3_links.py` -> `links.csv`): repositories and project pages in the abstract; in the arXiv version (abstract, comments, PDF); in the IEEE PDF, downloaded by hand.
4. **Project pages** (`pipeline/step4_projects.py` -> `projects.csv`): the repository each page links.
5. **Health** (`pipeline/health.py` -> `health.jsonl`): does the repository exist, does it hold code, licence, last push, archived, stars, releases.

`pipeline/decide.py` joins them in **`papers.csv`**, one row per candidate. `./run.sh` does steps 3 to 5 and writes the database and the summary (`--cached`: no new arXiv requests).

## Rules

- Order of trust: abstract, project page in the abstract, arXiv abstract (and its page), PDF text, project page in the PDF.
- A repository in a PDF needs 2 points and a clear lead. One point each: the sentence says code is available there; it says it is the authors' own; first page;
  named after the paper; owned by an author; the only repository in the text. Minus one if the sentence speaks of someone else's code.
- Names that the PDF broke are completed from the owner's list of repositories (column `repaired_from` for those that did not exist).
- `code_url_auto` is the automatic answer; `code_url` includes `corrections.csv`, the hand review, one line per paper with its reason.
  The authors' own code or hardware design counts; other people's tools and dataset-only repositories do not.

Repository states: `code`; `no_code` (README or pictures only); `design` (CAD); `data`; `archive` (only compressed files); `web_page`; `empty`; `gone`; `error` (the server did not answer).

`wanted.csv` lists the papers with no link and no arXiv version whose IEEE PDF is not here yet: save them in `ieee_pdfs/` and run again; `pipeline/name_pdfs.py` (`--go` to rename) turns Xplore's file names into `<arnumber>.pdf`, checked against the DOI and title in each PDF. The list is now empty (346 PDFs were added on 2026-12-28 and 29). A paper found only by the Google Sites search is left out of the list when the project page in its abstract could be read.

A private or deleted Google Site answers with Google's sign-in form: `projects.csv` marks it `sign-in`, not read (73 pages, 66 papers).

## Accuracy

The scripts pick a link for 5,690 papers; after the review 5,295 of them stand (precision 0.931), and they are 90.7% of the 5,835 links in the final list (recall).
The review changed 95 links, rejected 300 and added 445 that the scripts had not picked. Every decision is one line of `corrections.csv` with its reason. Most of the
added links (reason "link of the 2.0 review") were already known from an earlier version of this census, whose links had been read by hand; the links on which the scripts and that
version agreed were not read again, and the points above were set on half of the papers (the other half gave the same accuracy).

## Searching with the API

`./run.sh --api` does step 2 too, without exports by hand: `pipeline/step2_search.py` asks the IEEE Xplore API and writes `searches_api/`, which the next steps read instead of `searches/`.
It needs a free key (https://developer.ieee.org, "Metadata Search") in the variable `XPLORE_API_KEY` or the file `~/.xplore_key`. The searches of 2016-2026 take 62 calls of the 200 a day that a
key allows, and about 2 minutes; `--years 2027` searches other years. The answers are kept in `cache/xplore_api/`: delete it to search again. The API gives no PDFs, and the totals of step 1 are still counted by hand.

Checked on 2026-12-29 against the exports: it returned 8,115 of their 8,119 results (the other 4 are early-access papers that Xplore has since moved to 2027) and 24 more: one added after the export, and 23 T-RO papers
missing from the export of "sites.google.com". For the 7,998 candidates in both, the workflow chose the same repositories. The published results use the exports, completed with the API's
results for those T-RO papers (`searches/google_sites/TRO_2016_2026.csv`; 18 new candidates, 11 with a repository).

## Files

| File | Content |
|---|---|
| `papers.csv` | one row per candidate: link, source, evidence, repository health |
| `corrections.csv` | the hand decisions |
| `links.csv`, `projects.csv`, `arxiv.csv` | every address found, the project pages, the arXiv lookup |
| `link_sources.csv` | where the paper gives the links that the scripts did not read |
| `inspection.csv` | Docker, ROS and pixi in 5,339 of the repositories, from clones made in December 2026 (not a step of this workflow) |
| `numbers.json`, `summary.md`, `summary_chart.svg` | results (`pipeline/export.py`, `pipeline/summary.py`, `pipeline/plot.py`); the paper, the browser and the README files quote `numbers.json` |
| `../database/code_available_2016_2026.csv` | the database behind the paper browser |
| `replications_renamed.csv`, `pipeline/replication_stats.py` | replications of repositories that changed name; the replication numbers of the paper |

`cache/`, the PDFs and the abstracts of the Xplore exports are not redistributed: to repeat the workflow, export the searches again (step 2), then `./run.sh`, or use `./run.sh --api`. It needs Python 3 with pandas, requests,
beautifulsoup4 and matplotlib, `pdftotext` (poppler-utils), and the GitHub command line `gh`, logged in. The public files are enough to rebuild the results
from `papers.csv`: `python3 pipeline/export.py; python3 pipeline/summary.py > summary.md; python3 pipeline/plot.py`.
