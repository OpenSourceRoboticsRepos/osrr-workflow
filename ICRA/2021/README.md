# ICRA 2021: papers with available source code

This folder finds the papers of the *2021 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2021:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 5 files,
1,392 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2021_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): SSCNav
  ("Code and data: https://…") is now a match, "We plan to release our code" moved
  Lidar-Monocular Surface Reconstruction to `promised`, `gitsvn-nt.oru.se` is now a host
  (in-bilstm cloned), and `.fi`/`.re.kr`/`.hk` website URLs are no longer cut short
  (Multi-FinGAN cloned from its website; `WEBSITE_FIX` is no longer needed).
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 9 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 13 substrings):** a QR code ("HueCode"), a "depth code"
  (a latent vector), other people's code or tools (methods without "openly available
  implementations", simulator software, design software, commercial navigation software),
  motivation ("few (if any) efficient solutions are readily available"), and
  implementations that are not releases (runtime figures, real-time control, hardware
  experiments, an online implementation whose release sentence is in the future tense).
- **Added (`OPEN_SOURCE_OWN`, 7 sentences):** papers that call their own software
  open-source: a planning framework released as ROS packages, HARMONI, an open-source
  pipeline built from commercial components, a robotics-education toolset, code under the
  MIT licence, droidlet, and "We will release an open-source package" (`promised`).
- **Website picks:** all 11 picks are the papers' own repositories. The other 8 websites
  have no repository link (NeuralSim, MRG-Net, Contact-GraspNet's NVIDIA page, SSCNav,
  SemanticKITTI) or could not be read (ArtiMinds and AirLab: connection error; M-LOAM:
  404). SemanticKITTI's only repository link is `jbehley/point_labeler`, the labelling tool
  used for the dataset, not the benchmark's code; `URL_FIX` drops it.
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote`.
  `REGNet` → `REGNet_for_3D_Grasping` (the name was split by spaces). `PS06/VReID` and
  `Epicghx/FER` don't exist. in-bilstm is on Örebro University's server
  (`gitsvn-nt.oru.se`).
- **Docker and ROS (`ROS_MANUAL`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,392 |
| Abstract mentions code availability | **97** (7.0%) |
| `available` | 86 |
| `promised` | 9 |
| `data_only` | 2 |

### Repositories for the 86 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 38 |
| Repository found on the project website (11 of the 19 websites checked) | 11 |
| No repository URL (no link at all, or the website has none) | 37 |
| **Cloned** | **47** (7.7 GB) |
| Repository not found | 2 (`PS06/VReID`, `Epicghx/FER`) |
| Invalid URL | 0 |

`AcinoSet` and `AlphaGarden` (large repositories) needed a second attempt to clone.

### Docker (47 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **5** (11%) |
| `no` | 42 |

- **4 of the 5 include their own Dockerfile** (LVI-SAM, Pylot, asv_perception,
  YolactEdge). FastFlowNet points to a TensorRT image on Docker Hub.
- **2 more repos have their own Docker files that the README doesn't mention:**
  `AlphaGarden` and `AcinoSet`. `RELLIS-3D` contains Docker files of bundled code only.
  Counting them, 7 repos (15%) come with Docker support.

### ROS (47 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **9** (19%), all ROS 1 |
| `data` | 2 |
| `no` | 36 |

- **`data`:** `RELLIS-3D` (a dataset released as ROS bags) and
  `pseudolidar-tree-detection` (reads rosbag data from ZED and RealSense cameras).
- **Set to `no` by hand:** `AutoL2LCalib` (only the MATLAB version is in the repository;
  its ROS data parser is a to-do), `DOPE-Uncertainty` ("you do not need to install DOPE
  or ROS"), `PlanarSLAM` (only a link to `ros-perception/perception_pcl`), `clipper`
  (only a Python 2 note that mentions ROS Noetic), and `in-bilstm` (ROS only in a to-do
  item).

### pixi

No repository uses or mentions pixi.

### Repositories of the 9 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **3** (74 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- None uses Docker or ROS.
- No repository uses or mentions pixi.
- `visualDet3D` is set to `no` for ROS by hand (`ROS_MANUAL`): its README only links to an external cookbook for using it in ROS. The same repository is also linked by a `promised` ICRA 2022 paper.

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
| `available` papers with a link from a PDF | 21 (arXiv 17, IEEE PDF 4) |
| `available` papers with a link from the GitHub search | 10 |
| `promised` papers with a link from a PDF / the GitHub search | 2 / 2 |
| `page_code` papers (code only on the project page) | 9 (8 cloned) |
| `available` papers with a repository link now (all sources) | 80 of 86 |
| … cloned and inspected | 78 |
| … linked, not cloned | 0 |
| … repository not found | 2 |
| Cloned `available` repositories with Docker in the README | 7 of 78 |
| … that need ROS (README) | 21 of 78 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Hybrid Collision Model for Safety Collision Control | available | `thibnoel/solo-collisions` | IEEE PDF (scan) | cloned |
| A Multi-Level Network for Human Pose Estimation | available | `perryshao/MLPE` | IEEE PDF (scan) | cloned |
| A New Framework for Registration of Semantic Point Clouds … | available | `UMich-CURLY/unified_cvo` | arXiv (by hand) | cloned |
| A Scavenger Hunt for Service Robots | available | `utexas-bwi/scavenger_hunt_api` | arXiv (scan) | cloned |
| CVaR-based Flight Energy Risk Assessment for Multirotor … | available | `castacks/cvar-energy-risk-deep-model` | arXiv (by hand) | cloned |
| CamVox: A Low-cost and Accurate Lidar-assisted Visual SLAM … | available | `ISEE-Technology/CamVox` | arXiv (scan) | cloned |
| Composable Geometric Motion Policies using Multi-Task … | available | `StanfordASL/PBDS.jl` | arXiv (by hand) | cloned |
| Composing HARMONI: An Open-source Tool for Human and Robot … | available | `interaction-lab/HARMONI` | IEEE PDF (scan) | cloned |
| Congestion-aware Multi-agent Trajectory Prediction for … | available | `xuxie1031/CollisionFreeMultiAgentTrajectoryPrediciton` | arXiv (by hand) | cloned |
| Contact-GraspNet: Efficient 6-DoF Grasp Generation in … | available | `NVlabs/contact_graspnet` | GitHub search (checked by hand) | cloned |
| Continuous Shortest Path Vector Field Navigation on 3D … | available | `naturerobots/mesh_navigation` | GitHub search (checked by hand) | cloned |
| EGO-Swarm: A Fully Autonomous and Decentralized Quadrotor … | available | `ZJU-FAST-Lab/ego-planner-swarm` | GitHub search (checked by hand) | cloned |
| EVA-Planner: Environmental Adaptive Quadrotor Planning | available | `ZJU-FAST-Lab/EVA-planner` | arXiv (scan) | cloned |
| Fast Object Segmentation Learning with Kernel-based … | available | `robotology/online-detection` | arXiv (by hand) | cloned |
| Freyja: A Full Multirotor System for Agile & Precise … | available | `unl-nimbus-lab/Freyja` | GitHub search (checked by hand) | cloned |
| Fuzz Testing in Behavior-Based Robotics | available | `rdelgadov/fuzz_testing` | IEEE PDF (scan) | cloned |
| Greedy-Based Feature Selection for Efficient LiDAR SLAM | available | `gogojjh/M-LOAM` | GitHub search (checked by hand) | cloned |
| Interpretability in Contact-Rich Manipulation via … | available | `imitsioni/interpretable_manipulation` | arXiv (by hand) | cloned |
| Inverse Dynamics Control of Compliant Hybrid Zero Dynamic … | available | `jpreher/cassie_documentation` | arXiv (by hand) | cloned |
| Learning the Next Best View for 3D Point Clouds via … | available | `robotic-vision-lab/Next-Best-View-Via-Topological-Features` | arXiv (by hand) | cloned |
| MIDAS: Multi-agent Interaction-aware Decision-making with … | available | `sherrychen1120/MIDAS` | GitHub search (checked by hand) | cloned |
| MRPB 1.0: A Unified Benchmark for the Evaluation of Mobile … | available | `NKU-MobFly-Robotics/local-planning-benchmark` | arXiv (by hand) | cloned |
| MultiViewStereoNet: Fast Multi-View Stereo Depth … | available | `robustrobotics/multi_view_stereonet` | GitHub search (checked by hand) | cloned |
| NeuralSim: Augmenting Differentiable Simulators with … | available | `google-research/tiny-differentiable-simulator` | arXiv (scan) | cloned |
| Pose Estimation for Vehicle-mounted Cameras via Horizontal … | available | `Elenadar/Pose-Estimation-for-Vehicle-mounted-Cameras-via-Horizontal-and-Vertical-Planes` | GitHub search (checked by hand) | cloned |
| SSCNav: Confidence-Aware Semantic Scene Completion for … | available | `columbia-ai-robotics/SSCNav` | arXiv (by hand) | cloned |
| Self-Supervised Person Detection in 2D Range Data using a … | available | `VisualComputingInstitute/2D_lidar_person_detection` | arXiv (by hand) | cloned |
| SimNet: Learning Reactive Self-driving Simulations from … | available | `ToyotaResearchInstitute/simnet` | GitHub search (checked by hand) | cloned |
| SoftMP: Attentive feature pooling for joint local feature … | available | `Yuan-Fangming/ICRA2021-LocalSPED-SoftMP` | GitHub search (checked by hand) | cloned |
| Sparsity-Inducing Optimal Control via Differential Dynamic … | available | `ipab-slmc/sparse_ddp` | arXiv (scan) | cloned |
| droidlet: modular, heterogenous, multi-modal agents | available | `facebookresearch/droidlet` | arXiv (scan) | cloned |
| Auto-Tuned Sim-to-Real Transfer | page_code | `yuqingd/sim2real2sim_rad` | project page (checked by hand) | cloned |
| Learning Dense Visual Correspondences in Simulation to … | page_code | `priyasundaresan/pytorch-dense-correspondence` | project page (checked by hand) | cloned |
| Learning Dexterous Grasping with Object-Centric Visual … | page_code | `priyankamandikal/graff` | project page (checked by hand) | cloned |
| Learning to Rearrange Deformable Cables, Fabrics, and Bags … | page_code | `DanielTakeshi/deformable-ravens` | project page (checked by hand) | cloned |
| Neuromorphic control for optic-flow-based landing of MAVs … | page_code | `tudelft/loihi` | project page (checked by hand) | cloned |
| Object Rearrangement Using Learned Implicit Collision … | page_code | `NVlabs/scene_collisionnet` | project page (checked by hand) | **not found** |
| OmniHang: Learning to Hang Arbitrary Objects using Contact … | page_code | `yifan-you-37/omnihang` | project page (checked by hand) | cloned |
| Semantic and Geometric Modeling with Neural Message … | page_code | `StanfordVL/HMS` | project page (checked by hand) | cloned |
| ZePHyR: Zero-shot Pose Hypothesis Rating | page_code | `r-pad/zephyr` | project page (checked by hand) | cloned |
| Fusion-DHL: WiFi, IMU, and Floorplan Fusion for Dense … | promised | `Sachini/Fusion-DHL` | arXiv (scan) | cloned |
| ManhattanSLAM: Robust Planar Tracking and Mapping … | promised | `razayunus/ManhattanSLAM` | GitHub search (checked by hand) | cloned |
| Not your grandmother’s toolbox – the Robotics Toolbox … | promised | `petercorke/robotics-toolbox-python` | GitHub search (checked by hand) | cloned |
| VID-Fusion: Robust Visual-Inertial-Dynamics Odometry for … | promised | `ZJU-FAST-Lab/VID-Fusion` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2021_code_available.csv` | The 97 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (7.7 GB in all, 3 of them for `promised` papers; not meant to be committed) |
