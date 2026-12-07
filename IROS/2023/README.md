# IROS 2023: papers with available source code

This folder finds the papers of the *2023 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2023: the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 3 files,
1,199 papers, no duplicate DOIs; 4 have no abstract).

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

Each step adds columns to `IROS_2023_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): the
  SPONGE website (`.fi`, cut short before) now gives `trannguyenle95/sponge`, and the
  FogROS2-SGC pick is now the main repository `data-capsule/fogros2-sgc` instead of
  `fogros2-sgc-lite`.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 19 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 substrings):** other people's code ("readily available
  SLAM and path planning solutions", "previous implementations") and an implementation on
  a commercial platform.
- **Added (`OPEN_SOURCE_OWN`, 14 sentences):** papers that call their own software
  open-source or available: a Julia library, a model-generation library, a simulation
  framework for electroactive sheets, a simulation benchmark "that will be made publicly
  available" (`promised`), a gripper platform, two virtual-reality testbeds, T-Top, a
  library, a tag-family generator, a robot simulation model, packaged methods and metrics,
  "which is published as open source", and "Find code and videos at" (no availability
  word).
- **Websites (`WEBSITE_FIX`):** two website URLs garbled by PDF extraction were corrected
  (`qithub.com/dianveHuanq` → `github.com/dianyeHuang`, `ObjectlnHand` → `ObjectInHand`).
- **Website picks:** all 19 picks are the papers' own repositories; for FogROS2-SGC the
  pick is the main repository (`data-capsule/fogros2-sgc`), not `fogros2-sgc-lite`, which
  the page also links. The other 4 websites
  have no repository link (Robust Sim-to-Real, Structure from Action, Object Goal
  Navigation with Recursive Implicit Maps) or are gone (RAMP: 404).
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote`. Five were
  garbled by PDF extraction: `Trajectory_` → `Trajectory_Tracking_via_MCAN` (a space in the
  URL), `PaneIPose` → `PanelPose`, `dami23IWREG.sar_KD` → `dami23/WREG_Self_KD`,
  `AlexSunNiklReDC` → `AlexSunNik/ReDC` and `lixiaoyu20001P0Iy-MOT` →
  `lixiaoyu2000/Poly-MOT`. The organization URL `Arena-Rosnav` was set to
  `Arena-Rosnav/arena-rosnav`, as in IROS 2025. Three don't exist:
  `chunxiaoqiao/VIW-Fusion`, `SamsungLabs/RGBD-FGN` and `Imran220S/uwsnet`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,199 |
| Abstract mentions code availability | **160** (13.3%) |
| `available` | 136 |
| `promised` | 19 |
| `data_only` | 5 |

### Repositories for the 136 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 87 |
| Repository found on the project website (19 of the 23 websites checked) | 19 |
| No repository URL (no link at all, or the website has none) | 30 |
| **Cloned** | **102** (7.9 GB) |
| Repository not found | 3 |
| Invalid URL | 1 (`https://github.com/droneslab/`, an organization, for the autonomous-racing paper) |

7 repositories failed on the first run with dropped connections or were never reached
because the run was interrupted; all were cloned on a second attempt.

### Docker (102 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **10** (10%) |
| `dependency` | 2 |
| `no` | 90 |

- **7 of the 10 include their own Dockerfile.** `qdp_srl`'s Dockerfile is "provided for
  reference only": its CUDA 9.2 base image doesn't run on current GPUs. The other 3:
  `SwinDePose` uses an image on Docker Hub (its only Dockerfile belongs to the bundled
  mmsegmentation), `yolov5_adversarial` (a YOLOv5 fork) gives its Docker steps in
  `adv_patch_gen/README.md` next to its own `adv_patch_gen/Dockerfile`, and `learn_placing`
  recommends an Ubuntu 18.04 Docker image without providing one.
- **`dependency`:** `async-mahrl` (only a link to `ai2thor-docker`, to run the simulator
  headless) and `evolin` (the evaluated algorithms are Docker-packed in a separate
  repository).
- **3 more repos have their own Docker files that the README doesn't mention:**
  `LIO-PPF`, `yac` and `arena-rosnav`. `chinese-chess-robot` contains Docker files of
  bundled code only. Counting the 3, 13 repos (13%) come with Docker support.

### ROS (102 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **16** (16%) |
| `optional` | 3 |
| `data` | 2 |
| `no` | 81 |

- **Version of the 16:** ROS 1 in 13, ROS 2 in 1 (`fogros2-sgc`), both in 1
  (`vdbblox`), not stated in 1 (`pbal`, whose README describes its ROS nodes without a
  distribution).
- **`optional`:** `qdp_srl` (a ROS node only for the real Franka robot), `SwinDePose`
  ("To infer pose for ROS manipulation system") and `RobPMEPASNN` (ROS bridge scripts next
  to the algorithms).
- **`data`:** `ObjectInHand-Dataset` (a dataset saved as rosbags) and `MonoLaneMapping` (a
  `rosbag/` folder of recordings).
- **Set to `no` by hand:** `rl-icub-dexterous-manipulation` (only
  `pip install catkin_pkg`) and `detectron-realsense` (uses imagezmq; its ROS 2 version
  moved to the RAPTOR codebase).
- **ROS packages the README doesn't mention:** `arena-rosnav` has 26 `package.xml` files
  (its README only links to the installation docs) and `rvwo` has 1.

### pixi

No repository uses or mentions pixi.

### Repositories of the 19 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 11 |
| **Cloned** | **11** (159 MB) |
| of which hold no code yet (only a README, licence or images) | 2 |

- **No code yet:** `LouisSF/MDT3D`, `Chen-z-s/Un-OmniMVS`.
- **ROS in the README (1):** `connorlee77/uav-thermal-water-segmentation` (ROS 1).
- **ROS packages the README doesn't mention:** `ThirgoodC/RaSpectLoc` (12).
- No repository uses or mentions pixi.
- `arc-1/mort` → `arc-l/mort` (`URL_FIX`: 'l' read as '1').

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
| `available` papers with a link from a PDF | 18 (arXiv 10, IEEE PDF 8) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 2 / 2 |
| `page_code` papers (code only on the project page) | 12 (12 cloned) |
| `available` papers with a repository link now (all sources) | 129 of 136 |
| … cloned and inspected | 124 |
| … linked, not cloned | 0 |
| … repository not found | 4 |
| Cloned `available` repositories with Docker in the README | 12 of 124 |
| … that need ROS (README) | 24 of 124 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Small Form Factor Aerial Research Vehicle for … | available | `jhu-asco/aerial_autonomy` | IEEE PDF (scan) | cloned |
| AcTag: Opti-Acoustic Fiducial Markers for Underwater … | available | `https://bitbucket.org/frostlab/actag` | IEEE PDF (scan) | cloned |
| AirVO: An Illumination-Robust Point-Line Visual Odometry | available | `sair-lab/AirVO` | arXiv (scan) | cloned |
| Autonomous Power Line Inspection with Drones via … | available | `uzh-rpg/pampc_for_power_line` | IEEE PDF (scan) | cloned |
| CAT-RRT: Motion Planning that Admits Contact One Link at a … | available | `HIRO-group/cat-rrt` | GitHub search (checked by hand) | cloned |
| Combinatorial Disjunctive Constraints for Obstacle … | available | `raulgarcia66/ClutteredEnvPathOpt.jl` | IEEE PDF (scan) | cloned |
| Constructing Metric-Semantic Maps Using Floor Plan Priors … | available | `PRBonn/SIMP` | arXiv (scan) | cloned |
| FATROP: A Fast Constrained Optimal Control Problem Solver … | available | `meco-group/fatrop` | arXiv (scan) | cloned |
| Fully Proprioceptive Slip-Velocity-Aware State Estimation … | available | `UMich-CURLY/slip_detection_DOB` | arXiv (scan) | cloned |
| Fusing Visual Appearance and Geometry for Multi-Modality … | available | `DLR-RM/3DObjectTracking` | GitHub search (checked by hand) | cloned |
| IF-Based Trajectory Planning and Cooperative Control for … | available | `CaoDong-street/IF-ROS` | IEEE PDF (scan) | cloned |
| Improving Surgical Situational Awareness with Signed … | available | `hisashiishida/SDF_based_assistance` | arXiv (scan) | cloned |
| Long-Range UAV Thermal Geo-Localization with Satellite … | available | `arplaboratory/satellite-thermal-geo-localization` | arXiv (by hand) | cloned |
| Object Goal Navigation with Recursive Implicit Maps | available | `cshizhe/onav_rim` | GitHub search (checked by hand) | cloned |
| Optimizing the Extended Fourier Mellin Transformation … | available | `STAR-Center/o-eFMT` | IEEE PDF (scan) | cloned |
| Pyramid Semantic Graph-Based Global Point Cloud … | available | `HKUST-Aerial-Robotics/Pagor` | arXiv (by hand) | cloned |
| RAMP: Hierarchical Reactive Motion Planning for … | available | `KehanLong/RAMP` | GitHub search (checked by hand) | cloned |
| Resilient and Distributed Multi-Robot Visual SLAM: … | available | `MIT-SPARK/Kimera-Multi-Data` | arXiv (scan) | cloned |
| Structure from Action: Learning Interactions for 3D … | available | `columbia-ai-robotics/SfA` | arXiv (by hand) | **not found** |
| T-Top, an Open Source Tabletop Robot with Advanced Onboard … | available | `introlab/t-top` | GitHub search (checked by hand) | cloned |
| TOP-UAV: Open-Source Time-Optimal Trajectory Planner for … | available | `fzi-forschungszentrum-informatik/top_uav_py` | IEEE PDF (scan) | cloned |
| Timor Python: A Toolbox for Industrial Modular Robotics | available | `https://gitlab.lrz.de/tum-cps/timor-python` | arXiv (scan) | cloned |
| eViper: A Scalable Platform for Untethered Modular Soft … | available | `zhiwuz/sfers` | IEEE PDF (scan) | cloned |
| Attention for Robot Touch: Tactile Saliency Prediction for … | page_code | `yijionglin/tactile_saliency` | project page (checked by hand) | cloned |
| EventTransAct: A Video Transformer-Based Framework for … | page_code | `tristandb8/EventTransAct` | project page (checked by hand) | cloned |
| HANDAL: A Dataset of Real-World Manipulable Object … | page_code | `NVlabs/HANDAL` | project page (checked by hand) | cloned |
| Motion Planning Diffusion: Learning and Planning of Robot … | page_code | `jacarvalho/mpd-public` | project page (checked by hand) | cloned |
| One-4-All: Neural Potential Fields for Embodied Navigation | page_code | `montrealrobotics/one4all` | project page (checked by hand) | cloned |
| Open-Vocabulary Affordance Detection in 3D Point Clouds | page_code | `Fsoft-AIC/OpenAD` | project page (checked by hand) | cloned |
| Primitive Skill-Based Robot Learning from Human Evaluative … | page_code | `mj-hwang/seed` | project page (checked by hand) | cloned |
| SeasonDepth: Cross-Season Monocular Depth Prediction … | page_code | `SeasonDepth/SeasonDepth` | project page (checked by hand) | cloned |
| SpinDOE: A Ball Spin Estimation Method for Table Tennis … | page_code | `cogsys-tuebingen/spindoe` | project page (checked by hand) | cloned |
| TIMS: A Tactile Internet-Based Micromanipulation System … | page_code | `leen-coding/TIMS_PRIVATE` | project page (checked by hand) | cloned |
| Task-Oriented Grasping with Point Cloud Representation of … | page_code | `irsl-sbu/Task-Oriented-Grasping-from-Point-Cloud-Representation` | project page (checked by hand) | cloned |
| The Audio-Visual BatVision Dataset for Research on Sight … | page_code | `AmandineBtto/Batvision-Dataset` | project page (checked by hand) | cloned |
| AV-PedAware: Self-Supervised Audio-Visual Fusion for … | promised | `yizhuoyang/AV-PedAware` | arXiv (scan) | cloned |
| DMCL: Robot Autonomous Navigation via Depth Image Masked … | promised | `LanrenzzzZ/DMCL` | GitHub search (checked by hand) | cloned |
| Decentralized Planning for Car-Like Robotic Swarm in … | promised | `ZJU-FAST-Lab/Car-like-Robotic-swarm` | GitHub search (checked by hand) | cloned |
| GloPro: Globally-Consistent Uncertainty-Aware 3D Human … | promised | `smartroboticslab/GloPro` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2023_code_available.csv` | The 160 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (8.0 GB in all, 11 of them for `promised` papers; not meant to be committed) |
