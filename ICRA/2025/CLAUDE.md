# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

ICRA 2025 folder (1,604 papers, 8 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data, `curation.py` and reports.

- `README.md` is also the full description of the method and every column, which the other conferences' READMEs refer to.
- `repos/` holds 381 clones (45.6 GB, 2026-12-07), 46 of them for `promised` papers.
- `ICRA_2025_system_requirements.csv` (+ `_summary.md`) and `ICRA_2025_research_areas.md` were made by hand, not by the pipeline. The system-requirements files predate the merged rules and still include `CURB-SG`, which is no longer one of this conference's repositories (see the README), and lack `RECON-NSE-Mitigation` and `arc-l/rvg`, added on 2026-11-27 and 2026-11-30, so their totals don't match the README. The research-areas report counts papers, which did not change.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 42 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
