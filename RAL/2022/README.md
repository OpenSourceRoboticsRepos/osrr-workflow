# RAL 2022: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
volume 7 (2022), whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2022:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
1,627 entries, no duplicate DOIs). `../RAL_2022.csv` holds the same entries in one file and
is not read by the pipeline.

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

Each step adds columns to `RAL_2022_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): website
  themes are now ignored, so the `al-folio` correction for the VMC page is no longer needed;
  step 2 now also reads the `.fi` website of the deformation-aware grasping paper, which
  returns 404. No result changed.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 9 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 8 sentences):** a plan ("We plan to develop this software
  into an open-source package"), related work ("CPU-based implementations struggle", the
  previous Pinocchio implementation), "code" or "implementation" in the method description
  (procedural code, a layered controller implementation, a ROS-Gazebo implementation), and
  two sentences where software performance is the paper's topic.
- **Added (`OPEN_SOURCE_OWN`, 12 sentences):** papers that call their own software
  open-source: LOCUS 2.0, CapSense, a testbed and benchmark, SEAN 2.0, a method released
  as part of Drake, the Soft Compiler, a long-horizon simulated benchmark, an open-sourced framework, MotionBenchMaker, an "open-source release" as the
  top-level contribution, TACTO, and a simulation made open-source.
- **Removed from `OPEN_SOURCE_OWN` (2026-12-14):** "a novel flapping-oriented open-source solver"
  (*High-Performance Morphing Wing for Large-Scale Bio-Inspired Unmanned Aerial Vehicles*). The
  solver is Ptera Software (`camUrban/PteraSoftware`, linked from the IEEE PDF), whose maintainer
  said on the Replication project's pull request (camUrban/PteraSoftware#384) that the paper is not
  theirs: the paper uses the solver, it does not release its own code. The paper is no longer counted.
- **Website picks (`WEBSITE_FIX`, `URL_FIX`):** 6 websites were checked.
  - The OSSID page is gone (404); the author's homepage links `r-pad/OSSID_code`, which is
    used instead.
  - The VMC page's only GitHub link is `alshedivat/al-folio`, the credit of the website
    template; the generic rule ignores it, and the page has no code link.
  - The deformation-aware grasping page (`irobotics.aalto.fi/defggcnn/`) returns 404.
  - The `nn_distributed_training` URL had the sentence's full stop glued to it.
- **Repository URLs:** every URL was checked with `git ls-remote`. `ai4ce/DeepGPS`
  (linked from its project page) doesn't exist.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL`, `ROS_VERSION`):** see the notes under
  the results.
- **IEEE PDF links (2026-12-07, `ROS_MANUAL`):** `ARQ-CRISP/tactile_object_recognition` set to `optional` for ROS: ROS Kinetic is needed only to read the original rosbags.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Entries in the exports | 1,627 |
| Abstract mentions code availability | **104** (6.4%) |
| `available` | 94 |
| `promised` | 9 |
| `data_only` | 1 |

### Repositories for the 94 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 42 |
| Repository found on the project website (4 of the 6 websites checked) | 4 |
| No repository URL (no link at all, or the website has none) | 48 |
| **Cloned** | **45** (4.7 GB) |
| Repository not found | 1 (`ai4ce/DeepGPS`) |
| Invalid URL | 0 |

`ignc-research/arena-bench` (a large repository) needed a second attempt to clone.

### Docker (45 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **2** (4%): `fastreg` and `OCRTOC_software_package`, both with their own Dockerfile |
| `no` | 43 |

- **Set to `no` by hand:** `TRAVEL`, whose ROS Docker images are only used in CI.
- **1 more repo has its own Docker file that the README doesn't mention:**
  `mcahny/object_localization_network`. `FPV_RCNN` contains Docker files of bundled
  third-party code only.

### ROS (45 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **3** (7%): `arena-bench`, `Dynamic-VINS`, `gmm_map_python`, all ROS 1 |
| `optional` | 3 |
| `data` | 2 |
| `no` | 37 |

- **`optional`:** `TRAVEL` (header-only core; ROS 2 wrapper in `ros/`, the ROS 1 wrapper
  only at the old v0.1 tag, so `ros_version` is set to `ROS2`), `AirPose` (ROS only for
  the client-server synchronization test) and `PAAD` (ROS workspace only for the real-time
  test).
- **`data`:** `M2DGR` (a dataset distributed as rosbags) and `Taxim` (an optional ROS
  usb-cam driver to collect tactile images).
- **Set to `no` by hand:** `grasp-transformer` (its ROS implementation is in a separate
  repository) and `fasterGICP` (a "Non-ROS" build heading).
- **ROS packages the README doesn't mention:** `petercorke/robotics-toolbox-python` has 2
  `package.xml` files.

### pixi

No repository uses or mentions pixi.

### Repositories of the 9 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **2** (71 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |
| Repository not found | 1 (`BoLeiChen/fastmarching-exploration`) |

- **ROS in the README (1):** `ntu-caokun/DIRECT` (ROS 1).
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
| `available` papers with a link from a PDF | 30 (arXiv 19, IEEE PDF 11) |
| `available` papers with a link from the GitHub search | 10 |
| `promised` papers with a link from a PDF / the GitHub search | 4 / 2 |
| `page_code` papers (code only on the project page) | 6 (6 cloned) |
| `available` papers with a repository link now (all sources) | 86 of 94 |
| … cloned and inspected | 85 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 4 of 85 |
| … that need ROS (README) | 9 of 85 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| 3CROSSNet: Cross-Level Cross-Scale Cross-Attention Network … | available | `hxf-666/3CROSSNet` | IEEE PDF (scan) | cloned |
| A Modular and Portable Black Box Recorder for Increased … | available | `tu-darmstadt-ros-pkg/robo_trace` | GitHub search (checked by hand) | cloned |
| A Right Invariant Extended Kalman Filter for Object Based … | available | `YangSONG-SLAM/RIEKF_objectSLAM` | arXiv (by hand) | cloned |
| Adaptive Cost Volume Fusion Network for Multi-Modal Depth … | available | `zzangjinsun/MMDCE_RAL22` | IEEE PDF (scan) | cloned |
| An Algorithm for the SE(3)-Transformation on Neural … | available | `Jarrome/IMT_Mapping` | arXiv (by hand) | cloned |
| Anytime 3D Object Reconstruction Using Multi-Modal … | available | `bogus2000/anytime-3D-reconstruction` | IEEE PDF (scan) | cloned |
| Bodies Uncovered: Learning to Manipulate Real Blankets … | available | `RCHI-Lab/bodies-uncovered` | arXiv (scan) | cloned |
| CALVIN: A Benchmark for Language-Conditioned Policy … | available | `mees/calvin` | arXiv (by hand) | cloned |
| CapSense: A Real-Time Capacitive Sensor Simulation … | available | `chstetco/capsense` | GitHub search (checked by hand) | cloned |
| Comparing Single Touch to Dynamic Exploratory Procedures … | available | `ARQ-CRISP/tactile_object_recognition` | IEEE PDF (scan) | cloned |
| Constrained Motion Planning of a Cable-Driven Soft Robot … | available | `samlaipolyu/ncc_motion_planning` | GitHub search (checked by hand) | cloned |
| Continuous-Time Stereo-Inertial Odometry | available | `VIS4ROB-lab/HyperSLAM` | IEEE PDF (scan) | cloned |
| Continuous-Time Vs. Discrete-Time Vision-Based SLAM: A … | available | `uzh-rpg/rpg_vision-based_slam` | arXiv (by hand) | cloned |
| Data-Efficient Collaborative Decentralized … | available | `jpl-x/x` | arXiv (scan) | cloned |
| Deep Tri-Training for Semi-Supervised Image Segmentation | available | `anshan-ar/DTT` | IEEE PDF (scan) | cloned |
| DeepFusionMOT: A 3D Multi-Object Tracking Framework Based … | available | `wangxiyang2022/DeepFusionMOT` | arXiv (scan) | cloned |
| DefGraspSim: Physics-Based Simulation of Grasp Outcomes … | available | `NVlabs/DefGraspSim` | GitHub search (checked by hand) | cloned |
| Efficient and Probabilistic Adaptive Voxel Mapping for … | available | `hku-mars/VoxelMap` | arXiv (scan) | cloned |
| EgoNN: Egocentric Neural Network for Point Cloud Based … | available | `jac99/Egonn` | GitHub search (checked by hand) | cloned |
| Energy-Based Legged Robots Terrain Traversability Modeling … | available | `ganlumomo/minicheetah-traversability-irl` | arXiv (scan) | cloned |
| GAMMA: A General Agent Motion Model for Autonomous Driving | available | `AdaCompNUS/GAMMA` | arXiv (scan) | cloned |
| Geometric Calibration of Single-Pixel Distance Sensors | available | `uwgraphics/SPD-Geometric-Calibration` | IEEE PDF (scan) | cloned |
| Global-Reasoned Multi-Task Learning Model for Surgical … | available | `lalithjets/Global-reasoned-multi-task-model` | arXiv (by hand) | cloned |
| Indirect Point Cloud Registration: Aligning Distance … | available | `Jarrome/IFR` | arXiv (by hand) | cloned |
| LOCUS 2.0: Robust and Computationally Efficient Lidar … | available | `NeBula-Autonomy/LOCUS` | GitHub search (checked by hand) | cloned |
| Lidar With Velocity: Correcting Moving Objects Point Cloud … | available | `ISEE-Technology/lidar-with-velocity` | arXiv (scan) | cloned |
| Linewise Non-Rigid Point Cloud Registration | available | `miguelcastillon/lnrr` | GitHub search (checked by hand) | cloned |
| Minimum-Time Quadrotor Waypoint Flight in Cluttered … | available | `uzh-rpg/sb_min_time_quadrotor_planning` | GitHub search (checked by hand) | cloned |
| MotionBenchMaker: A Tool to Generate and Benchmark Motion … | available | `KavrakiLab/motion_bench_maker` | arXiv (by hand) | cloned |
| Open Simulation Environment for Learning and Practice of … | available | `surgical-robotics-ai/surgical_robotics_challenge` | GitHub search (checked by hand) | cloned |
| Optimal Task-Space Tracking With Minimum Manipulator … | available | `ZJUTongYang/minReconfigTaskSpaceTracking` | IEEE PDF (scan) | cloned |
| Passive Inverse Dynamics Control Using a Global Energy … | available | `NoelieRamuzat/talos-torque-control` | IEEE PDF (scan) | cloned |
| Point Cloud Registration Leveraging Structural Regularity … | available | `liu-jc18/StructRegistration` | IEEE PDF (scan) | cloned |
| REGRAD: A Large-Scale Relational Grasp Dataset for Safe … | available | `poisonwine/REGRAD` | arXiv (scan) | cloned |
| Real-Time Dynamics of Concentric Tube Robots With … | available | `smhadisadati/TMTDyn` | IEEE PDF (scan) | cloned |
| Safe-Control-Gym: A Unified Benchmark Suite for Safe … | available | `utiasDSL/safe-control-gym` | arXiv (scan) | cloned |
| TACTO: A Fast, Flexible, and Open-Source Simulator for … | available | `facebookresearch/tacto` | arXiv (scan) | cloned |
| UFOExplorer: Fast and Scalable Sampling-Based Exploration … | available | `UnknownFreeOccupied/UFOExplorer` | GitHub search (checked by hand) | cloned |
| V2X-Sim: Multi-Agent Collaborative Perception Dataset and … | available | `ai4ce/V2X-Sim` | arXiv (by hand) | cloned |
| What Matters in Language Conditioned Robotic Imitation … | available | `mees/hulc` | arXiv (by hand) | cloned |
| Look Closer: Bridging Egocentric and Third-Person Views … | page_code | `jangirrishabh/look-closer` | project page (checked by hand) | cloned |
| Multi-Class Road User Detection With 3+1D Radar in the … | page_code | `tudelft-iv/vod-devkit` | project page (checked by hand) | cloned |
| Online Adaptation for Implicit Object Tracking and Shape … | page_code | `jianglongye/implicit-tracking` | project page (checked by hand) | cloned |
| Q-Attention: Enabling Efficient Learning for Vision-Based … | page_code | `stepjam/ARM` | project page (checked by hand) | cloned |
| TransCG: A Large-Scale Real-World Dataset for Transparent … | page_code | `galaxies99/transcg` | project page (checked by hand) | cloned |
| Why-So-Deep: Towards Boosting Previously Trained Models … | page_code | `usmanmaqbool/why-so-deep` | project page (checked by hand) | cloned |
| A Practical Calibration Method for RGB Micro-Grid … | promised | `vibot-lab/PolaCalibration_RAL_2022` | GitHub search (checked by hand) | cloned |
| Autonomous and Adaptive Navigation for Terrestrial-Aerial … | promised | `ZJU-FAST-Lab/Terrestrial-Aerial-Navigation` | GitHub search (checked by hand) | cloned |
| DM-VIO: Delayed Marginalization Visual-Inertial Odometry | promised | `lukasvst/dm-vio` | arXiv (by hand) | cloned |
| Detaching and Boosting: Dual Engine for Scale-Invariant … | promised | `AttackonMuggle/DaB_NET0` | arXiv (by hand) | cloned |
| DigiTac: A DIGIT-TacTip Hybrid Tactile Sensor for … | promised | `nlepora/digitac-design` | arXiv (scan) | cloned |
| SO-SLAM: Semantic Object SLAM With Scale Proportional and … | promised | `XunshanMan/SoSLAM` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2022_code_available.csv` | The 104 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (4.7 GB in all, 2 of them for `promised` papers; not meant to be committed) |
