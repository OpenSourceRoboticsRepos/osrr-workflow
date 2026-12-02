# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2022 folder (1,220 papers, 4 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 89 clones (9.5 GB), 2 of them for `promised` papers.
- Three repositories don't exist (`OdomBeyondVision`, `Model-Based-MARL`, `PGV-CL`).
- Since the 2026-11-27 rule revision, step 2 picks right for Cloudfolding, HPD and Transporters with Visual Foresight, and reads `evops.netlify.app` in full; their `URL_FIX`/`WEBSITE_FIX` entries were removed. The tilt-rotor VTOL paper's only link was the website theme (now ignored), so it has no repository URL.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 4 papers, listed in the README section "Links found in arXiv versions and PDFs"; 4 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
