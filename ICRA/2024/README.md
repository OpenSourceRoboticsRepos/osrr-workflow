# ICRA 2024: papers with available source code

This folder finds the papers of the *2024 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2024:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 9 files,
1,766 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2024_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. They were
merged on 2026-11-26 from the rules that grew during the four reviews; rerunning this
folder with the merged rules changed no result.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): sentences
  like "Code and videos: https://…" now match (PBICRL, cloned from its website; the
  robot-soft paper, whose website has no repository), and the learning-to-home website is
  now read (`learning2home-icra24-bearingNet` cloned, ROS 1).
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 38 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, and all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 10 papers):** sentences where "implementation" or
  "software" doesn't mean released code ("We provide a two-module implementation",
  "real hardware implementations", "advancements in hardware and software", "to code up
  reward functions", the ArduPilot autopilot software, …), and one paper whose code "can
  be provided under request".
- **Added (`OPEN_SOURCE_OWN`, 12 sentences):** papers that call their own system
  open-source, such as Nvblox, OpenBot-Fleet, CloudGripper, RobotPerf, OpenAnnotate3D,
  GIRA, Colmap-PCD and the Stark simulation pipeline. Open-source *datasets* and
  hardware *designs* alone were not added.
- **Website picks:** two pages linked only dependencies (Isaac Gym, a JavaScript
  library), and those picks were dropped. The risk-aware-locomotion page labels
  `leggedrobotics/rsl_rl` as "Code", pointing to its `algorithms` branch; the clone
  holds the default branch.
- **Repository URLs (`URL_FIX` in `curation.py`):** every URL was checked with
  `git ls-remote` before cloning. Two were corrected: `libPeRbase` → `libPeR_base` and
  `merging-decision-transformer` → `merging-decision-transformers`. One link was followed
  (2026-12-09): `PengYu-team/Co-LRIO` (CoLRIO, `promised`) holds only a README pointing to
  `zhongshp/Co-LRIO`, where the code is. Two links point to an
  organization, not a repository (`MSC-RCNN`, which doesn't exist, and
  `wearable-motion-capture`, which holds several repositories), and are recorded as
  `invalid_url`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL` and `ROS_VERSION` in `curation.py`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,766 |
| Abstract mentions code availability | **263** (15%) |
| `available` | 221 |
| `promised` | 38 |
| `data_only` | 4 |

### Repositories for the 221 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 124 |
| Repository found on the project website (40 of the 51 websites checked) | 40 |
| No repository URL (no link at all, or the website has none) | 57 |
| **Cloned** | **158** (11 GB) |
| Repository not found | 4 |
| Invalid URL | 2 |

The 4 repositories that don't exist on GitHub: `CGuangyan-BIT/TrT`,
`alejandrofontan/ORB_SLAM2_Distribution` (the account has an `ORB_SLAM2_Deterministic`,
which may or may not be the same work), `MJ-Kor/OP-GCN` and `pvskand/pcwm`.

The 11 websites without a repository link were 404s (4) or pages with no code link.
`QuadricsNet` failed once with a network error and was cloned on the second run.

### Docker (158 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **13** (8%) |
| `dependency` | 2 (`PPT`: local wandb server; `SurgicalGym`: Isaac Sim container) |
| `no` | 140 |
| `no_readme` | 3 |

- **10 of the 13 include their own Dockerfile.** The other 3: deflow points to the
  Docker setup in its sister repository (OpenSceneFlow), AYDIV2 uses the OpenPCDet image,
  and `dorotos` is an index of the authors' Docker-for-ROS tools, which live in other
  repositories.
- **8 more repos have their own Docker files that the README doesn't mention:** ViLaIn,
  UncertaintyTrack, HER_force, DRIVE, autograsper, mvs_gi, OmniLRS (Docker only for CI)
  and robokudo. Counting these, 21 repos (13%) come with Docker files of some kind.
- Set to `no` by hand: OmniLRS (the user image was removed; Docker is only used for CI)
  and robokudo (a passing mention).

### ROS (158 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **18** (11%) |
| `optional` | 7 |
| `no` | 130 |
| `no_readme` | 3 |

- **Version of the 18:** ROS 1 in 14, ROS 2 in 2 (DRIVE, FogROS2-sky), both in 1
  (dorotos) and unknown in 1 (HoloLens_ros).
- **`optional` (set by hand):** a ROS wrapper or robot interface on top of code that
  runs without ROS: ZS6D, Stereo-NEC, viplanner, forcesight, serl, robokudo and OmniLRS
  (ROS 2 is one of several pixi environments).
- **Set to `no` by hand:** nirrt_star and libPeR_base, whose ROS code is in separate
  repositories.
- **Version corrected by hand:** forcesight is ROS 1; "ros 2" had matched across a line
  break.
- **ROS packages the README doesn't mention:** 8 repos contain a single `package.xml`
  each without saying anything about ROS.

### pixi

Only `AntoineRichard/OmniLRS` uses pixi, as its own install method (`pixi.toml`,
`pixi.lock`, and environments for ROS 2 and Yamcs). No other repository has pixi files or
mentions pixi.

### Repositories of the 38 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 23 |
| **Cloned** | **19** (599 MB) |
| of which hold no code yet (only a README, licence or images) | 5 |
| Repository not found | 4 (`YixFeng/blocklocalization`, `szturobotics/Stair-detection-and-modeling-project`, `gitlab.kuleuven.be/detry-lab/public`, `xjtu-csgao/SatforHDMap`) |

- **No code yet:** `wangmohan17/FFLOGO`, `PJLab-ADG/VeloVox`, `NeuCV-IRMI/VPE-SLAM`, `RunkaiZhao/LiLaDet`, `hexunjie/Ro-temd`. `PengYu-team/Co-LRIO` held none either, but points to `zhongshp/Co-LRIO`, which has the code and is linked instead (2026-12-09).
- **Docker in the README (3):** `aron-lin/seqtrack3d` (ready-made image), `AronCao49/MoPA` (own Dockerfile), `arc-l/remp` (ready-made image).
- **ROS in the README (3):** `Mr-Zqr/LIKO` (ROS 1), `HITSZ-NRSL/RIM` (ROS 1), `zhongshp/Co-LRIO` (ROS 2).
- No repository uses or mentions pixi.
- `MoPA` is set to `no` for ROS by hand (`ROS_MANUAL`): its "ROs" are rare objects.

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
| `available` papers with a link from a PDF | 28 (arXiv 20, IEEE PDF 8) |
| `available` papers with a link from the GitHub search | 14 |
| `promised` papers with a link from a PDF / the GitHub search | 7 / 6 |
| `page_code` papers (code only on the project page) | 56 (56 cloned) |
| `available` papers with a repository link now (all sources) | 206 of 221 |
| … cloned and inspected | 199 |
| … linked, not cloned | 0 |
| … repository not found | 5 |
| Cloned `available` repositories with Docker in the README | 14 of 198 |
| … that need ROS (README) | 32 of 198 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Trajectory-based Flight Assistive System for Novice … | available | `ZJU-FAST-Lab/Assistive-Racing` | IEEE PDF (scan) | cloned |
| A Two-step Nonlinear Factor Sparsification for Scalable … | available | `lewisjiang/ops` | GitHub search (checked by hand) | cloned |
| AMSwarmX: Safe Swarm Coordination in CompleX Environments … | available | `utiasDSL/AMSwarmX` | arXiv (scan) | cloned |
| An Efficient Solution to the 2D Visibility Problem in … | available | `IbrahimSquared/visibility-heuristic-path-planner` | arXiv (by hand) | cloned |
| An Open-Source Solution for Fast and Accurate Underwater … | available | `constructor-robotics/underwaterSLAM_2D_lowCost` | IEEE PDF (scan) | cloned |
| AutoTAMP: Autoregressive Task and Motion Planning with … | available | `yongchao98/AutoTAMP` | arXiv (by hand) | cloned |
| Benchmarking Classical and Learning-Based Multibeam Point … | available | `luxiya01/mbes-registration-data` | GitHub search (checked by hand) | cloned |
| Colmap-PCD: An Open-source Tool for Fine Image-to-point … | available | `XiaoBaiiiiii/colmap-pcd` | arXiv (scan) | cloned |
| EgoPAT3Dv2: Predicting 3D Action Target from 2D Egocentric … | available | `ai4ce/EgoPAT3Dv2` | arXiv (by hand) | cloned |
| Enabling Large-scale Heterogeneous Collaboration with … | available | `KumarRobotics/MOCHA` | arXiv (by hand) | cloned |
| Fully Onboard Low-Power Localization with Semantic Sensor … | available | `ETH-PBL/Nano-SMCL` | arXiv (scan) | cloned |
| Gaussian Process-based Traversability Analysis for Terrain … | available | `abeleinin/gp-navigation` | GitHub search (checked by hand) | cloned |
| Grasp-Anything: Large-scale Grasp Dataset from Foundation … | available | `andvg3/Grasp-Anything` | arXiv (by hand) | cloned |
| HIO-SDF: Hierarchical Incremental Online Signed Distance … | available | `vvasilo/HIO-SDF` | GitHub search (checked by hand) | cloned |
| Heuristic-based Incremental Probabilistic Roadmap for … | available | `Zhefan-Xu/CERLAB-UAV-Autonomy` | GitHub search (checked by hand) | cloned |
| IMU-Aided Event-based Stereo Visual Odometry | available | `NAIL-HNU/ESVIO_AA` | arXiv (scan) | cloned |
| IPC: Incremental Probabilistic Consensus-based Consistent … | available | `EmilioOlivastri/IPC` | arXiv (scan) | cloned |
| InteRACT: Transformer Models for Human Intent Prediction … | available | `portal-cornell/interact` | arXiv (by hand) | cloned |
| Learning Emergent Gaits with Decentralized Phase … | available | `mit-biomimetics/ORCAgym` | GitHub search (checked by hand) | cloned |
| MateRobot: Material Recognition in Wearable Robotics for … | available | `JunweiZheng93/MATERobot` | arXiv (by hand) | cloned |
| N-MPC for Deep Neural Network-Based Collision Avoidance … | available | `ntnu-arl/colpred_nmpc` | IEEE PDF (scan) | cloned |
| Online Trajectory Deformation and Tracking for … | available | `jiangpin-legend/T-TDT` | IEEE PDF (scan) | **not found** |
| OpenAnnotate3D: Open-Vocabulary Auto-Labeling System for … | available | `Fudan-ProjectTitan/OpenAnnotate3D` | arXiv (scan) | cloned |
| Optimal Task Allocation for Heterogeneous Multi-robot … | available | `multirobot-use/task_planner` | IEEE PDF (scan) | cloned |
| PCB-RandNet: Rethinking Random Sampling for LiDAR Semantic … | available | `huixiancheng/PCB-RandNet` | arXiv (scan) | cloned |
| Probabilistic 3D Multi-Object Cooperative Tracking for … | available | `eddyhkchiu/DMSTrack` | arXiv (scan) | cloned |
| Quadcopter Trajectory Time Minimization and Robust … | available | `Zhefan-Xu/CERLAB-UAV-Autonomy` | GitHub search (checked by hand) | cloned |
| RB5 Low-Cost Explorer: Implementing Autonomous Long-Term … | available | `adamseew/rb5` | GitHub search (checked by hand) | cloned |
| RIC: Rotate-Inpaint-Complete for Generalizable Scene … | available | `submagr/RIC` | GitHub search (checked by hand) | cloned |
| Risk-aware Control for Robots with Non-Gaussian Belief … | available | `mattivahs/pfcbf_ros2` | arXiv (by hand) | cloned |
| RobotPerf: An Open-Source, Vendor-Agnostic, Benchmarking … | available | `robotperf/benchmarks` | IEEE PDF (scan) | cloned |
| SPOTS: Stable Placement of Objects with Reasoning in … | available | `joonhyung-lee/spots` | GitHub search (checked by hand) | cloned |
| STARK: A Unified Framework for Strongly Coupled Simulation … | available | `InteractiveComputerGraphics/stark` | GitHub search (checked by hand) | cloned |
| Scalable Multi-Robot Collaboration with Large Language … | available | `yongchao98/multi-agent-framework` | arXiv (by hand) | cloned |
| Semantically Guided Feature Matching for Visual SLAM | available | `oguzhanilter/Semantically-Guided-Feature-Matching-for-Visual-SLAM` | IEEE PDF (scan) | cloned |
| Statler: State-Maintaining Language Models for Embodied … | available | `ripl/statler` | arXiv (scan) | cloned |
| The New Dexterity Modular, Dexterous, Anthropomorphic, … | available | `newdexterity/Open-Biomanual-Manipulation-System` | GitHub search (checked by hand) | cloned |
| Tree-based Representation of Locally Shortest Paths for 2D … | available | `ZJUTongYang/raystar` | GitHub search (checked by hand) | cloned |
| Uncertainty-aware Reinforcement Learning for Autonomous … | available | `OscarHuangWind/Learning-from-Intervention` | IEEE PDF (scan) | cloned |
| Uncertainty-aware hybrid paradigm of nonlinear MPC and … | available | `FARAZLOTFI/offroad_autonomous_navigation` | arXiv (by hand) | cloned |
| Waverider: Leveraging Hierarchical, Multi-Resolution Maps … | available | `ethz-asl/waverider` | GitHub search (checked by hand) | cloned |
| nvblox: GPU-Accelerated Incremental Signed Distance Field … | available | `nvidia-isaac/nvblox` | arXiv (scan) | cloned |
| A Collision-Aware Cable Grasping Method in Cluttered … | page_code | `leizhang-public/cg-cnn` | project page (checked by hand) | cloned |
| ASAP: Automated Sequence Planning for Complex Robotic … | page_code | `yunshengtian/ASAP` | project page (checked by hand) | cloned |
| ASGrasp: Generalizable Transparent Object Reconstruction … | page_code | `jun7-shi/ASGrasp` | project page (checked by hand) | cloned |
| Adaptive Contact-Implicit Model Predictive Control with … | page_code | `Rory-WeiCheng/dairlib` | project page (checked by hand) | cloned |
| AirExo: Low-Cost Exoskeletons for Learning Whole-Arm … | page_code | `AirExo/act-in-the-wild` | project page (checked by hand) | cloned |
| Bridging Zero-shot Object Navigation and Foundation Models … | page_code | `wzcai99/Pixel-Navigator` | project page (checked by hand) | cloned |
| Close the Sim2real Gap via Physically-based Structured … | page_code | `baikaixin-public/structured_light_3D_synthesizer` | project page (checked by hand) | cloned |
| Collision Avoidance and Navigation for a Quadrotor Swarm … | page_code | `Zhehui-Huang/quad-swarm-rl` | project page (checked by hand) | cloned |
| DiPPeR: Diffusion-based 2D Path Planner applied on Legged … | page_code | `RPL-CS-UCL/DiPPER_code_public` | project page (checked by hand) | cloned |
| Discuss Before Moving: Visual Language Navigation via … | page_code | `LYX0501/DiscussNav` | project page (checked by hand) | cloned |
| Distilling and Retrieving Generalizable Knowledge for … | page_code | `Stanford-ILIAD/droc` | project page (checked by hand) | cloned |
| Dream2Real: Zero-Shot 3D Object Rearrangement with … | page_code | `FlyCole/Dream2Real` | project page (checked by hand) | cloned |
| Exploitation-Guided Exploration for Semantic Embodied … | page_code | `Jbwasse2/XGX` | project page (checked by hand) | cloned |
| Extreme Parkour with Legged Robots | page_code | `chengxuxin/extreme-parkour` | project page (checked by hand) | cloned |
| FLTRNN: Faithful Long-Horizon Task Planning for Robotics … | page_code | `tannl/FLTRNN` | project page (checked by hand) | cloned |
| Fixture calibration with guaranteed bounds from a few … | page_code | `rasmushaugaard/ttpose` | project page (checked by hand) | cloned |
| GAMMA: Graspability-Aware Mobile MAnipulation Policy … | page_code | `user432/gamma` | project page (checked by hand) | cloned |
| GSL-Bench: High Fidelity Gas Source Localization … | page_code | `Herwich012/GSL-Bench` | project page (checked by hand) | cloned |
| HERO-SLAM: Hybrid Enhanced Robust Optimization of Neural … | page_code | `hero-slam/HERO-SLAM` | project page (checked by hand) | cloned |
| HyperPPO: A scalable method for finding small policies for … | page_code | `hegde95/HyperPPO` | project page (checked by hand) | cloned |
| Jade: A Differentiable Physics Engine for Articulated … | page_code | `NUS-LinS-Lab/Jade` | project page (checked by hand) | cloned |
| LOTUS: Continual Imitation Learning for Robot Manipulation … | page_code | `UT-Austin-RPL/Lotus` | project page (checked by hand) | cloned |
| Learning Agile Bipedal Motions on a Quadrupedal Robot | page_code | `IrisLi17/legged_stand_dance` | project page (checked by hand) | cloned |
| Learning Barrier-Certified Polynomial Dynamical Systems … | page_code | `martinschonger/abc-ds` | project page (checked by hand) | cloned |
| Learning Complex Motion Plans using Neural ODEs with … | page_code | `farhadnawaz/CLF-CBF-NODE` | project page (checked by hand) | cloned |
| Learning Distributional Demonstration Spaces for … | page_code | `himty/taxposeD` | project page (checked by hand) | cloned |
| Learning Force Control for Legged Manipulation | page_code | `Improbable-AI/learning-compliance` | project page (checked by hand) | cloned |
| Learning Language-Conditioned Deformable Object … | page_code | `dengyh16code/language_deformable` | project page (checked by hand) | cloned |
| Legible and Proactive Robot Planning for Prosocial … | page_code | `UW-CTRL/PHRI.jl` | project page (checked by hand) | cloned |
| LiDAR Data Synthesis with Denoising Diffusion … | page_code | `kazuto1011/r2dm` | project page (checked by hand) | cloned |
| LiDAR-CS Dataset: LiDAR Point Cloud Dataset with … | page_code | `lidar-perception/lidar-cs` | project page (checked by hand) | cloned |
| MoDem-V2: Visuo-Motor World Models for Real-World Robot … | page_code | `facebookresearch/modemv2` | project page (checked by hand) | cloned |
| Model-Based Runtime Monitoring with Interactive Imitation … | page_code | `UT-Austin-RPL/sirius-fleet` | project page (checked by hand) | cloned |
| Multi-objective Cross-task Learning via Goal-conditioned … | page_code | `med-air/SurRoL` | project page (checked by hand) | cloned |
| Multimodal Visual-Tactile Representation Learning through … | page_code | `ligerfotis/mvitac` | project page (checked by hand) | cloned |
| Object Permanence Filter for Robust Tracking with … | page_code | `ShaotingPeng/OPF` | project page (checked by hand) | cloned |
| Open X-Embodiment: Robotic Learning Datasets and RT-X … | page_code | `google-deepmind/open_x_embodiment` | project page (checked by hand) | cloned |
| Open-Fusion: Real-time Open-Vocabulary 3D Mapping and … | page_code | `UARK-AICV/OpenFusion` | project page (checked by hand) | cloned |
| Orbit-Surgical: An Open-Simulation Framework for Learning … | page_code | `orbit-surgical/orbit-surgical` | project page (checked by hand) | cloned |
| RGBManip: Monocular Image-based Robotic Manipulation … | page_code | `hyperplane-lab/RGBManip` | project page (checked by hand) | cloned |
| RH20T: A Comprehensive Robotic Dataset for Learning … | page_code | `rh20t/rh20t_api` | project page (checked by hand) | cloned |
| Reinforcement Learning in a Safety-Embedded MDP with … | page_code | `safetyembedded/SafetyEmbeddedMDP` | project page (checked by hand) | cloned |
| Representing Robot Geometry as Distance Fields: … | page_code | `idiap/RDF` | project page (checked by hand) | cloned |
| Residual-NeRF: Learning Residual NeRFs for Transparent … | page_code | `momentum-robotics-lab/residual-nerf` | project page (checked by hand) | cloned |
| Rethinking Imitation-based Planners for Autonomous Driving | page_code | `jchengai/planTF` | project page (checked by hand) | cloned |
| RoboHop: Segment-based Topological Map Representation for … | page_code | `oravus/object-rel-nav` | project page (checked by hand) | cloned |
| RoboVQA: Multimodal Long-Horizon Reasoning for Robotics | page_code | `google-deepmind/robovqa` | project page (checked by hand) | cloned |
| Robot Synesthesia: In-Hand Manipulation with Visuotactile … | page_code | `YingYuan0414/in-hand-rotation` | project page (checked by hand) | cloned |
| SKT-Hang: Hanging Everyday Objects via Object-Agnostic … | page_code | `HCIS-Lab/SKT-Hang` | project page (checked by hand) | cloned |
| Scene Action Maps: Behavioural Maps for Navigation without … | page_code | `GoAnywhereNUS/scene-action-maps` | project page (checked by hand) | cloned |
| See to Touch: Learning Tactile Dexterity through Visual … | page_code | `irmakguzey/see-to-touch` | project page (checked by hand) | cloned |
| SiLVR: Scalable Lidar-Visual Reconstruction with Neural … | page_code | `ori-drs/silvr` | project page (checked by hand) | cloned |
| Talk2BEV: Language-enhanced Bird’s-eye View Maps for … | page_code | `llmbev/talk2bev` | project page (checked by hand) | cloned |
| TinyMPC: Model-Predictive Control on Resource-Constrained … | page_code | `TinyMPC/TinyMPC` | project page (checked by hand) | cloned |
| Towards Robotic Tree Manipulation: Leveraging Graph … | page_code | `chjohnkim/tree_gnn` | project page (checked by hand) | cloned |
| V-STRONG: Visual Self-Supervised Traversability Learning … | page_code | `shjung13/V-Strong` | project page (checked by hand) | cloned |
| APACE: Agile and Perception-aware Trajectory Generation … | promised | `HKUST-Aerial-Robotics/APACE` | GitHub search (checked by hand) | cloned |
| Air Bumper: A Collision Detection and Reaction Framework … | promised | `ryrobotics/air_bumper` | arXiv (by hand) | cloned |
| C2FDrone: Coarse-to-Fine Drone-to-Drone Detection using … | promised | `sairamrebbapragada/C2FDrone` | GitHub search (checked by hand) | cloned |
| CURL-MAP: Continuous Mapping and Positioning with CURL … | promised | `SenseRoboticsLab/CURL-MAP` | GitHub search (checked by hand) | cloned |
| Camera Relocalization in Shadow-free Neural Radiance Fields | promised | `hnrna/ShadowfreeNeRF-CameraReloc` | arXiv (by hand) | cloned |
| Chasing Day and Night: Towards Robust and Efficient … | promised | `AndyCao1125/EOLO` | arXiv (by hand) | cloned |
| FC-Planner: A Skeleton-guided Planning Framework for Fast … | promised | `HKUST-Aerial-Robotics/FC-Planner` | arXiv (scan) | cloned |
| MMAUD: A Comprehensive Multi-Modal Anti-UAV Dataset for … | promised | `ntuaris/MMAUD` | arXiv (scan) | **not found** |
| Observation Time Difference: an Online Dynamic Objects … | promised | `NEU-REAL/OTD` | GitHub search (checked by hand) | cloned |
| RCM-Fusion: Radar-Camera Multi-Level Fusion for 3D Object … | promised | `mjseong0414/RCM-Fusion` | GitHub search (checked by hand) | cloned |
| Real-time Whole-body Motion Planning for Mobile … | promised | `Robotics-STAR-Lab/REMANI-Planner` | GitHub search (checked by hand) | cloned |
| RoboKeyGen: Robot Pose and Joint Angles Estimation via … | promised | `Nimolty/RoboKeyGen` | arXiv (by hand) | cloned |
| Robust Collaborative Perception without External … | promised | `MediaBrain-SJTU/FreeAlign` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2024_code_available.csv` | The 263 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (12 GB in all, 19 of them for `promised` papers; not meant to be committed) |
