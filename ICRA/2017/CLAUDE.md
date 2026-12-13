# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

ICRA 2017 folder (803 papers, 1 export file). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 29 clones (2.9 GB, 2026-12-08): 9 found by the pipeline and 20 cloned by the Replication project for the papers of *Try to Start It!* (RA-L 2019), added as `paper_code` (step 1c, `paper_code.csv`; README section "Code known from an earlier study"). On 2026-12-13, 7 more (3.1 GB in all): the `fulltext_code` papers found by an IEEE Xplore full-text search for "github" (step 1d, `fulltext_code.csv`, source `ieee_fulltext`/`arxiv_fulltext`; README section "Code links in the full text").
- Abstracts of this period contain no repository links; code is found only through linked project websites, so counts are a lower bound.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 3 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
