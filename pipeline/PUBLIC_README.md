# OSRR workflow: source code in robotics papers (ICRA, IROS, RA-L, T-RO, RAM, 2015–2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24945690.svg)](https://doi.org/10.5281/zenodo.24945690)

This repository holds the workflow and the results of a survey of the source code linked by
robotics papers: all 44,277 papers of ICRA, IROS, T-RO and the RA Magazine (RAM) 2015–2026 and
RA-L 2016–2026. **Workflow 2.0** (December 2026, folder `2.0/`) finds 9,235 papers that mention
code, by an IEEE Xplore full-text search for code hosts and release phrases, the code statements
of the abstracts, abstracts that link a project page with code, and, for RA-L, T-RO and ICRA and
IROS 2026, the papers' arXiv versions. For each it looks for the link to the paper's own repository
in the abstract, on the project page, in the arXiv record and in the arXiv or IEEE full text, with
every pick checked by hand under four written rules; 6,483 papers (14.6%) link their code. For the
papers that give no link and have no arXiv version, a GitHub search by title and author found the
code of 308 more (`code_url_source` `github_search`, every match checked by hand, counted apart).
The repositories are cloned and inspected for Docker, ROS and
pixi.

![Share of each year's papers that link their own code repository, by venue, 2015–2026 (workflow 2.0)](2.0/summary_2_0_chart.svg)

About a third of ICRA papers and a quarter of IROS papers linked their code by 2025, and the
journals follow (T-RO 27% in 2025, RA-L 18% in 2024). The full tables are in `2.0/summary_2_0.md`.

- **Browse the papers:** https://opensourceroboticsrepos.github.io/
- **Copies of the repositories:** the forks and mirrors in this organization
  ([OpenSourceRoboticsRepos](https://github.com/OpenSourceRoboticsRepos)), named
  `<owner>__<repo>` and listed in `forks.tsv`; made from 2026-11-30 on, not kept in sync.
- **Paper:** E. Cervera, *Is the Source Code There, and Does It Run? Availability and
  Reproducibility in Robotics*, arXiv:2612.13548.

The top-level `<CONF>/<YEAR>/` folders, `pipeline/` and `summary_2015_2026.md` hold the earlier
workflow (1.x, November–December 2026), which started from the abstracts; it is kept for the record,
and workflow 2.0 reuses its scripts and hand corrections.

## What is here

| Path | Content |
|---|---|
| `2.0/` | Workflow 2.0: `workflow.md` (the steps), `pipeline/` (its scripts; `REVIEW_RULES_2.md`, the four rules of the link review), one folder per venue and year (`2.0/<CONF>/<YEAR>/`: the query exports without abstracts, the folder CSV, `curation.py` with the hand decisions), `summary_2_0.md`, `review_doubtful.md` (cases left open) |
| `pipeline/` | The earlier workflow's shared scripts (also used by 2.0) and `pipeline/README.md`: every step, the rules, and how each source of links was added |
| `summary_2015_2026.md` | Combined results of the earlier workflow's 59 folders, with notes and the known problems of the rules |
| `<CONF>/<YEAR>/` | The earlier workflow, one folder per venue and year: `README.md` (hand corrections and results), `curation.py` (the hand-reviewed corrections the scripts read), the folder CSV, and the link lists (`website_repos.csv`, `pdf_links.csv`, `search_links.csv`, `page_code.csv`, `paper_code.csv`, `fulltext_code.csv`) |
| `database/` | All workflow 2.0 rows in one CSV (`code_available_2015_2026.csv`) and the static paper browser (`web/`) |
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
- **The papers' PDFs** (IEEE's and arXiv's) and the Xplore pages saved for workflow 2.0, which were scanned for links (`pdf_links.csv` keeps
  each link with a short excerpt around it).
- **The saved project web pages** (`websites/`), which belong to their authors.
- **The clones** of the repositories (`repos/`, over 200 GB of other people's code); the forks in
  this organization are the public copies.

## Notes

- Links whose `code_url_source` is `github_search` are **not given by the paper** (in workflow 2.0, step 10 searches only papers with no link and no arXiv version): the repository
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
