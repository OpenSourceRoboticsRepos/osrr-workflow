# OSRR workflow: source code in robotics papers (ICRA, IROS, RA-L, T-RO, RAM, 2015–2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24945690.svg)](https://doi.org/10.5281/zenodo.24945690)

This repository holds the workflow and the results of a survey of robotics papers whose abstract
says their source code is, or will be, available: ICRA, IROS, T-RO and the RA Magazine (RAM) 2015–2026 and RA-L 2016–2026,
3,470 papers in 59 venue/year folders, plus 546 papers whose abstract only links a project page that
links the code and 23 ICRA 2017 and RA-L 2017 papers whose code was listed in an earlier study,
*Try to Start It!* (RA-L 2019), and 722 papers whose full text links the code (541 RA-L 2023–2026 papers, from their arXiv
versions, since IEEE removes the code sentence from RA-L abstracts; 8 ICRA 2017 papers found
by an IEEE Xplore full-text search; 173 ICRA and IROS 2026 papers, from their arXiv versions and that search) (all three counted apart). For each paper the workflow finds the code repository (in
the abstract, on the project website, in the paper's PDF or its arXiv version, or, counted apart,
by searching GitHub), and inspects the repositories for Docker, ROS and pixi.

![Share of each year's papers whose code repository was found by any route, by venue, 2015–2026](summary_2015_2026_chart_found.svg)

The share of papers whose code repository was found (by any route: abstract, project page, PDF or
full text, GitHub search) rose to about a quarter at ICRA and a fifth at IROS by 2025; the journals
stay lower. The full tables are in `summary_2015_2026.md`.

- **Browse the papers:** https://opensourceroboticsrepos.github.io/
- **Copies of the repositories:** the forks and mirrors in this organization
  ([OpenSourceRoboticsRepos](https://github.com/OpenSourceRoboticsRepos)), named
  `<owner>__<repo>` and listed in `forks.tsv`; made from 2026-11-30 on, not kept in sync.

## What is here

| Path | Content |
|---|---|
| `pipeline/` | The shared scripts and `pipeline/README.md`: every step, the rules, and how each source of links was added |
| `summary_2015_2026.md` | Combined results of the 59 folders, with notes and the known problems of the rules |
| `<CONF>/<YEAR>/` | One folder per venue and year: `README.md` (hand corrections and results), `curation.py` (the hand-reviewed corrections the scripts read), the folder CSV, and the link lists (`website_repos.csv`, `pdf_links.csv`, `search_links.csv`, `page_code.csv`, `paper_code.csv`, `fulltext_code.csv`) |
| `database/` | All rows in one CSV (`code_available_2015_2026.csv`) and the static paper browser (`web/`) |
| `forks.tsv` | Each repository and its copy in this organization |
| `inbox/` | The lists of papers still without a link, the arXiv lookup and the GitHub search results |
| `ICRA/2025/ICRA_2025_*`, `ICRA_vs_IROS_2025_*` | Hand-made reports on system requirements and research areas |
| `CLAUDE.md` files | Working notes for the AI assistant (Claude Code) that ran most of the workflow under the author's supervision |

Start with `pipeline/README.md` for the method and `ICRA/2025/README.md` for the meaning of every
column. The workflow was run and every match reviewed by hand in November–December 2026.

## What is not here, and why

- **IEEE Xplore exports and abstracts.** The paper records come from IEEE Xplore exports
  (`<CONF>/<YEAR>/export*.csv`), which hold IEEE's copyrighted abstracts. They are left out, and the
  CSVs here have no `Abstract` column; titles, authors, DOIs and the short sentence that shows a
  paper's code status (`evidence`) are kept. To rerun the pipeline from step 1, export the records
  of each venue and year from IEEE Xplore into its folder.
- **The papers' PDFs** (IEEE's and arXiv's), which were scanned for links (`pdf_links.csv` keeps
  each link with a short excerpt around it).
- **The saved project web pages** (`websites/`), which belong to their authors.
- **The clones** of the repositories (`repos/`, over 200 GB of other people's code); the forks in
  this organization are the public copies.

## Notes

- Links whose `code_url_source` is `github_search` were **not given by the paper**: the repository
  has the paper's title in its README or description and is tied to an author, and was checked by
  hand. They are counted apart from the authors' own links.
- The data are as of the date in each file. Repositories change, move or disappear; the copies in
  this organization are snapshots.

## Licence

- **Code** (`*.py`, `*.sh`, the paper browser): MIT licence, `LICENSE`.
- **Data and documentation** (CSV, TSV, JSON, Markdown, LibreOffice and SVG files): Creative Commons
  Attribution 4.0 (CC BY 4.0), `LICENSE-DATA.md`.

Both © 2026 Universitat Jaume I. Neither covers the papers' bibliographic records and the short
excerpts quoted from them, which belong to their authors and publishers, nor the linked
repositories and their copies in this organization, which keep their own licences
(`LICENSE-DATA.md` gives the details).
