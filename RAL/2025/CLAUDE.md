# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2025 folder (IEEE Robotics and Automation Letters, 1,735 entries, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2025.csv` is the same exports concatenated and is not read by the pipeline.

- `repos/` holds 35 clones (3.1 GB, 2026-12-07), 6 of them for `promised` papers; 21 of the repositories (one not found) were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- RAL abstracts rarely link code, so only 40 papers match (plus 3 `page_code`); 4 of the 31 `available` ones still have no repository URL (2026-12-07), the others' links coming mostly from the papers' PDFs.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 22 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
- Since 2026-12-13: `fulltext_code.csv` lists the papers whose arXiv full text links their code (step 1d, code status `fulltext_code`; see the README section "Code links in the arXiv full text"); with them `repos/` holds 196 clones (21 GB). Docker and ROS matches of the new repositories were reviewed by hand (`curation.py`).
