# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RAL 2025 folder (IEEE Robotics and Automation Letters, 1,735 entries, 12 export files, one per issue). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2025.csv` is the same exports concatenated and is not read by the pipeline.

- `repos/` holds 29 clones (2.3 GB), 4 of them for `promised` papers; 21 of the repositories (one not found) were found in the papers' PDFs (`pdf_links.csv`, `pdfs/`).
- RAL abstracts rarely link code, so only 40 papers match and 22 of the 31 `available` ones have no repository URL.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 21 papers, listed in the README section "Links found in arXiv versions and PDFs"; all were cloned before cloning stopped on 2026-12-01.
