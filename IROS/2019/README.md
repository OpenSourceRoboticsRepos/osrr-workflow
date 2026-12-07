# IROS 2019: papers with available source code

This folder finds the papers of the *2019 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2019: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
935 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2019_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): the
  Omnipush website pick changed to `yenchenlin/omnipush-video-prediction`, which is now
  cloned.

## Hand-reviewed corrections

All 35 matches, all website picks and the open-source mentions in the other abstracts were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 7 sentences):** "implementation" or "software" that
  doesn't mean released code ("partial implementation", "proof-of-concept
  implementation", "real data implementations", "implementation details", "hardware and
  software system demonstrates", "custom-made visualization software was developed") and
  the Timepix paper, which describes its software but doesn't say it is released.
- **Added (`OPEN_SOURCE_OWN`, 4 sentences):** the uavAP autopilot, C-FROST, the
  bathymetric-survey framework ("made publicly available together with the simulation
  environment") and the open-source micro-robot motion-capture system.
- **Website (`WEBSITE_FIX`):** two abstracts have GitHub URLs with `/` read as `l`
  (`https:llgithub.comlMoonBtvdltad-IROS2019`, `github.comlAnshanTJU/FILD`), mapped to
  `MoonBlvd/tad-IROS2019` and `AnshanTJU/FILD` (which now redirects to
  `anshan-XR-ROB/FILD`). The FlightGoggles site is down and maps to
  `mit-aera/FlightGoggles`. The INFER short link returns 403 and the CoSTAR page has no
  repository link.
- **Repository URLs:** every URL was checked with `git ls-remote` before cloning. One no
  longer exists: `icsl-Jeon/traj_gen_vis` (the account has `traj_gen` and
  `auto_chaser.io`, not treated as the same). The Omnipush page has two links labelled
  code; the pick is now `yenchenlin/omnipush-video-prediction`, since the other one
  (`FerranAlet/omnipush_baselines`) no longer exists.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** DEDUCE set to `data` (rosbag recordings);
  FlightGoggles set to ROS 1 (its README just says "ROS"; it holds catkin packages).

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 935 |
| Abstract mentions code availability | **32** (3.4%) |
| `available` | 29 |
| `promised` | 3 |
| `data_only` | 0 |

### Repositories for the 29 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 7 |
| Repository found on the project website (6 of the 8 websites checked) | 6 |
| No repository URL | 16 |
| **Cloned** | **12** (868 MB) |
| Repository not found | 1 |

### Docker (12 cloned repositories)

`readme_docker` is `yes` for 1 repository (`RobotX-NCTU/duckiepond-nctu`, with its own
Dockerfiles) and `no` for 11.

### ROS (12 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **3** (all ROS 1: FIESTA, FlightGoggles, duckiepond-nctu) |
| `data` | 1 (DEDUCE) |
| `no` | 8 |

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
| `available` papers with a link from a PDF | 8 (arXiv 3, IEEE PDF 5) |
| `available` papers with a link from the GitHub search | 6 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 0 |
| `page_code` papers (code only on the project page) | 3 (2 cloned) |
| `available` papers with a repository link now (all sources) | 27 of 29 |
| … cloned and inspected | 26 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 2 of 26 |
| … that need ROS (README) | 4 of 26 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| BeBOT: Bernstein Polynomial Toolkit for Trajectory … | available | `caslabuiowa/BeBOT` | GitHub search (checked by hand) | cloned |
| Data Flow ORB-SLAM for Real-time Performance on Embedded … | available | `xaldyz/dataflow-orbslam` | IEEE PDF (scan) | cloned |
| Eigen-Factors: Plane Estimation for Multi-Frame and … | available | `https://gitlab.com/gferrer/eigen-factors-iros2019` | IEEE PDF (scan) | cloned |
| INFER: INtermediate representations for FuturE pRediction | available | `talsperre/INFER` | GitHub search (checked by hand) | cloned |
| Improved Planetary Rover Inertial Navigation and Wheel … | available | `wvu-navLab/CLN` | arXiv (scan) | cloned |
| Inferring Distributions Over Depth from a Single Image | available | `gengshan-y/monodepth-uncertainty` | IEEE PDF (scan) | cloned |
| Multi Robot Route Planning (MRRP): Extended … | available | `tuw-robotics/tuw_multi_robot` | GitHub search (checked by hand) | cloned |
| Outlier-Robust State Estimation for Humanoid Robots | available | `mrsp/serow` | GitHub search (checked by hand) | cloned |
| Rapid Trajectory optimization Using C-FROST with … | available | `UMich-BipedLab/Cassie_CFROST` | arXiv (scan) | cloned |
| ReFusion: 3D Reconstruction in Dynamic Environments for … | available | `PRBonn/refusion` | arXiv (scan) | cloned |
| The CoSTAR Block Stacking Dataset: Learning with Workspace … | available | `jhu-lcsr/costar_plan` | GitHub search (checked by hand) | cloned |
| Towards Autonomous Industrial-Scale Bathymetric Surveying | available | `ignaciotb/bathymetric_slam` | GitHub search (checked by hand) | cloned |
| Towards an Open-Source Micro Robot Oceanarium: A Low-Cost, … | available | `danielduecker/ext_auv_localization` | IEEE PDF (scan) | cloned |
| Trajectory Estimation for Geo-Fencing Applications on … | available | `theilem/uavAP` | IEEE PDF (scan) | cloned |
| Forecasting Time-to-Collision from Monocular Video: … | page_code | `aashi7/NearCollision` | project page (checked by hand) | cloned |
| Sim-to-(Multi)-Real: Transfer of Low-Level Robust Control … | page_code | `amolchanov86/quad_sim2multireal` | project page (checked by hand) | cloned |
| Variable Impedance Control in End-Effector Space: An … | page_code | `StanfordVL/vices` | project page (checked by hand) | **not found** |
| EV-IMO: Motion Segmentation Dataset and Learning Pipeline … | promised | `better-flow/evimo` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2019_code_available.csv` | The 32 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (868 MB; not meant to be committed) |
