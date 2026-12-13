# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2026 folder (IEEE Robotics and Automation Letters, 1,986 entries, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2026.csv` is the same exports concatenated and is not read by the pipeline.

- `repos/` holds 41 clones (3.3 GB, 2026-12-07), 6 of them for `promised` papers; 25 of the repositories were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- `WEBSITE_FIX` redirects the Yale tensegrity page to its control-software subpage; the repo is linked to its `rss25` branch but the clone holds the default branch.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 25 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
- Since 2026-12-13: `fulltext_code.csv` lists the papers whose arXiv full text links their code (step 1d, code status `fulltext_code`; see the README section "Code links in the arXiv full text"); with them `repos/` holds 179 clones (15 GB). Docker and ROS matches of the new repositories were reviewed by hand (`curation.py`).
