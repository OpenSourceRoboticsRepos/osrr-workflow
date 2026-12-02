# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2026 folder (1,592 papers, 7 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 160 clones (21 GB), 15 of them for `promised` papers; `paolo-magliano__directional_atacom` was added by the 2026-11-27 rule revision. The first clone run was interrupted by a system restart; interrupted clones were removed and rerun.
- `seouchoikr__AutomateOptics` is a partial clone (`--filter=blob:limit=1m --sparse`, without its 2 GB of GIFs and videos): full clones kept failing on a dropped connection, and the repo has no code. `clone.sh` treats it as `exists`, so don't delete it unless you want to clone it in full.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 29 papers, listed in the README section "Links found in arXiv versions and PDFs"; 28 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
