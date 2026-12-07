# IROS 2021: papers with available source code

This folder finds the papers of the *2021 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2021: the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 2 files,
1,042 papers, no duplicate DOIs).

## Steps

The scripts are shared by all conference folders and live in `../../pipeline/` (see
`../../pipeline/README.md` for the generic rules). This folder's hand-reviewed lists are in
`curation.py`. Run the steps from this folder, in this order:

```bash
python3 ../../pipeline/filter_code_available.py   # 1.  filter the abstracts
python3 ../../pipeline/find_repos_on_websites.py  # 2.  look for repositories on the project websites
python3 ../../pipeline/list_repos.py              # 3a. write repos/urls.txt
../../pipeline/clone.sh                           # 3b. clone the repositories
python3 ../../pipeline/add_clone_status.py        # 4.  record which repositories were cloned
python3 ../../pipeline/check_docker.py            # 5.  Docker usage
python3 ../../pipeline/check_ros.py               # 6.  ROS usage
python3 ../../pipeline/check_pixi.py              # 7.  pixi usage
```

Each step adds columns to `IROS_2021_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): no result
  changed. The generic rules now catch "avaliable" and "Code: https://...", so those two
  `OPEN_SOURCE_OWN` entries were removed, and one more website (a `.cn` page) is now checked
  but can't be read.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 4 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 11 substrings):** other people's software or code (HARK,
  "algorithms whose codes are publicly available", "a small number of openly available
  implementations"), a "style code" (a latent vector), "software tools" in the motivation,
  a paper outline, and five descriptions of an implementation that is not a release.
- **Added (`OPEN_SOURCE_OWN`, 12 sentences):** papers that call their own software
  open-source or available: Robofleet, HOPPY, Kalibrot, iGibson 1.0, a fiducial-based
  system, "fastest open-sourced SLAM systems", open-source firmware, a benchmarking tool, a
  ROS implementation "publicly available", an open-sourced benchmark environment and an
  open-sourced algorithm and "available via open source release".
- **Website picks:** all 7 picks are the papers' own repositories. The other 4 websites
  have no repository link (LAX-RAY) or could not be read (SMART rain: timeout; SymCoDrive
  and the 6D pose estimation page: SSL error).
- **Repository URLs:** every URL was checked with `git ls-remote`; no correction was
  needed. `DLR-RM/granit` doesn't exist.
- **Docker and ROS (`ROS_MANUAL`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,042 |
| Abstract mentions code availability | **73** (7.0%) |
| `available` | 67 |
| `promised` | 4 |
| `data_only` | 2 |

### Repositories for the 67 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 34 |
| Repository found on the project website (7 of the 11 websites checked) | 7 |
| No repository URL (no link at all, or the website has none) | 26 |
| **Cloned** | **40** (5.1 GB) |
| Repository not found | 1 (`DLR-RM/granit`) |
| Invalid URL | 0 |

### Docker (40 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **1** (3%): `BundleTrack`, with images on Docker Hub and run scripts |
| `no` | 39 |

- `BundleTrack`'s only Dockerfile is in the bundled `lf-net-release/`, so `own_docker` is
  `False`.
- **1 more repo has its own Docker files that the README doesn't mention:** `iGibson`.

### ROS (40 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **1** (3%): `clins`, ROS 1 |
| `data` | 1 |
| `no` | 38 |

- **`data`:** `pyLiDAR-SLAM` reads individual rosbags without a ROS installation.
- **ROS packages the README doesn't mention:** `iGibson` has 3 `package.xml` files (its
  ROS integration examples).

### pixi

No repository uses or mentions pixi.

### Repositories of the 4 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 2 |
| **Cloned** | **2** (80 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- None uses Docker or ROS.
- No repository uses or mentions pixi.

## Repositories found in PDFs, by GitHub search and on project pages (2026-12-01)

IEEE Xplore abstracts often give no link, so the PDFs of the papers without one were scanned
(`pipeline/scan_pdfs.py`): IEEE PDFs downloaded by hand and the arXiv versions downloaded by
`pipeline/find_arxiv.py`. Every pick was checked by hand (the reason for each is in
`pdf_links.csv`). These repositories were first only linked and forked (2026-12-01), then cloned and
inspected on 2026-12-02, with every Docker and ROS match reviewed by hand (overrides in
`curation.py`); the tables above were written before these links were added, and the totals below
include them. Links from the GitHub search (`pipeline/find_github.py`, list in `search_links.csv`)
are **not given by the paper**: the repository has the paper's title in its README or description
and is tied to an author, and each was checked by hand; they are counted apart from the authors' own
links. Papers with code status `page_code` (since 2026-12-02) say nothing about code in their
abstract but link a project page that links the paper's own repository
(`pipeline/find_page_code.py`, checked by hand, list in `page_code.csv`); they are counted apart
from the papers whose abstract mentions code.

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 11 (arXiv 6, IEEE PDF 5) |
| `available` papers with a link from the GitHub search | 9 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 0 |
| `page_code` papers (code only on the project page) | 2 (2 cloned) |
| `available` papers with a repository link now (all sources) | 61 of 67 |
| … cloned and inspected | 60 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 2 of 60 |
| … that need ROS (README) | 10 of 60 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Low-Cost Modular System of Customizable, Versatile, and … | available | `TAMS-Group/tams_tactile_sensor_array` | IEEE PDF (scan) | cloned |
| A Wearable, Open-Source, Lightweight Forcemyography … | available | `newdexterity/FMGinterface` | GitHub search (checked by hand) | cloned |
| Active Perception for Ambiguous Objects Classification | available | `safoex/aoc` | IEEE PDF (scan) | cloned |
| An Open-Source, Fiducial-Based, Underwater Stereo … | available | `CASIA-RoboticFish/FBUS-EKF` | GitHub search (checked by hand) | cloned |
| Coxgraph: Multi-Robot Collaborative, Globally Consistent, … | available | `zju3dv/coxgraph` | GitHub search (checked by hand) | cloned |
| DLL: Direct LIDAR Localization. A map-based localization … | available | `robotics-upo/dll` | arXiv (by hand) | cloned |
| DSVP: Dual-Stage Viewpoint Planner for Rapid Exploration … | available | `HongbiaoZ/dsv_planner` | GitHub search (checked by hand) | cloned |
| Embedded Stochastic Field Exploration with Micro Diving … | available | `danielduecker/CBTS-GMRF` | IEEE PDF (scan) | cloned |
| F-LOAM : Fast LiDAR Odometry and Mapping | available | `wh200720041/floam` | GitHub search (checked by hand) | cloned |
| FIDNet: LiDAR Point Cloud Semantic Segmentation with Fully … | available | `placeforyiming/IROS21-FIDNet-SemanticKITTI` | arXiv (by hand) | cloned |
| HOPPY: An Open-source Kit for Education with Dynamic … | available | `robodesignlab/hoppy-project` | arXiv (scan) | cloned |
| Kalibrot: A Simple-To-Use Matlab Package for Robot … | available | `cursi36/Kalibrot` | GitHub search (checked by hand) | cloned |
| Learn to Differ: Sim2Real Small Defection Segmentation … | available | `jessychen1016/SSDS` | arXiv (scan) | cloned |
| Lvio-Fusion: A Self-adaptive Multi-sensor Fusion SLAM … | available | `jypjypjypjyp/lvio_fusion` | GitHub search (checked by hand) | cloned |
| RP-VIO: Robust Plane-based Visual-Inertial Odometry for … | available | `karnikram/rp-vio` | GitHub search (checked by hand) | cloned |
| RTVS: A Lightweight Differentiable MPC Framework for … | available | `BonJovi1/RTVS` | GitHub search (checked by hand) | cloned |
| Robofleet: Open Source Communication and Management for … | available | `ut-amrl/robofleet` | arXiv (scan) | cloned |
| Robust Pose Estimation Based on Normalized Information … | available | `arpg/NID-Pose-Estimation` | IEEE PDF (scan) | cloned |
| Scalable Distributed Planning for Multi-Robot, … | available | `mcorah/MultiAgentSensing` | arXiv (scan) | cloned |
| Visibility-aware Trajectory Optimization with Application … | available | `ZJU-FAST-Lab/visPlanner` | IEEE PDF (scan) | cloned |
| ChangeSim: Towards End-to-End Online Scene Change … | page_code | `SAMMiCA/ChangeSim` | project page (checked by hand) | cloned |
| ROBI: A Multi-View Dataset for Reflective Objects in … | page_code | `junyang224/ROBI_Toolkit` | project page (checked by hand) | cloned |
| FAST-Dynamic-Vision: Detection and Tracking Dynamic … | promised | `ZJU-FAST-Lab/FAST-Dynamic-Vision` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2021_code_available.csv` | The 73 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (5.1 GB in all, 2 of them for `promised` papers; not meant to be committed) |
