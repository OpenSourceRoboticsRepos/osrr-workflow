# IROS 2020: papers with available source code

This folder finds the papers of the *2020 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2020: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 3 files,
1,129 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2020_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "We
  plan to make the implementation open" is now `promised`, the differentiable-filter website
  pick is now the paper's code, and the drone-patrolling `URL_FIX` was dropped because the
  new website pick is right by itself.

## Hand-reviewed corrections

All 48 matches, all website picks and the open-source mentions in the other abstracts were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 sentences):** "feedback about implementation" and
  "implementation issues".
- **Added (`OPEN_SOURCE_OWN`, 8 sentences):** LAVAPilot, robo-gym, BARK, PDRA, a soft-tissue
  simulation environment, the UWB localization methods, the VCU-RVI benchmark's algorithms
  and tools, and the differentiable-filter paper (the website pick is the paper's code,
  `brentyi/multimodalfilter`; `stanford-iprl-lab/torchfilter` is the library it uses).
- **Website (`WEBSITE_FIX`):** the AB3DMOT page is down and maps to
  `xinshuoweng/AB3DMOT`. The MLOD page is a 404.
- **Repository URLs:** every URL was checked with `git ls-remote`; all exist. The
  drone-patrolling page has two "Code" links; step 2 now picks the paper's network,
  `UeFan/Drone_Patrolling_UAVPatrolNet`, instead of the auto-labeling tool, so no
  `URL_FIX` is needed.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** dxslam and AB3DMOT set to `no` (their ROS
  versions are separate repositories); vilib and SBPL-Cruz/perception set to `optional`
  (a ROS node or robot interface on top of code that runs without ROS); JRMOT_ROS and
  perception set to ROS 1 (catkin packages; the READMEs just say "ROS").
- **IEEE PDF links (2026-12-07, `ROS_MANUAL`):** `CenekAlbl/mvus` set to `no` for ROS: the README's "kinetic energy" (a regularization) matched ROS Kinetic.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,129 |
| Abstract mentions code availability | **54** (4.8%) |
| `available` | 48 |
| `promised` | 6 |
| `data_only` | 0 |

### Repositories for the 48 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 19 |
| Repository found on the project website (10 of the 11 websites checked) | 10 |
| No repository URL | 19 |
| **Cloned** | **29** (3.1 GB) |
| Repository not found | 0 |

### Docker (29 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **2** (`ros-planning/navigation2`, `SBPL-Cruz/perception`, both with their own Docker files) |
| `no` | 26 |
| `no_readme` | 1 (`CMangette/Fast-dRRT`) |

One more repository has its own Dockerfile that the README doesn't mention
(`meyerjo/MultiModalContrastiveLearning`), so 3 repos (10%) come with Docker files.

### ROS (29 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **4**: ROS 1 in 3 (PolygonMeshVirtualFixture, lidar_IMU_calib, JRMOT_ROS), ROS 2 in 1 (navigation2) |
| `optional` | 2 (vilib, SBPL-Cruz/perception; both ROS 1) |
| `no` | 22 |
| `no_readme` | 1 |

`uwsbel/publications-data` holds 2 `package.xml` files in a later project's folder and
doesn't mention ROS.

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
| `available` papers with a link from a PDF | 13 (arXiv 5, IEEE PDF 8) |
| `available` papers with a link from the GitHub search | 4 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 3 |
| `page_code` papers (code only on the project page) | 5 (5 cloned) |
| `available` papers with a repository link now (all sources) | 46 of 48 |
| … cloned and inspected | 46 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 2 of 46 |
| … that need ROS (README) | 8 of 46 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| AutoLay: Benchmarking amodal layout estimation for … | available | `manila95/AutoLay` | GitHub search (checked by hand) | cloned |
| BARK: Open Behavior Benchmarking in Multi-Agent Environments | available | `bark-simulator/bark` | GitHub search (checked by hand) | cloned |
| Crop Height and Plot Estimation for Phenotyping from … | available | `hsd1121/PointCloudProcessing` | arXiv (scan) | cloned |
| DR-SPAAM: A Spatial-Attention and Auto-regressive Model … | available | `RWTHVision/2D_lidar_person_detection` | GitHub search (checked by hand) | cloned |
| DeepURL: Deep Pose Estimation Framework for Underwater … | available | `joshi-bharat/deep_underwater_localization` | arXiv (scan) | cloned |
| End-to-end Autonomous Driving Perception with Sequential … | available | `cjy1992/detect-loc-map` | IEEE PDF (scan) | cloned |
| HouseExpo: A Large-scale 2D Indoor Layout Dataset for … | available | `TeaganLi/HouseExpo` | arXiv (scan) | cloned |
| LAVAPilot: Lightweight UAV Trajectory Planner with … | available | `AdelaideAuto-IDLab/TrackerBots` | IEEE PDF (scan) | cloned |
| ROSflight: A Lean Open-Source Research Autopilot | available | `rosflight/rosflight` | IEEE PDF (scan) | cloned |
| Reconstruction of 3D flight trajectories from ad-hoc … | available | `CenekAlbl/mvus` | IEEE PDF (scan) | cloned |
| Robust Ego and Object 6-DoF Motion Estimation and Tracking | available | `halajun/multimot_track` | IEEE PDF (scan) | cloned |
| Soft Tissue Simulation Environment to Learn Manipulation … | available | `https://gitlab.com/altairLab/unityflexml` | IEEE PDF (scan) | cloned |
| The Pluggable Distributed Resource Allocator (PDRA): a … | available | `nasa/mosaic` | arXiv (scan) | cloned |
| The VCU-RVI Benchmark: Evaluating Visual Inertial Odometry … | available | `rising-turtle/VCU_RVI_Benchmark` | IEEE PDF (scan) | cloned |
| Traffic Control Gesture Recognition for Autonomous Vehicles | available | `againerju/tcg_recognition` | IEEE PDF (scan) | cloned |
| UWB-based System for UAV Localization in GNSS-Denied … | available | `TIERS/uwb-drone-dataset` | GitHub search (checked by hand) | cloned |
| robo-gym – An Open Source Toolkit for Distributed Deep … | available | `jr-robotics/robo-gym` | arXiv (by hand) | cloned |
| Cloth Region Segmentation for Robust Grasp Selection | page_code | `thomasweng15/cloth-segmentation` | project page (checked by hand) | cloned |
| Deep Imitation Learning of Sequential Fabric Smoothing … | page_code | `DanielTakeshi/gym-cloth` | project page (checked by hand) | cloned |
| EU Long-term Dataset with Multiple Sensors for Autonomous … | page_code | `epan-utbm/utbm_robocar_dataset` | project page (checked by hand) | cloned |
| TartanAir: A Dataset to Push the Limits of Visual SLAM | page_code | `castacks/tartanair_tools` | project page (checked by hand) | cloned |
| X-Ray: Mechanical Search for an Occluded Object by … | page_code | `BerkeleyAutomation/xray` | project page (checked by hand) | cloned |
| A decentralized framework for simultaneous calibration, … | promised | `hku-mars/lidar_car_platfrom` | arXiv (scan) | cloned |
| CLOCs: Camera-LiDAR Object Candidates Fusion for 3D Object … | promised | `pangsu0613/CLOCs` | GitHub search (checked by hand) | cloned |
| Design and Experiments with LoCO AUV: A Low Cost … | promised | `LoCO-AUV/loco_config` | GitHub search (checked by hand) | cloned |
| UAV-AdNet: Unsupervised Anomaly Detection using Deep … | promised | `bozcani/UAV-AdNet` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2020_code_available.csv` | The 54 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (3.1 GB; not meant to be committed) |
