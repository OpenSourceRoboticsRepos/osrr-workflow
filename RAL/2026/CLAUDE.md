# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2026 folder (IEEE Robotics and Automation Letters, 1,986 entries, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2026.csv` is the same exports concatenated and is not read by the pipeline.

- `repos/` holds 32 clones (2.6 GB), 4 of them for `promised` papers; 20 of the repositories were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- `WEBSITE_FIX` redirects the Yale tensegrity page to its control-software subpage; the repo is linked to its `rss25` branch but the clone holds the default branch.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 24 papers, listed in the README section "Links found in arXiv versions and PDFs"; 4 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
