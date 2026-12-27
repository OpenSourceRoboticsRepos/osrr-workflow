# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A data-only folder (no code, no build, no tests, not a git repo) holding `code_available_2015_2026.csv`: since 2026-12-19 the output of **workflow 2.0** (`../2.0/`), 9,235 robotics papers (ICRA 3,206, IROS 2,828, RA-L 2,520, T-RO 562, RAM 119; 2015–2026, RA-L from 2016) that mention code, of the 44,277 papers of the five venues. 6,791 of them (`available`) have a repository: 6,483 link it themselves and 308 were found by a GitHub search (`code_url_source` `github_search`, since 2026-12-20); the other 2,444 (`no_link`) mention code or a code host but no repository was found. Each row also says what was found in the linked repository (Docker, ROS, pixi). One row per paper; `DOI` is unique and is the record key. The earlier workflow's export (4,761 rows, code statuses `available`, `promised`, `data_only`, `page_code`, `paper_code`, `fulltext_code`, and GitHub-search links) was replaced on 2026-12-19; it can be rebuilt with `python3 pipeline/export_all.py` from the old folders.

## Provenance: do not edit the CSV by hand

The CSV is generated from the 59 workflow 2.0 folder CSVs (`../2.0/<CONF>/<YEAR>/<CONF>_<YEAR>_code_available.csv`) by `../2.0/pipeline/export_2_0.py`. Corrections belong in `../2.0/<CONF>/<YEAR>/curation.py` (`URL_REVIEW`, `PICK`, `DOCKER_MANUAL`, `ROS_MANUAL`, `ROS_VERSION`) or the pipeline scripts, never here. To regenerate it, from the top-level folder (`..`):

```bash
(cd 2.0 && python3 pipeline/export_2_0.py ../database/code_available_2015_2026.csv)
python3 database/web/build_data.py
```

See `../2.0/workflow.md` for the steps, `../2.0/pipeline/REVIEW_RULES_2.md` for the four rules of the link review, and `../2.0/summary_2_0.md` for the numbers per venue and year.

## Reading the CSV

- UTF-8 **without** a BOM. Fields are quoted, and `Abstract` is long, so raise the parser limit (`csv.field_size_limit(10**9)`).
- Columns: `venue`, `year`, `code_status`, then the 28 standard IEEE Xplore export fields (`Document Title` … `Document Identifier`), then the pipeline columns. Multi-valued fields (`Authors`, `Author Affiliations`, `IEEE Terms`, `Author Keywords`, `docker_files`, `pixi_files`, `pixi_text`) are `;`-separated.
- Empty strings mean "not applicable" (for example no URL, or not cloned), not "no". Booleans (`own_docker`) are the strings `True`/`False`; counts such as `Article Citation Count` are floats like `8.0`.

## Pipeline columns

| Column | Values |
|---|---|
| `code_status` | `available` (a link to the paper's own repository was found) or `no_link` |
| `hit_by` | the searches that found the paper, joined by `+`: `q1`, `q2` (the two IEEE Xplore full-text searches), `abstract` (the code statements of the abstract), `page` (the abstract links a project page that links a repository), `fulltext` (the arXiv versions of RA-L, T-RO, and ICRA and IROS 2026 papers the search missed) |
| `code_url`, `code_url_source` | repository URL; where it was found: `abstract`, `website` (the project page), `arxiv` (the arXiv record: abstract or comments), `pdf` (the paper's full text, IEEE or arXiv), `github_search` (found by searching GitHub for a paper with no link and no arXiv version: not named by the paper, count it apart). The other links are those named by the paper, its arXiv version or its project page; a link to the paper's own code in a repository that no longer exists is kept |
| `code_url_detail` | the pipeline's own source label (`ieee_pdf`, `arxiv_pdf`, `ieee_html`, `arxiv_metadata_website`, …) |
| `evidence` | the text around the link (or the code statement) |
| `arxiv_id`, `website` | the arXiv version found (title ≥ 0.9 similar and a shared author surname); the project page |
| `repo_folder`, `clone_status` | `<owner>__<repo>`; `cloned`, `not_found` (deleted, private or wrong URL), `invalid_url`, empty = no URL |
| `readme_docker` | `yes`, `dependency` (Docker only for an outside tool), `planned`, `no`, `no_readme` |
| `docker_files`, `own_docker` | every Dockerfile/compose/devcontainer file; `True` if one is at the root or in a top-level `docker*/`, `.devcontainer/` or `.github/` folder |
| `readme_ros` | `yes` (setup/run needs ROS), `optional`, `data` (rosbags only), `no`, `no_readme` |
| `ros_version`, `ros_packages` | `ROS1`, `ROS2`, `ROS1+ROS2`, `unknown`; number of `package.xml` files |
| `readme_pixi`, `pixi_files`, `pixi_text` | README mentions pixi; `pixi.toml`/`pixi.lock`/`pyproject.toml` with `[tool.pixi]`; other text files that mention pixi |
| `fork_url` | the copy of the repository in the GitHub organization OpenSourceRoboticsRepos (`../forks.tsv`, filled by `../2.0/pipeline/add_forks_2_0.py`); empty for empty repositories, other hosts without an open licence and the repositories still in doubt (`../2.0/fork_2_0_doubtful.txt`) |

- The repository columns are filled only for cloned repositories, so use cloned rows as the denominator for Docker/ROS/pixi shares, and dedupe on `repo_folder` when counting repositories rather than papers (6,609 cloned rows, 6,490 distinct repositories on 2026-12-20).
- Every Docker and ROS keyword match was reviewed (the earlier workflow's hand overrides carry over, `../2.0/old_manual.json`; the new repositories' in `../2.0/new_manual.json`).

## Layout on this machine (since 2026-11-30)

This folder was built on another computer, where it sat next to `OSRR_repos/` (the pipeline) and `OSRR/` (the paper corpus). Here it lives inside the pipeline folder, `OSRR/database/`, and the parent folder holds everything:

| Path | Content |
|---|---|
| `../<CONF>/<YEAR>/` | The 59 folders (`TRO/` and `RAM/` since 2026-12-06): IEEE Xplore exports, the per-folder CSV, `curation.py`, `websites/`, `repos/` |
| `../<CONF>/<YEAR>/repos/` | The clones: one folder for each of the 3,374 `cloned` rows of this CSV (3,336 distinct repository names, 369 GB in all on 2026-12-06, stored in `/data/ecervera/OSRR` behind symlinks; 313 of the rows are `promised` papers), and no other folders (checked on 2026-11-30) |
| `../2.0/<CONF>/<YEAR>/` | The workflow 2.0 folders (since 2026-12-19 the source of this CSV): query exports, the folder CSV, `curation.py`, `pdfs/` (IEEE PDFs downloaded by hand and saved Xplore pages), `repos/` (a symlink to `/data/ecervera/OSRR_2.0`, hard links of the old clones plus the new ones) |
| `../pipeline/` | The shared scripts, including `export_all.py` |
| `database/` | This CSV and the web browser |

- On 2026-11-30 the CSV was checked against the 35 folder CSVs here (same 3,344 DOIs, every column identical; `export_all.py` reproduces it byte for byte) and `papers.json` against the CSV (identical). Later that day the repositories of `promised` papers were cloned (see `../pipeline/README.md`, "Revision of 2026-11-30") and the CSV and `papers.json` were regenerated.
- Requirements: Python 3 with `pandas`, `requests`, `beautifulsoup4`; `git`. No other dependencies, not even for the web browser.
- `resume_this_session_with.txt` in this folder names a Claude Code session from the other computer; it cannot be resumed here. The one in `../` is this computer's.
- After the CSV changes, regenerate it and `papers.json` (commands above), then rebuild and push the GitHub Pages copy (below).

## Web browser (`web/`)

A static, dependency-free browser for the CSV: `web/index.html` (search, faceted filters with live counts, a per-year chart by venue, expandable paper details) loads `web/papers.json`.

```bash
python3 web/build_data.py              # regenerate papers.json from the CSV (rerun whenever the CSV changes)
python3 -m http.server -d web 8000     # then open http://localhost:8000 (fetch() does not work from file://)
```

- `papers.json` uses short keys and drops empty fields; the key list is in `build_data.py` and at the top of the page's script. A facet value of `''` in the page means the field was empty (no link, not cloned, not inspected).
- **Docker replications (since 2026-12-06).** `build_data.py` also reads `../inbox/replications.csv` (a copy of the results of the private `Replication` project, `~/Desktop/Replication`) and adds, to the papers whose venue, year and `repo_folder` match a row, the keys `xr` (result: `success`, `partial`, `failed`, `not_replicable`, `skipped_nn`); the page shows `failed` as `not_replicable` (merged on 2026-12-09), `xd` (result detail), `xt` (date), `xc` (commit replicated), `xb` (the fork's branch `osrr-replication`, with the Dockerfile and demo) and `xl` (the replication log, `docker/REPLICATION_LOG.md` on that branch). They are not in the CSV. On 2026-12-27: 1,007 papers (277 `success`, 647 `partial`, 71 `not_replicable`, 10 `skipped_nn`, 2 `failed`), 941 with a public log; 112 of the file's 1,119 rows name repositories the 2.0 data no longer links. On 2026-12-09: 435 papers (195 `success`, 187 `partial`, 31 `not_replicable`, 22 `skipped_nn`), 388 of them with a public log; the 47 others were not pushed to a fork (nothing to publish), and 2 rows of the file name repositories that are no longer linked (PeerTube, a project website). The page shows a "Replication" filter, a badge linking to the log, a "Docker replication" block in the details and a count in the summary. To refresh: copy the file again, then run `build_data.py` and `build_pages.py` and push `pages/`.
- **Fork filter (since 2026-12-09; 2.0 labels since 2026-12-19).** Papers with a cloned repository but no fork are split by reason: `empty` (key `fe`, set by `build_data.py` from the private `../../OSRR_fork_work/fork_log.tsv` lines where GitHub refused an empty repository), `no_licence` (other hosts, mirrored only when openly licensed) and `not_forked` (left for review: the repositories in `../2.0/fork_2_0_doubtful.txt`).
- **2.0 facets (since 2026-12-19).** `index.html` shows `Code link` (`available`/`no_link`), `Link found in` (`us`: abstract, website, pdf, arxiv; `ud` = the detailed label) and `Paper found by` (`hb`, the main search: `xplore` when `hit_by` has a q, else the first route). The old code statuses and the GitHub-search label are gone.
- **Visit counter (since 2026-12-09).** `build_pages.py` adds GoatCounter to the public copy only (site code `osrr`, dashboard https://osrr.goatcounter.com, private to the user's account: keep the figures out of public pages and repositories). No cookies; filter values chosen are counted as events `filter/<key>/<value>`. The footer says visits are counted.
- `index.html` has no `<html>`/`<head>`/`<body>` tags because it was first published as a claude.ai Artifact, whose host wraps the page itself; `build_pages.py` adds them for GitHub Pages. That artifact is retired (2026-12-06): the public copy below is the published one.

## Public copy on GitHub Pages (`pages/`)

https://opensourceroboticsrepos.github.io/ serves a public copy of the browser from the repository `OpenSourceRoboticsRepos/OpenSourceRoboticsRepos.github.io`; `pages/` is its git clone (commits use the account's GitHub no-reply address, not a personal email). `web/build_pages.py` makes it from `web/index.html` and `web/papers.json`: it wraps the page in `<!doctype html>`/`<html>`/`<head>`/`<body>` (the artifact host adds those, so `web/index.html` has none) and drops the abstracts (IEEE's copyrighted text) from `papers.json`; the page then shows the evidence sentence and the DOI/IEEE Xplore links. After a data change:

```bash
python3 web/build_data.py && python3 web/build_pages.py
git -C pages add -A && git -C pages commit -m "Update data" && git -C pages push
```

