# RAL 2019: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
2019 volume, whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2019:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
615 entries, no duplicate DOIs). `../RAL_2019.csv` holds the same exports
concatenated and is not read by the pipeline.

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

Each step adds columns to `RAL_2019_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
They were applied unchanged.

## Hand-reviewed corrections

All matches, all open-source and "publicly available" mentions in unmatched abstracts, and
all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 papers):** "Try to Start It!", which reviews the code
  published with ICRA 2017 papers (other people's code), and "real-time implementation" of
  a controller.
- **Added (`OPEN_SOURCE_OWN`, 5 sentences):** the dVRK dynamic model identification
  package, RAFCON (the authors' own task framework), a unified motion-based calibration
  framework, ConFusion, and MAVNet ("Our algorithm and datasets are made publicly
  available").
- **Website picks:** one website (`berkeleyautomation.github.io/fcgqcnn`), which links the
  project's own repository.
- **Repository URLs:** all 6 URLs were checked with `git ls-remote`.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** `voxblox-plusplus` set to `yes` / ROS 1. Its README
  names ROS Kinetic and Melodic only in URL-encoded CI badges (`%20ROS%20kinetic`), which
  the keyword match misses, and sends installation to the wiki; the repository is a catkin
  workspace with a `.rosinstall` file and 2 ROS packages.
- **IEEE PDF links (2026-12-07, `ROS_MANUAL`):** `DLR-RM/RAFCON` set to `optional` for ROS: the README only links a tutorial for using it with ROS 2.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 615 |
| Abstract mentions code availability | **23** (3.7%) |
| `available` | 22 |
| `promised` | 1 |
| `data_only` | 0 |

### Repositories for the 22 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 5 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| No repository URL (no link at all, or the website has none) | 16 |
| **Cloned** | **6** (500 MB) |
| Repository not found | 0 |
| Invalid URL | 0 |

One paper is `promised` (VIMO, "will be made available open-source"). One abstract says only
"Codes are uploaded and maintained at Xiao-Yun Zhou's Github", without a URL.

### Docker (6 cloned)

| `readme_docker` | Repos |
|---|---|
| `yes` | **1** (`MRLoghmani/rcfusion`, optional, with its own `Dockerfile`) |
| `no` | 5 |

### ROS (6 cloned)

| `readme_ros` | Repos |
|---|---|
| `yes` | **2** (`HKUST-Aerial-Robotics/Fast-Planner`: Melodic/Noetic; `ethz-asl/voxblox-plusplus`, set by hand), both ROS 1 |
| `no` | 4 |

### pixi

No repository uses or mentions pixi.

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
| `available` papers with a link from a PDF | 7 (arXiv 5, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 4 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 1 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 17 of 22 |
| … cloned and inspected | 17 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 2 of 17 |
| … that need ROS (README) | 3 of 17 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Convex Optimization-Based Dynamic Model Identification … | available | `WPI-AIM/dvrk_dynamics_identification` | GitHub search (checked by hand) | cloned |
| A Reliable Gravity Compensation Control Strategy for dVRK … | available | `CUHK-BRME/dvrk_gravity_comp_icra_ws` | IEEE PDF (scan) | cloned |
| AgriColMap: Aerial-Ground Collaborative 3D Mapping for … | available | `cirpote/AgriColMap` | GitHub search (checked by hand) | cloned |
| Automatic Multi-Sensor Extrinsic Calibration For Mobile … | available | `dzunigan/robot_autocalibration` | arXiv (by hand) | cloned |
| Autonomous Parallelization of Resource-Aware Robotic Task … | available | `DLR-RM/RAFCON` | IEEE PDF (scan) | cloned |
| Collaborative Visual SLAM Using Compressed Feature Exchange | available | `d-vo/collab_orb_slam2` | GitHub search (checked by hand) | cloned |
| ConFusion: Sensor Fusion for Complex Robotic Systems Using … | available | `https://bitbucket.org/tsandy/confusion` | arXiv (scan) | cloned |
| MAVNet: An Effective Semantic Segmentation Micro-Network … | available | `tynguyen/MAVNet` | arXiv (scan) | cloned |
| Multi-Process Fusion: Visual Place Recognition Using … | available | `StephenHausler/Multi-Process-Fusion` | arXiv (scan) | cloned |
| Safe Trajectory Generation for Complex Urban Environments … | available | `HKUST-Aerial-Robotics/spatiotemporal_semantic_corridor` | arXiv (scan) | cloned |
| WSRender: A Workspace Analysis and Visualization Toolbox … | available | `HamlynRobotics/WSRender_V0.0` | GitHub search (checked by hand) | cloned |
| VIMO: Simultaneous Visual Inertial Model-Based Odometry … | promised | `uzh-rpg/vimo` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2019_code_available.csv` | The 23 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (500 MB; not meant to be committed) |
