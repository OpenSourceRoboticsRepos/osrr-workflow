# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2019 folder (935 papers, 1 export file). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 29 clones (4.5 GB, 2026-12-07), 1 of them for `promised` papers. The 2026-11-27 rule revision changed the Omnipush pick to `yenchenlin/omnipush-video-prediction` (the old pick no longer exists).
- `WEBSITE_FIX` maps the keys `https://llgithub.com` and `https://github.com` to two repositories whose URLs were garbled in the abstract (`/` read as `l`). They are the website URLs step 2 extracts from those abstracts.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 9 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
