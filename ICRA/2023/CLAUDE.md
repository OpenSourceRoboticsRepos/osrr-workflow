# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

ICRA 2023 folder (1,347 papers, 5 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 158 clones (15 GB), 16 of them for `promised` papers.
- `repos/google-research__google-research` is a partial clone (top-level files plus `code_as_policies/`, blobs under 1 MB). `clone.sh` skips it because `.git` exists; if it is deleted, `clone.sh` would try a full clone of the whole monorepo, so redo the partial clone by hand (command in the README).
- Four repositories don't exist (`gmm_registration` on Bitbucket, `grasping_siamese_mask_rcnn`, `PORT`, `URAD-LA`).
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 10 papers, listed in the README section "Links found in arXiv versions and PDFs"; 9 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
