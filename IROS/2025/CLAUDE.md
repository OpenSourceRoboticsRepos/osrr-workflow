# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2025 folder (1,992 papers, 11 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 290 clones (41 GB), 43 of them for `promised` papers. The 2026-11-27 rule revision added HGDiffuser (`red0orange/handgrasp_ws`) and switched the sim-and-real cotraining paper to `sim-and-real-cotraining/diffusion-policy`. `ruyingdong__Real2Sim-Study` took about an hour to clone, close to `clone.sh`'s 1-hour timeout.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 29 papers, listed in the README section "Links found in arXiv versions and PDFs"; 29 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
