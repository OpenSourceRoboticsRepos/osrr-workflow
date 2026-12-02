# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

ICRA 2026 folder (1,882 papers, 10 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 263 clones (19 GB), 20 of them for `promised` papers; `telesurgery-qos-analysis` was found in the paper's PDF (`pdf_links.csv`, PDF in `pdfs/`). The first clone run was interrupted by a system restart; interrupted clones were removed and rerun, so every clone is complete.
- The Stereo-Inertial-Poser paper uses `jxyjxyw/Stereo-Inertial-Poser`, not the IMU firmware repository (`rfmarkit-esp-node`) that its website lists first; the website step now picks it without a `URL_FIX` entry.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 32 papers, listed in the README section "Links found in arXiv versions and PDFs"; 30 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
