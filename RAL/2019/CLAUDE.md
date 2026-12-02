# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

RA-L 2019 folder (IEEE Robotics and Automation Letters, 615 entries, 4 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`. `../RAL_2019.csv` is the same exports concatenated and is not read by the pipeline.

- `repos/` holds 6 clones (500 MB).
- `voxblox-plusplus` is set to ROS `yes`/`ROS1` by hand: its README names ROS only in URL-encoded CI badges, which the keyword match misses.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 5 papers, listed in the README section "Links found in arXiv versions and PDFs"; 5 repositories are `not_cloned` (linked and forked, not cloned, since 2026-12-01).
