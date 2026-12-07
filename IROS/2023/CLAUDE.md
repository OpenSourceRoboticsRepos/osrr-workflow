# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

IROS 2023 folder (1,199 papers, 3 export files). The pipeline, commands and rules are described in `../../CLAUDE.md` and `../../pipeline/README.md`; this folder holds only data and `curation.py`.

- `repos/` holds 151 clones (12.0 GB, 2026-12-07), 15 of them for `promised` papers. The 2026-11-27 rule revision added SPONGE (`trannguyenle95/sponge`, from a `.fi` website) and switched FogROS2-SGC to the main repository `data-capsule/fogros2-sgc`.
- The autonomous-racing paper only links the `droneslab` organization (`invalid_url`). Three repositories don't exist (`VIW-Fusion`, `RGBD-FGN`, `uwsnet`).
- `arena-rosnav` has 26 ROS packages but its README only links to external docs, so `readme_ros` is `no`.
- Links found in the papers' PDFs (IEEE PDFs or arXiv versions): 20 papers, listed in the README section "Links found in arXiv versions and PDFs"; all are cloned (2026-12-07).
