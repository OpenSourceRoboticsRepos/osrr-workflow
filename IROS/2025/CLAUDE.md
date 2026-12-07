# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2025 folder (1,992 papers, 11 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 408 clones (55.0 GB, 2026-12-07), 59 of them for `promised` papers. The 2026-11-27 rule revision added HGDiffuser (`red0orange/handgrasp_ws`) and switched the sim-and-real cotraining paper to `sim-and-real-cotraining/diffusion-policy`. `ruyingdong__Real2Sim-Study` took about an hour to clone, close to `clone.sh`'s 1-hour timeout.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 40 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
