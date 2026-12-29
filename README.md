# OSRR workflow: source code in robotics papers (ICRA, IROS, RA-L, T-RO, RAM, 2016–2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24945690.svg)](https://doi.org/10.5281/zenodo.24945690)

This repository holds the workflow and the results of a census of the source code linked by robotics
papers: the 42,495 papers of ICRA, IROS, RA-L, T-RO and the RA Magazine (RAM) from 2016 to 2026. The
workflow (3.0, December 2026) is meant to be easy to repeat:

1. **Count** the papers of each venue and year in IEEE Xplore.
2. **Search** Xplore's full text and metadata for five terms: *github*, *gitlab*, *bitbucket*,
   *sourceforge* and *sites.google.com*. They return 8,020 candidate papers.
3. **Find the link** to each paper's own repository in its abstract, its arXiv version or its IEEE PDF.
4. **Open the project pages** that the papers name, and look for the repository there.
5. **Check the repository**: does it still exist, does it hold code, under which licence, how active is it.

One script runs steps 3 to 5, and every hand decision is a line in one file with its reason. 5,835
papers (13.7%) link their own repository, and for 5,244 of them it holds code today.

![Share of each year's papers that link their own code repository, by venue, 2016–2026](3.0/summary_chart.svg)

In 2025, 28.7% of ICRA papers, 21.9% of IROS papers, 22.3% of T-RO papers and 12.6% of RA-L papers link
their code. These shares are lower bounds: Xplore's full-text index leaves out the first-page footnote,
where many papers give the link, and in some years the numbered footnotes of ICRA and IROS papers too.
Compare years with care.

- **Browse the papers:** https://opensourceroboticsrepos.github.io/
- **Copies of the repositories:** the forks and mirrors in this organization
  ([OpenSourceRoboticsRepos](https://github.com/OpenSourceRoboticsRepos)), named `<owner>__<repo>` and
  listed in `forks.tsv`; made from 2026-11-30 on, not kept in sync.
- **Paper:** E. Cervera, *Is the Source Code There, and Does It Run? Availability and
  Reproducibility in Robotics*, arXiv:2612.13548.

## What is here

| Path | Content |
|---|---|
| `3.0/README.md` | The method: rules, repository states, accuracy, files |
| `3.0/run.sh`, `3.0/pipeline/` | The scripts |
| `3.0/searches/` | The Xplore search results (without abstracts) |
| `3.0/papers.csv` | One row per candidate paper: link, where it was found, evidence, state of the repository |
| `3.0/corrections.csv` | The hand decisions, one line per paper with the reason |
| `3.0/summary.md`, `3.0/numbers.json` | The results |
| `database/` | The database (`code_available_2016_2026.csv`) and the paper browser (`web/`) |
| `forks.tsv` | Each repository and its copy in this organization |
| `inbox/replications.csv` | The results of the Docker replications |

Earlier versions of this repository, made with other workflows, are in its tags and in the older versions
of the Zenodo archive.

## What is not here, and why

- **IEEE's abstracts.** The CSVs have no `Abstract` column. To repeat the workflow, run
  `3.0/run.sh --api`, which makes the five searches through the IEEE Xplore API (with a free key), or export
  them again from IEEE Xplore into `3.0/searches/`.
- **The papers' PDFs** (IEEE's and arXiv's) and the **saved project pages**, which were read for links.
- **The repositories** themselves: the forks in this organization are the public copies.

## Notes

- Most papers were read by the scripts and the final list includes 841 hand decisions. Many of these came
  from an earlier, hand-reviewed version of this census (`3.0/README.md`, "Accuracy").
- The data are as of 29 December 2026. Repositories change, move or disappear.
- `3.0/github_search.csv` lists the repositories of 240 more candidate papers (and 24 doubtful ones, marked as
  such), found by searching GitHub for the papers without a link: these links were found by search, not given by the
  papers, and they are not counted in any number here.
- Docker, ROS and pixi use (`3.0/inspection.csv`, shown in the browser) was read from clones made in December
  2026 and covers 5,339 of the 5,736 repositories.

## Licence

- **Code** (`*.py`, `*.sh`, the paper browser): MIT licence, `LICENSE`.
- **Data and documentation** (CSV, TSV, JSON, Markdown and SVG files): Creative Commons
  Attribution 4.0 (CC BY 4.0), `LICENSE-DATA.md`.

Both © 2026 Universitat Jaume I. Neither covers the papers' bibliographic records and the short
excerpts quoted from them, which belong to their authors and publishers, nor the linked
repositories and their copies in this organization, which keep their own licences
(`LICENSE-DATA.md` gives the details).
