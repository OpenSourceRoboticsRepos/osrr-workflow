# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A data-analysis workspace (not a software project, not a git repo) that finds robotics papers (the ICRA and IROS conferences, the RA-L and T-RO journals, the RA Magazine RAM) whose abstract says source code is available, then locates, clones and inspects each repository (Docker, ROS, pixi). One folder per venue and year (ICRA, IROS, T-RO and RAM 2015–2026, RA-L 2016–2026: 59 folders such as `ICRA/2025`, `RAL/2022`, `TRO/2023` or `RAM/2024`; T-RO and RAM added on 2026-12-06), all processed by the shared scripts in `pipeline/`. `summary_2015_2026.md` combines them. No tests, linter or build.

- `pipeline/README.md`: commands, the generic rules, and the `curation.py` keys.
- `ICRA/2025/README.md`: the full description of the method and every column.
- `<CONF>/<YEAR>/README.md`: that conference's hand corrections and results. Keep it in sync when numbers or classifications change.

## Pipeline

Run every step from a conference folder; each one reads and rewrites `<CONF>_<YEAR>_code_available.csv` (named after the folder):

```bash
python3 ../../pipeline/filter_code_available.py   # 1.  abstracts -> creates the CSV (code_url, code_status, evidence)
python3 ../../pipeline/add_page_code.py           # 1b. papers whose abstract only links a project page that links the code (page_code.csv from pipeline/find_page_code.py, checked by hand; code_status page_code)
python3 ../../pipeline/add_paper_code.py          # 1c. papers whose code link is known from an earlier study (paper_code.csv; code_status paper_code, source earlier_study; ICRA 2017 and RA-L 2017 since 2026-12-08)
python3 ../../pipeline/add_fulltext_code.py       # 1d. papers whose arXiv full text links the code (fulltext_code.csv; code_status fulltext_code, source arxiv_fulltext or ieee_fulltext; RA-L 2023-2026 and ICRA 2017 since 2026-12-13, ICRA and IROS 2026 since 2026-12-14, see inbox/README.md)
python3 ../../pipeline/find_repos_on_websites.py  # 2.  project websites -> website_repos.csv; code_url, code_url_source
python3 ../../pipeline/add_pdf_links.py           # 2b. links found in the papers' PDFs (pdf_links.csv from pipeline/scan_pdfs.py; see inbox/README.md)
python3 ../../pipeline/add_search_links.py        # 2c. repositories found by searching GitHub (search_links.csv from pipeline/find_github.py; code_url_source github_search, not given by the paper)
python3 ../../pipeline/list_repos.py              # 3a. repos/urls.txt
../../pipeline/clone.sh                           # 3b. repos/<owner>__<repo>/, repos/clone_log.tsv (NEW_CLONES=0 only checks new repositories: not_cloned)
python3 ../../pipeline/add_clone_status.py        # 4.  repo_folder, clone_status
python3 ../../pipeline/check_docker.py            # 5.  readme_docker, docker_files, own_docker
python3 ../../pipeline/check_ros.py               # 6.  readme_ros, ros_version, ros_packages
python3 ../../pipeline/check_pixi.py              # 7.  readme_pixi, pixi_files, pixi_text
python3 ../../pipeline/add_forks.py               # 8.  fork_url (from ../../forks.tsv: the copies in the GitHub organization OpenSourceRoboticsRepos)
```

- **Step 1 overwrites the CSV from scratch**; rerun steps 1b–8 after it. Every step can be rerun on its own.
- Step 2 saves every fetched page in `websites/` and reuses it, so reruns are reproducible offline; `--refresh` fetches the pages again (results can then drift as pages change). Step 3b needs network access for new repositories and skips existing ones; clones run 6 in parallel with a 1-hour timeout, failures are retried 2 at a time and then as a partial clone (logged `partial`), so run it in the background.
- Before cloning new URLs, check them with `git ls-remote`; add corrections to `URL_FIX`. A failed clone leaves git's error in `repos/<folder>.err`.
- `websites/` holds the saved project pages (up to about 1.5 MB per folder).
- `repos/` folders hold the clones of the `available` and (since 2026-11-30) `promised` papers' repositories; `data_only` ones are not cloned. Up to 40 GB per folder, 382 GB in all on 2026-12-07 (T-RO 15 GB, RAM 3.6 GB; on /data, see below), the early years almost nothing; not meant to be committed.

## Where to change things

- **One paper or repository is wrong** → that folder's `curation.py` (`OPEN_SOURCE_OWN`, `EXCLUDE_SUBSTR`, `ADD_BY_HAND`, `WEBSITE_FIX`, `URL_FIX`, `DOCKER_MANUAL`, `ROS_MANUAL`, `ROS_VERSION`), with a comment saying why, and a note in that folder's README.
- **A pattern is wrong in general** → the script in `pipeline/`. Since it affects every conference, back up all the CSVs, rerun every folder and compare every column before and after; then update `pipeline/README.md` and any README whose numbers change.
- Every README keyword match for Docker and ROS was reviewed by hand. After adding repositories, review the new matches the same way rather than trusting the keyword result.

## Other files

- `pipeline/fork_new.py` (from the top level): forks new repositories into OpenSourceRoboticsRepos and adds them to `forks.tsv`; then rerun step 8. `pipeline/find_arxiv.py` downloads the arXiv versions of the papers in `inbox/wanted.csv` to `inbox/arxiv/` (scan them with `python3 pipeline/scan_pdfs.py --inbox inbox/arxiv`); `pipeline/find_github.py` searches GitHub for the papers still in `inbox/wanted.csv` (results in `inbox/github_search.csv`; every match checked by hand before it goes into a folder's `search_links.csv`). `pipeline/readme_pdf_section.py` rewrites each folder README's section on repositories found in PDFs and by the GitHub search.
- Public copy: https://github.com/OpenSourceRoboticsRepos/osrr-workflow, built in `../OSRR_workflow` by `python3 pipeline/build_public_repo.py` (landing page `pipeline/PUBLIC_README.md`; licences `pipeline/PUBLIC_LICENSE`, MIT for the code, and `pipeline/PUBLIC_LICENSE-DATA.md`, CC BY 4.0 for the data and documentation, both © Universitat Jaume I, copied as `LICENSE` and `LICENSE-DATA.md`; citation `pipeline/PUBLIC_CITATION.cff`, copied as `CITATION.cff`: update its `version`, `date-released` and DOI when publishing a new version; version 1.0.0 is archived on Zenodo, DOI 10.5281/zenodo.24945691, and version 1.1.0 (2026-12-14, with the full-text papers and 590 replications) DOI 10.5281/zenodo.25209781 (made as a new version of the same deposit through the API, `actions/newversion`; concept DOI 10.5281/zenodo.24945690), uploaded through the Zenodo API as a zip of the git tag, since the organization's 3,000+ repositories kept it out of Zenodo's GitHub list), then committed and pushed there. It leaves out the IEEE exports and abstracts, all PDFs (IEEE and arXiv), the saved web pages and the clones; rebuild and push it after changes.
- Organization profile (shown on https://github.com/OpenSourceRoboticsRepos): `profile/README.md` in the repository `OpenSourceRoboticsRepos/.github`, local clone `../OSRR_org_profile`. Its numbers (about 3,870 copies) need updating when they change a lot. Its chart is loaded from `summary_2015_2026_chart_found.svg` in osrr-workflow (since 2026-12-13: the share of papers whose repository was found by any route, with the totals; `python3 pipeline/plot_summary.py --found`), so it follows the public copy.
- Clones live in `/data/ecervera/OSRR` (a mirror of this folder); each `<CONF>/<YEAR>/repos` here is a symlink to it (since 2026-12-02).
- `forks.tsv`: the 3,897 copies (2026-12-14) in the GitHub organization OpenSourceRoboticsRepos (forks, and mirrors of non-GitHub repositories) of the `available` papers' repositories, read by step 8; made from 2026-11-30 on (new repositories are forked as they are added), not kept in sync. The T-RO repositories were copied on 2026-12-06 (70 forks, 4 mirrors), then RAM's (20 forks, 1 mirror); on 2026-12-07, 107 forks of the repositories found in the IEEE PDFs, 4 mirrors of openly licensed ones on other hosts and one snapshot (`rbo-lab/rbo-apc-object-segmentation`, whose host is gone), then 3 forks from the last IEEE PDF batch; on 2026-12-08, 23 forks made by the Replication project for the `paper_code` papers of ICRA 2017 and RA-L 2017, checked and added. On 2026-12-13, 514 forks and 2 mirrors of the RA-L `fulltext_code` repositories, then 5 forks and 1 mirror of ICRA 2017's (3,699 copies); then 29 forks made by the Replication project for `promised` papers (3,728; step 8 fills their `fork_url` too); on 2026-12-14, 144 forks of the ICRA and IROS 2026 `fulltext_code` repositories and 2 of `available` ones (3,874), then 20 for the ICRA 2026 papers found in the IEEE PDFs (3,894), and 3 more made by the Replication project for `promised` papers (3,897). How they were made and what was left out: `pipeline/README.md`.
- `summary_2015_2026.md` (+ `.odt` copy, made with `pandoc summary_2015_2026.md -o summary_2015_2026.odt`): the combined table of all 59 folders (generated by `python3 pipeline/summarize.py`, run from the top level; paste its output into the file when numbers change; its chart `summary_2015_2026_chart.svg`, the share of papers mentioning code per venue and year, is made by `python3 pipeline/plot_summary.py`), with hand-written notes and the list of known problems in the shared rules.
- `database/`: all 4,761 rows of the 59 folder CSVs (3,470 whose abstract mentions code or that were added by hand, 546 `page_code`, 23 `paper_code`, 722 `fulltext_code`) in one file (`code_available_2015_2026.csv`, made with `python3 pipeline/export_all.py database/code_available_2015_2026.csv`) and a static web browser for it (`database/web/`, rebuilt with `python3 database/web/build_data.py`, published without abstracts at https://opensourceroboticsrepos.github.io/ via `database/web/build_pages.py`; the earlier claude.ai artifact copy is retired since 2026-12-06). Built on another computer and copied here on 2026-11-30; regenerate both whenever a folder CSV changes. See `database/CLAUDE.md`.
- `TRO/`: the three IEEE Xplore exports of T-RO (2,623 entries), split by publication year into the 12 folders (`TRO/<YEAR>/export_TRO_<YEAR>.csv`, 2,603 papers; `TRO/TRO_<YEAR>.csv` hold the same rows and are not read). `TRO/not_TRO_rows.csv`: 20 conference papers indexed under T-RO, set aside (8 are in the ICRA or IROS folders). `TRO/README.md` describes the venue.
- `RAM/`: the two IEEE Xplore exports of the *IEEE Robotics & Automation Magazine* (1,556 entries), split by publication year into the 12 folders (`RAM/<YEAR>/export_RAM_<YEAR>.csv`, 1,319 articles). Set aside: `RAM/not_RAM_rows.csv` (7 conference papers indexed under RAM; 2 are in IROS 2023 and ICRA 2026) and `RAM/front_matter_rows.csv` (230 items with no abstract: covers, calendars, ads). Four R-articles (reproducible articles, checked in their IEEE PDFs) were added by DOI with the `curation.py` key `ADD_BY_HAND`. `RAM/README.md` describes the venue.
- `ICRA/2025` also has hand-made reports with no script: `ICRA_2025_system_requirements.csv` (+ `_summary.md`) and `ICRA_2025_research_areas.md`, each with an `.odt`/`.ods` copy. `ICRA_vs_IROS_2025_requirements_comparison.md` at the top level is another such report. They were written before the rules were merged and are not regenerated by the pipeline.
- `*.odt`/`.ods` files are LibreOffice copies of the Markdown/CSV files; update both when editing (`.odt` with `pandoc file.md -o file.odt`, `.ods` with `soffice --headless --convert-to ods file.csv`).
