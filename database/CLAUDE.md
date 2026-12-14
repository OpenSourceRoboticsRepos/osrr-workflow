# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A data-only folder (no code, no build, no tests, not a git repo) holding `code_available_2015_2026.csv`: 4,761 robotics papers (ICRA 1,938, IROS 1,681, RA-L 1,013, and since 2026-12-06 T-RO 102 and RAM 27; 2015–2026): 3,470 whose abstract says source code is, or will be, available (4 RAM R-articles added by hand from their PDFs), since 2026-12-02 546 whose abstract only links a project page that links the code (`page_code`), since 2026-12-08 23 whose code was listed in an earlier study (`paper_code`), and since 2026-12-13 722 papers whose full text links the code (`fulltext_code`: 541 RA-L 2023–2026 papers, from their arXiv versions; 8 ICRA 2017 papers, from an IEEE Xplore full-text search; and since 2026-12-14 173 ICRA and IROS 2026 papers, from their arXiv versions and from the IEEE PDFs that search returned), plus what was found in each linked repository (Docker, ROS, pixi). One row per paper; `DOI` is unique and is the record key.

## Provenance: do not edit the CSV by hand

The CSV is generated from the 59 per-venue/year CSVs of the parent folder (`../<CONF>/<YEAR>/<CONF>_<YEAR>_code_available.csv`) by `pipeline/export_all.py`. Corrections belong in `../<CONF>/<YEAR>/curation.py` or `../pipeline/`, never here. To regenerate it, from the top-level folder (`..`):

```bash
python3 pipeline/export_all.py database/code_available_2015_2026.csv
python3 database/web/build_data.py
```

See `../CLAUDE.md` for the pipeline, `../pipeline/README.md` for the rules, and `../ICRA/2025/README.md` for the full method and column definitions. The paper corpus the rows were selected from (every ICRA/IROS/RA-L paper) is the IEEE Xplore exports `../<CONF>/<YEAR>/export*.csv`.

## Reading the CSV

- UTF-8 **without** a BOM, unlike the raw IEEE exports (`../<CONF>/<YEAR>/export*.csv`). Fields are quoted, and `Abstract` is long, so raise the parser limit (`csv.field_size_limit(10**9)`).
- Columns: `venue`, `year`, `code_status`, then the 28 standard IEEE Xplore export fields (`Document Title` … `Document Identifier`), then the pipeline columns. Multi-valued fields (`Authors`, `Author Affiliations`, `IEEE Terms`, `Author Keywords`, `docker_files`, `pixi_files`, `pixi_text`) are `;`-separated.
- Empty strings mean "not applicable" (for example no URL, or not cloned), not "no". Booleans (`own_docker`) are the strings `True`/`False`; counts such as `Article Citation Count` are floats like `8.0`.

## Pipeline columns

| Column | Values |
|---|---|
| `code_status` | `available` (released or linked), `promised` (future tense only), `data_only` (the repo hosts only a dataset or design files), `page_code` (since 2026-12-02: the abstract says nothing about code but links a project page that links the repository; counted apart), `paper_code` (since 2026-12-08: code listed in the earlier study *Try to Start It!*; counted apart), `fulltext_code` (since 2026-12-13: RA-L 2023–2026, the IEEE abstract says nothing about code but the arXiv full text links the repository; counted apart) |
| `code_url`, `code_url_source` | repository URL; `abstract`, `website` (found on the project page) `pdf` (found in the paper's PDF, IEEE or arXiv version, since 2026-11-30; see `../inbox/README.md`) `project_page` (the `page_code` papers' link, from the page their abstract gives) `earlier_study` (the `paper_code` papers' link), `arxiv_fulltext` (the `fulltext_code` papers' link, since 2026-12-13) or `github_search` (found by searching GitHub for the paper's title and authors and checked by hand: **not given by the paper**; since 2026-12-01). Empty for 445 rows (2026-12-01), mostly `available` papers that say code is released without giving a link |
| `evidence` | the sentence that triggered the classification |
| `repo_folder`, `clone_status` | `<owner>__<repo>`; `cloned`, `not_cloned` (exists, but not cloned; none since 2026-12-02, when the repositories linked on 2026-12-01 were cloned), `not_found` (deleted, private or wrong URL), `invalid_url`, `not_attempted` (`data_only` papers, which are never cloned; `promised` papers are cloned since 2026-11-30), empty = no URL |
| `readme_docker` | `yes`, `dependency` (Docker only for an outside tool), `planned`, `no`, `no_readme` |
| `docker_files`, `own_docker` | every Dockerfile/compose/devcontainer file; `True` if one is at the root or in a top-level `docker*/`, `.devcontainer/` or `.github/` folder (the repo's own, not bundled third-party code) |
| `readme_ros` | `yes` (setup/run needs ROS), `optional`, `data` (rosbags only), `no`, `no_readme` |
| `ros_version`, `ros_packages` | `ROS1`, `ROS2`, `ROS1+ROS2`, `unknown` (from distro/tool names in the README); number of `package.xml` files |
| `readme_pixi`, `pixi_files`, `pixi_text` | README mentions pixi; `pixi.toml`/`pixi.lock`/`pyproject.toml` with `[tool.pixi]`; other text files that mention pixi |
| `fork_url` | the copy of the repository in the GitHub organization OpenSourceRoboticsRepos (filled for 3,949 papers on 2026-12-14; empty for `data_only` papers and for `promised` ones except the 32 forked by the Replication project, empty repositories and unlicensed non-GitHub ones). See `../pipeline/README.md` |

- The repository columns (`readme_*`, `ros_packages`) are filled only for cloned repositories, so use cloned rows as the denominator for Docker/ROS/pixi shares. Since 2026-11-30 `promised` papers' repositories are cloned too; the READMEs and `../summary_2015_2026.md` report `available` papers' repositories separately from them, so filter on `code_status` to match their numbers.
- A few repositories are shared by several papers (the 3,535 non-empty `code_url` values hold 3,496 distinct URLs on 2026-12-06), so dedupe on `repo_folder` when counting repositories rather than papers.
- Every Docker and ROS keyword match was reviewed by hand, so the `readme_docker`/`readme_ros` values are curated, not raw keyword hits.
- RA-L is not comparable with the conferences after 2022: IEEE Xplore strips the URLs from RA-L abstracts from 2023 on, so far fewer RA-L papers are detected (see `../summary_2015_2026.md`). T-RO abstracts almost never carry links (21 of 2,603 name a code host), so most T-RO links come from the papers' PDFs and the GitHub search. The same holds for RAM (venue `RAM`, the IEEE Robotics & Automation Magazine): 2 of its 1,319 abstracts link a repository.

## Layout on this machine (since 2026-11-30)

This folder was built on another computer, where it sat next to `OSRR_repos/` (the pipeline) and `OSRR/` (the paper corpus). Here it lives inside the pipeline folder, `OSRR/database/`, and the parent folder holds everything:

| Path | Content |
|---|---|
| `../<CONF>/<YEAR>/` | The 59 folders (`TRO/` and `RAM/` since 2026-12-06): IEEE Xplore exports, the per-folder CSV, `curation.py`, `websites/`, `repos/` |
| `../<CONF>/<YEAR>/repos/` | The clones: one folder for each of the 3,374 `cloned` rows of this CSV (3,336 distinct repository names, 369 GB in all on 2026-12-06, stored in `/data/ecervera/OSRR` behind symlinks; 313 of the rows are `promised` papers), and no other folders (checked on 2026-11-30) |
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
- **Docker replications (since 2026-12-06).** `build_data.py` also reads `../inbox/replications.csv` (a copy of the results of the private `Replication` project, `~/Desktop/Replication`) and adds, to the papers whose venue, year and `repo_folder` match a row, the keys `xr` (result: `success`, `partial`, `failed`, `not_replicable`, `skipped_nn`); the page shows `failed` as `not_replicable` (merged on 2026-12-09), `xd` (result detail), `xt` (date), `xc` (commit replicated), `xb` (the fork's branch `osrr-replication`, with the Dockerfile and demo) and `xl` (the replication log, `docker/REPLICATION_LOG.md` on that branch). They are not in the CSV. On 2026-12-09: 435 papers (195 `success`, 187 `partial`, 31 `not_replicable`, 22 `skipped_nn`), 388 of them with a public log; the 47 others were not pushed to a fork (nothing to publish), and 2 rows of the file name repositories that are no longer linked (PeerTube, a project website). The page shows a "Replication" filter, a badge linking to the log, a "Docker replication" block in the details and a count in the summary. To refresh: copy the file again, then run `build_data.py` and `build_pages.py` and push `pages/`.
- **Fork filter (since 2026-12-09).** Papers with a cloned repository but no fork are split by reason: `promised` (only released code is forked), `empty` (key `fe`, set by `build_data.py` from the private `../../OSRR_fork_work/fork_log.tsv` lines where GitHub refused an empty repository), `no_licence` (other hosts, mirrored only when openly licensed) and `not_forked` (a GitHub repository not forked yet). On 2026-12-09: 314, 6, 10 and 0.
- **Visit counter (since 2026-12-09).** `build_pages.py` adds GoatCounter to the public copy only (site code `osrr`, dashboard https://osrr.goatcounter.com, private to the user's account: keep the figures out of public pages and repositories). No cookies; filter values chosen are counted as events `filter/<key>/<value>`. The footer says visits are counted.
- `index.html` has no `<html>`/`<head>`/`<body>` tags because it was first published as a claude.ai Artifact, whose host wraps the page itself; `build_pages.py` adds them for GitHub Pages. That artifact is retired (2026-12-06): the public copy below is the published one.

## Public copy on GitHub Pages (`pages/`)

https://opensourceroboticsrepos.github.io/ serves a public copy of the browser from the repository `OpenSourceRoboticsRepos/OpenSourceRoboticsRepos.github.io`; `pages/` is its git clone (commits use the account's GitHub no-reply address, not a personal email). `web/build_pages.py` makes it from `web/index.html` and `web/papers.json`: it wraps the page in `<!doctype html>`/`<html>`/`<head>`/`<body>` (the artifact host adds those, so `web/index.html` has none) and drops the abstracts (IEEE's copyrighted text) from `papers.json`; the page then shows the evidence sentence and the DOI/IEEE Xplore links. After a data change:

```bash
python3 web/build_data.py && python3 web/build_pages.py
git -C pages add -A && git -C pages commit -m "Update data" && git -C pages push
```

