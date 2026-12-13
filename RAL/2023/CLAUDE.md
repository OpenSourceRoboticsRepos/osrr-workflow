# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2023 folder (IEEE Robotics and Automation Letters, volume 8: 1,133 rows, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 40 clones (3.4 GB, 2026-12-07), 5 of them for `promised` papers; 30 of the repositories were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- Xplore strips the URLs from RAL abstracts from 2023 on, so most papers that release code have no repository URL here; the counts are a lower bound.
- `../RAL_2023.csv` is the same exports concatenated; the pipeline reads only `export*.csv`.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 30 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
- Since 2026-12-13: `fulltext_code.csv` lists the papers whose arXiv full text links their code (step 1d, code status `fulltext_code`; see the README section "Code links in the arXiv full text"); with them `repos/` holds 125 clones (9.4 GB). Docker and ROS matches of the new repositories were reviewed by hand (`curation.py`).
