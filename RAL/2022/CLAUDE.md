# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RA-L 2022 folder (IEEE Robotics and Automation Letters vol. 7; 1,627 entries, 4 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2022.csv` is the same exports in one file and is not read by the pipeline.

- `repos/` holds 100 clones (9.5 GB, 2026-12-07), 8 of them for `promised` papers.
- `ai4ce/DeepGPS` doesn't exist. The VMC website's only GitHub link is its template credit (`alshedivat/al-folio`), ignored by the generic website-theme rule.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 34 papers (35 before `camUrban/PteraSoftware` was dropped on 2026-12-14; its clone stays in `repos/`), listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
