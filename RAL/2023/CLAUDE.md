# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2023 folder (IEEE Robotics and Automation Letters, volume 8: 1,133 rows, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 34 clones (3.0 GB), 3 of them for `promised` papers; 27 of the repositories were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- Xplore strips the URLs from RAL abstracts from 2023 on, so most papers that release code have no repository URL here; the counts are a lower bound.
- `../RAL_2023.csv` is the same exports concatenated; the pipeline reads only `export*.csv`.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 30 papers, listed in the README section "Links found in arXiv versions and PDFs"; 3 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
