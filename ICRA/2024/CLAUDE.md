# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

ICRA 2024 folder (1,766 papers, 9 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 177 clones (12 GB), 19 of them for `promised` papers.
- Open questions from the review: `leggedrobotics/rsl_rl` is linked to its `algorithms` branch but the clone holds the default branch; `ORB_SLAM2_Distribution` and `MJ-Kor/OP-GCN` are missing, and similarly named repos (`ORB_SLAM2_Deterministic`, `alsgur0720/OP-gcn`) were not treated as the same.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 27 papers, listed in the README section "Links found in arXiv versions and PDFs"; 26 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
