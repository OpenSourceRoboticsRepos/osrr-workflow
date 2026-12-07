# IROS 2025: papers with available source code

This folder finds the papers of the *2025 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2025: the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 11 files,
1,992 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2025_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. They were
merged on 2026-11-26 from the rules that grew during the four reviews; rerunning this
folder with the merged rules changed no result.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): HGDiffuser
  (a Google Sites URL broken by a space) is now a match with the website repository
  `red0orange/handgrasp_ws`, and the sim-and-real cotraining pick is now
  `sim-and-real-cotraining/diffusion-policy` ("Training Code") instead of
  `planning-through-contact` ("Simulation Code").
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 70 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, and all matches that mention datasets or other
people's software, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`):** a sentence about Blender ("an open-source 3D
  graphics software"), and one that offers only "implementation details".
- **Added (`OPEN_SOURCE_OWN`, 12 sentences):** papers that call their own system
  open-source without a "code is available" sentence, such as Q8bot 2, the Duke Humanoid,
  a method released inside Drake, and "We open-sourced our methods on GitHub".
  Open-source *datasets* (AccidentX, COU) were not added.
- **Repository URLs (`URL_FIX` in `curation.py`):** every URL was checked with
  `git ls-remote` before cloning. Seven were corrected: `ami-iit/…` (written with an
  en dash, now read as a hyphen; the repository has since been renamed from
  `…iros_human_…` to `…iros_neural_…`), `neo-plannerVideo` (the "Video:" label glued to the URL),
  `gistailab` → `gist-ailab`, `sai-krishnaghanta` → `sai-krishna-ghanta`,
  `HierarchicalQA` → `Hierarchical_QA`, the organization-only link `Arena-Rosnav`, and
  `http://` → `https://`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL` and `ROS_VERSION` in `curation.py`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,992 |
| Abstract mentions code availability | **391** (20%) |
| `available` | 314 |
| `promised` | 70 |
| `data_only` | 7 |

### Repositories for the 314 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 201 |
| Repository found on the project website (50 of the 69 websites checked) | 50 |
| No repository URL (no link at all, or the website has none) | 63 |
| **Cloned** | **247** (36 GB) |
| Repository not found | 4 |

The 4 repositories that don't exist on GitHub: `ARLabXiang/SemPNBV`, `eneserdo/FGSE`,
`jzwsoulferryman/VLIN-RL` (whose abstract links it only for a test video) and
`DrKaiPan/tfDeform_GCN`.

The 19 websites without a repository link were 404s (4), unreachable (1), pages that
link only the lab's GitHub organization, only datasets or dependencies, or no code at all.
`ruyingdong/Real2Sim-Study` took about an hour to clone (it keeps large data in git).

### Docker (247 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **19** (8%) |
| `planned` | 1 (`eif_unknown`) |
| `no` | 225 |
| `no_readme` | 2 |

- **11 of the 19 have their own Dockerfile at the top level.** 5 more keep it in a
  subfolder (MORE, DISCOVERSE, Real2Sim-Study, OSMa-Bench, Physical-Attacks-in-Embodied-Nav),
  which the `own_docker` rule does not count. The other 3 (ELSA-Robotics-Challenge,
  configbot, GS-SDF) point to a ready-made image.
- **9 more repos have their own Docker setup that the README doesn't mention:** foci,
  Motion-Stack, TACO, PRENOM, arena-rosnav, auto-robotics-design, vMF-Contact, fsglove and
  LoReTrack. Counting these, 28 repos (11%) come with Docker support of some kind.
- `ADNet` was set to `no`: its Docker mention comes from the Ultralytics README left in
  the repo.

### ROS (247 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **31** (13%) |
| `optional` | 3 (DISCOVERSE, gait_in_eight, GS-SDF) |
| `data` | 1 (learn-to-calibrate: rosbag input) |
| `no` | 210 |
| `no_readme` | 2 |

- **Version of the 31:** ROS 1 in 22, ROS 2 in 8, both in 1 (SG-SLAM).
- **Set to `no` by hand:** HyperGraph ROS (the authors' own operating system, not ROS),
  oscbf (its ROS 2 hardware code is in a separate repository), LuSeg (passing mention)
  and RDMM (a badge and a to-do item only).
- **ROS packages the README doesn't mention:** 16 repos contain `package.xml` files
  without saying anything about ROS. Two are clearly ROS-based: `arena-rosnav`
  (26 packages, also in ICRA 2025) and `GaussianBeliefPropagationDualArm` (30 packages,
  a ROS simulation workspace). Most of the others have one or two.

### pixi

3 repos use pixi as their own install method, and their READMEs say so:

- `nmarticorena/rmmi`
- `2lian/Motion-Stack` (installs ROS 2 Humble, Jazzy or Kilted through pixi, with CI
  tests)
- `bev-gorry/underloc`

`DISCOVERSE` mentions pixi only in `.gitignore`. No repository has `[tool.pixi]` in a
`pyproject.toml`.

### Repositories of the 70 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 44 |
| **Cloned** | **43** (4.6 GB) |
| of which hold no code yet (only a README, licence or images) | 9 |
| Repository not found | 1 (`justinyeah/normaljshape`) |

- **No code yet:** `Jingshuai-cqu/AC-SSIL`, `Hfx-J/SGGL`, `IRMVLab/SGLoc`, `IRMVLab/MovSAM`, `NEU-REAL/visualLocalization-with-satelliteMap`, `ZiziAmy/MambaMap`, `CLASS-Lab/4D-ROLLS`, `eafi/ccrf`, `IRMVLab/EER-HTP`.
- **Docker in the README (3):** `arc-l/karl` (ready-made image), `GreatenAnoymous/RGBTrack` (own Dockerfile), `hku-mars/Mesh-Learner` (ready-made image).
- **ROS in the README (6):** `xpxie/AKF-LIO` (ROS 1), `arc-l/karl` (ROS 1), `kafeiyin00/LiMo-Calib` (ROS 1), `ZJU-FAST-Lab/FSGP_BGK` (ROS 1 and 2), `npu-ius-lab/MLMF` (ROS 1), `vvEverett/tello_ros` (ROS 1).
- **ROS optional:** `HorizonRobotics/GeoFlowSlam`.
- **ROS packages the README doesn't mention:** `GeLuzhou/Dynamic-Gsg` (1).
- No repository uses or mentions pixi.
- Set by hand: `EgoLoc` is `no` for Docker (`DOCKER_MANUAL`: only an `AM_I_DOCKER` environment variable); `RGBTrack` is `no` for ROS (it only points to Isaac ROS for a ROS version) and `GeoFlowSlam` is `optional` ("ROS (optional)" examples inherited from ORB-SLAM3) (`ROS_MANUAL`).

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
| `available` papers with a link from a PDF | 30 (arXiv 21, IEEE PDF 9) |
| `available` papers with a link from the GitHub search | 14 |
| `promised` papers with a link from a PDF / the GitHub search | 10 / 6 |
| `page_code` papers (code only on the project page) | 59 (58 cloned) |
| `available` papers with a repository link now (all sources) | 295 of 314 |
| … cloned and inspected | 291 |
| … linked, not cloned | 0 |
| … repository not found | 4 |
| Cloned `available` repositories with Docker in the README | 23 of 291 |
| … that need ROS (README) | 52 of 291 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Convex Formulation of Material Points and Rigid Bodies … | available | `g1n0st/drake` | arXiv (by hand) | cloned |
| A Novel Large-Scale Collaborative Mapping Framework with … | available | `luanshuang/AGCMapping` | IEEE PDF (scan) | cloned |
| AgiBot World Colosseo: A Large-Scale Manipulation Platform … | available | `OpenDriveLab/AgiBot-World` | IEEE PDF (scan) | cloned |
| An Adaptive ROS2 Node Deployment Framework in Mobile … | available | `ShredderYang/ARDF` | IEEE PDF (scan) | cloned |
| An Online Motion Planning Framework for Navigating … | available | `9woods123/online_motion_planner` | GitHub search (checked by hand) | cloned |
| An Open-Source Snake Hole-Digging Inspired Safety-Critical … | available | `bentferrari/Online-Planning-CR` | GitHub search (checked by hand) | cloned |
| CLEA: Closed-Loop Embodied Agent for Enhancing Task … | available | `SP4595/CLEA-Closed-Loop-Embodied-Agent` | GitHub search (checked by hand) | cloned |
| CM-LIUW-Odometry: Robust and High-Precision … | available | `KJ-Falloutlast/CM-LIUW-Odometry` | arXiv (scan) | cloned |
| Code-as-Symbolic-Planner: Foundation Model-Based Robot … | available | `yongchao98/Code-as-Symbolic-Planner` | arXiv (by hand) | cloned |
| Collaborative Dynamic 3D Scene Graphs for Open-Vocabulary … | available | `TimSteinke/multi_robotcar` | IEEE PDF (scan) | cloned |
| Collective Behavior Clone with Visual Attention via Neural … | available | `WindyLab/CBC` | arXiv (scan) | cloned |
| DPGLA: Bridging the Gap between Synthetic and Real Data … | available | `lichonger2/DPGLA` | arXiv (scan) | cloned |
| Design of Q8bot: A Miniature, Low-Cost, Dynamic Quadruped … | available | `EricYufengWu/q8bot` | arXiv (scan) | cloned |
| FlowNav: Combining Flow Matching and Depth Priors for … | available | `utn-air/flownav` | arXiv (by hand) | cloned |
| GLIC-Calib: Targetless and One-Shot Spatial-Temporal … | available | `zhh2005757/GLIC-Calib` | GitHub search (checked by hand) | cloned |
| Hyla-SLAM: Toward Maximally Scalable 3D LiDAR-Based SLAM … | available | `swanbeck/hyla_slam` | GitHub search (checked by hand) | cloned |
| IGDrivSim: A Benchmark for the Imitation Gap in Autonomous … | available | `clemgris/IGDrivSim` | arXiv (scan) | cloned |
| Interactive Navigation for Legged Manipulators with … | available | `Zhihaibi/Interactive-Navigation-for-legged-manipulator` | arXiv (by hand) | cloned |
| KISS-SLAM: A Simple, Robust, and Accurate 3D LiDAR SLAM … | available | `PRBonn/kiss-slam` | arXiv (scan) | cloned |
| Learning Distributed End-to-End Hunting Locomotion for … | available | `YeungYuiii/legged_hunt` | IEEE PDF (scan) | cloned |
| Learning Force Distribution Estimation for the GelSight … | available | `feats-ai/feats` | GitHub search (checked by hand) | cloned |
| LensDFF: Language-enhanced Sparse Feature Distillation for … | available | `david-s-martinez/LensDFF` | GitHub search (checked by hand) | cloned |
| LiDAR-Inertial Odometry in Dynamic Driving Scenarios using … | available | `ZikangYuan/dynamic_lio` | arXiv (by hand) | cloned |
| Mamba Policy: Towards Efficient 3D Diffusion Policy with … | available | `AndyCao1125/Mamba-Policy` | arXiv (by hand) | cloned |
| Opti-Acoustic Scene Reconstruction in Highly Turbid … | available | `ivanacollg/sonar_camera_reconstruction` | arXiv (by hand) | cloned |
| PEACE: Prompt Engineering Automation for CLIPSeg … | available | `MISTLab/PEACE` | GitHub search (checked by hand) | cloned |
| Perception-aware Planning for Quadrotor Flight in Unknown … | available | `Robotics-STAR-Lab/LA-Planner` | GitHub search (checked by hand) | cloned |
| Point Cloud-Based Control Barrier Functions for Model … | available | `Faduo-Liang/PCCBF-MPC` | arXiv (scan) | cloned |
| QBIT: Quality-Aware Cloud-Based Benchmarking for Robotic … | available | `djumpstre/Qbit` | IEEE PDF (scan) | cloned |
| QLIO: Quantized LiDAR-Inertial Odometry | available | `luobodan/QLIO` | arXiv (scan) | cloned |
| RAVES-Calib: Robust, Accurate and Versatile Extrinsic Self … | available | `haoxinnihao/LiDAR_camera_calibration` | IEEE PDF (scan) | cloned |
| REGRACE: A Robust and Efficient Graph-based … | available | `ethz-mrl/regrace` | arXiv (scan) | cloned |
| Real-Time Initialization of Unknown Anchors for UWB-aided … | available | `aau-cns/uwb_init` | IEEE PDF (scan) | cloned |
| RoboCAP: Robotic Classification and Precision Pouring of … | available | `RCHI-Lab/cap-liquid-sensing` | arXiv (by hand) | cloned |
| Robust and Efficient Embedded Convex Optimization through … | available | `A2R-Lab/FoAC` | arXiv (scan) | cloned |
| SORT3D: Spatial Object-centric Reasoning Toolbox for … | available | `nzantout/SORT3D` | arXiv (scan) | cloned |
| Safe Navigation in Uncertain Crowded Environments Using … | available | `Lawliet9666/Adaptive-CVaR-Barrier-Function` | arXiv (scan) | cloned |
| TAR: Teacher-Aligned Representations via Contrastive … | available | `ammousa/TARLoco` | GitHub search (checked by hand) | cloned |
| TacCap: A Wearable FBG-Based Tactile Sensor for Efficient … | available | `200010231118/Fiber-Optic-Tactile-Sensing-FOTS-for-Robot-Perception` | GitHub search (checked by hand) | cloned |
| Task-driven SLAM Benchmarking for Robot Navigation | available | `ivalab/task_driven_slam_benchmarking` | arXiv (scan) | cloned |
| The Duke Humanoid: Design and Control for Energy-Efficient … | available | `generalroboticslab/DukeHumanoidv1` | GitHub search (checked by hand) | cloned |
| Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive … | available | `SJTU-ViSYS/Ground-Fusion` | GitHub search (checked by hand) | cloned |
| Transformer-Based Spatio-Temporal Association of Apple … | available | `Kantor-Lab/fruit_associator` | GitHub search (checked by hand) | cloned |
| Ultra-Wideband assisted Visual-Inertial Localization … | available | `SKBT-lab/UVINS-Ultra-Wideband-assisted-VIO-Correction-System` | IEEE PDF (scan) | cloned |
| A Unified Framework to Learn Collision-Free … | page_code | `yhykid/loco-manipulation-AMP` | project page (checked by hand) | cloned |
| Adaptive Visuo-Tactile Fusion with Predictive Force … | page_code | `kingchou007/adaptac-dex` | project page (checked by hand) | cloned |
| Application of LLM Guided Reinforcement Learning in … | page_code | `MACSCLAB/LLM_MARL_FCCA` | project page (checked by hand) | cloned |
| AssistantX: An LLM-Powered Proactive Assistant in … | page_code | `AssistantX-Agent/AssistantX` | project page (checked by hand) | cloned |
| AugInsert: Learning Robust Visual-Force Policies via Data … | page_code | `RyangDiaz/auginsert` | project page (checked by hand) | cloned |
| Bunny-VisionPro: Real-Time Bimanual Dexterous … | page_code | `Dingry/BunnyVisionPro` | project page (checked by hand) | cloned |
| CCDP: Composition of Conditional Diffusion Policies with … | page_code | `HRI-EU/ccdp` | project page (checked by hand) | cloned |
| CLGA: A Collaborative LLM Framework for Dynamic Goal … | page_code | `LHHHHHHY/CLGA-dataset` | project page (checked by hand) | cloned |
| CSC-MPPI: A Novel Constrained MPPI Framework with DBSCAN … | page_code | `RCILab/RCI_cscmppi` | project page (checked by hand) | cloned |
| ComDrive: Comfort-Oriented End-to-End Autonomous Driving | page_code | `jmwang0117/HE-Drive` | project page (checked by hand) | cloned |
| ContactDexNet: Multi-fingered Robotic Hand Grasping in … | page_code | `leizhang-public/contact-dexnet` | project page (checked by hand) | cloned |
| DEXTER-LLM: Dynamic and Explainable Coordination of … | page_code | `TCXM/DEXTER-LLM` | project page (checked by hand) | cloned |
| DG16M: A Large-Scale Dataset for Dual-Arm Grasping with … | page_code | `DG16M/DG16M-dataset` | project page (checked by hand) | cloned |
| Distilling 3D distinctive local descriptors for 6D pose … | page_code | `tev-fbk/dGeDi` | project page (checked by hand) | cloned |
| Disturbance Observer-based Control Barrier Functions with … | page_code | `dvij542/RES-DOB-CBF` | project page (checked by hand) | cloned |
| Dynamic Risk-Aware MPPI for Mobile Robots in Crowds via … | page_code | `tud-airlab/mppi-isaac` | project page (checked by hand) | cloned |
| Elastic Motion Policy: An Adaptive Dynamical System for … | page_code | `penn-figueroa-lab/emp` | project page (checked by hand) | cloned |
| Energy-Efficient Omnidirectional Locomotion for Wheeled … | page_code | `xu-yang16/wheeled-quadruped-sim2sim` | project page (checked by hand) | cloned |
| FCRF: Flexible Constructivism Reflection for Long-Horizon … | page_code | `Mongoosesyf/FCRF` | project page (checked by hand) | cloned |
| Failure Forecasting Boosts Robustness of Sim2Real Rhythmic … | page_code | `JaySparrow/rit` | project page (checked by hand) | cloned |
| Free-form language-based robotic reasoning and grasping | page_code | `tev-fbk/FreeGrasp_code` | project page (checked by hand) | cloned |
| FunGraph: Functionality Aware 3D Scene Graphs for … | page_code | `DennisRotondi/FunGraph` | project page (checked by hand) | cloned |
| GRIP: A General Robotic Incremental Potential Contact … | page_code | `BeLl0o/GRIP_Dataset` | project page (checked by hand) | cloned |
| GSplatLoc: Grounding Keypoint Descriptors into 3D Gaussian … | page_code | `be2rlab/gsplatloc` | project page (checked by hand) | cloned |
| Gaussian Splatting with Reflectance Regularization for … | page_code | `med-air/GSR2` | project page (checked by hand) | cloned |
| Generalizable Humanoid Manipulation with 3D Diffusion … | page_code | `YanjieZe/Humanoid-Teleoperation` | project page (checked by hand) | cloned |
| GraspMAS: Zero-Shot Language-driven Grasp Detection with … | page_code | `Fsoft-AIC/GraspMAS` | project page (checked by hand) | cloned |
| HannesImitation: Grasping with the Hannes Prosthetic Hand … | page_code | `hsp-iit/HannesImitation` | project page (checked by hand) | cloned |
| Impact of Temporal Delay on Radar-Inertial Odometry | page_code | `StironjaVlaho/FGO-RIO-T` | project page (checked by hand) | cloned |
| KGN-Pro: Keypoint-Based Grasp Prediction through … | page_code | `WaitDerek/KGN-Pro` | project page (checked by hand) | cloned |
| LERa: Replanning with Visual Feedback in Instruction … | page_code | `AmpiroMax/LERa` | project page (checked by hand) | cloned |
| Learning Generalizable Language-Conditioned Cloth … | page_code | `landert-elon/gen-cloth` | project page (checked by hand) | cloned |
| Long-horizon Locomotion and Manipulation on a Quadrupedal … | page_code | `shihusi/LongHorizonRobot` | project page (checked by hand) | cloned |
| MISCGrasp: Leveraging Multiple Integrated Scales and … | page_code | `Qingyu-Fan/MISCGrasp` | project page (checked by hand) | cloned |
| MarineGym: A High-Performance Reinforcement Learning … | page_code | `Marine-RL/MarineGym` | project page (checked by hand) | cloned |
| Measuring Uncertainty in Shape Completion to Improve Grasp … | page_code | `NunoDuarte/3DSGrasp` | project page (checked by hand) | cloned |
| MetaFold: Language-Guided Multi-Category Garment Folding … | page_code | `NUS-LinS-Lab/MetaFold` | project page (checked by hand) | cloned |
| Multi-UAV Formation Control with Static and Dynamic … | page_code | `thu-uav/multi-UAV-formation` | project page (checked by hand) | cloned |
| Omni-Scan: Creating Visually-Accurate Digital Twin Object … | page_code | `TianshuangQiu/IHGS` | project page (checked by hand) | cloned |
| OpenNav: Open-World Navigation with Multimodal Large … | page_code | `BIT-DYN/OpenGraph` | project page (checked by hand) | cloned |
| OpenVox: Real-time Instance-level Open-vocabulary … | page_code | `BIT-DYN/OpenVox` | project page (checked by hand) | cloned |
| PIPE Planner: Pathwise Information Gain with Map … | page_code | `castacks/pipe-planner` | project page (checked by hand) | cloned |
| PhyGrasp: Generalizing Robotic Grasping with … | page_code | `dkguo/PhyGrasp` | project page (checked by hand) | cloned |
| RAG-6DPose: Retrieval-Augmented 6D Pose Estimation via … | page_code | `SresserS/RAG-6DPose-code` | project page (checked by hand) | cloned |
| Real-time Iteration Scheme for Diffusion Policy | page_code | `RTI-DP/rti-dp` | project page (checked by hand) | cloned |
| Refer and Grasp: Vision-Language Guided Continuous … | page_code | `Soappyooo/RefGrasp` | project page (checked by hand) | cloned |
| RoboEngine: Plug-and-Play Robot Data Augmentation with … | page_code | `michaelyuancb/roboengine` | project page (checked by hand) | cloned |
| SENIOR: Efficient Query Selection and Preference-Guided … | page_code | `nihx9919/SENIOR` | project page (checked by hand) | cloned |
| SeGMan: Sequential and Guided Manipulation Planner for … | page_code | `CankutBoraTuncer/SeGMan` | project page (checked by hand) | cloned |
| Self-Supervised Geometry-Guided Initialization for Robust … | page_code | `Toyota/SGInit-VO` | project page (checked by hand) | cloned |
| Sequential Multi-Object Grasping with One Dexterous Hand | page_code | `hesic73/SeqMultiGrasp` | project page (checked by hand) | cloned |
| Socially-Aware Robot Navigation Enhanced by Bidirectional … | page_code | `bethalageetachandraraju/llm-social-navigation-bot` | project page (checked by hand) | cloned |
| Space-Time Graphs of Convex Sets for Multi-Robot Motion … | page_code | `reso1/stgcs` | project page (checked by hand) | cloned |
| Tendon-driven Grasper Design for Aerial Robot Perching on … | page_code | `AerialRoboticsGroup/tendon-driven-tree-perching` | project page (checked by hand) | **not found** |
| VLM-Empowered Multi-Mode System for Efficient and Safe … | page_code | `chengsn1234/mars_navigation` | project page (checked by hand) | cloned |
| VPOcc: Exploiting Vanishing Point for 3D Semantic … | page_code | `vision3d-lab/VPOcc` | project page (checked by hand) | cloned |
| VerifyLLM: LLM-Based Pre-Execution Task Plan Verification … | page_code | `JohnSili/VerifyLLM` | project page (checked by hand) | cloned |
| VibeCheck: Using Active Acoustic Tactile Sensing for … | page_code | `roamlab/acoustic-sensing-public` | project page (checked by hand) | cloned |
| WMNav: Integrating Vision-Language Models into World … | page_code | `B0B8K1ng/WMNavigation` | project page (checked by hand) | cloned |
| 3D-MoRe: Unified Modal-Contextual Reasoning for Embodied … | promised | `gaohan-cmd/3D-MoRe` | arXiv (by hand) | cloned |
| AutoMisty: A Multi-Agent LLM Framework for Automated Code … | promised | `WangXiaoShawn/AutoMisty` | GitHub search (checked by hand) | cloned |
| CushionCatch: A Compliant Catching Mechanism for Mobile … | promised | `bingjiechen-THU/CushionCatch` | arXiv (scan) | cloned |
| DPGP: A Hybrid 2D-3D Dual Path Potential Ghost Probe Zone … | promised | `ziyue-YING/DPGP` | arXiv (scan) | cloned |
| EAROL: Environmental Augmented Perception-Aware Planning … | promised | `FLAG-BIT/EAROL` | arXiv (scan) | cloned |
| HEATS: A Hierarchical Framework for Efficient Autonomous … | promised | `Andy168byte/HEATS` | arXiv (scan) | cloned |
| LHMM: A Tightly-Coupled LiDAR-Inertial Hybrid-Map Matching … | promised | `ljy-zju/lhmm` | GitHub search (checked by hand) | cloned |
| Neural MP: A Neural Motion Planner | promised | `mihdalal/neuralmotionplanner` | GitHub search (checked by hand) | cloned |
| OptiGrasp: Optimized Grasp Pose Detection Using RGB Images … | promised | `au-rmr/optigrasp` | GitHub search (checked by hand) | cloned |
| REACT: Real-time Efficient Attribute Clustering and … | promised | `aalto-intelligent-robotics/REACT` | arXiv (scan) | cloned |
| SFExplorer: A Surface-Frontier-based Efficient UAV … | promised | `DwanMing/SFExplorer` | IEEE PDF (scan) | cloned |
| SILM: A Subjective Intent Based Low-Latency Framework for … | promised | `ziyue-YING/SILM` | GitHub search (checked by hand) | cloned |
| STORM: Spatial-Temporal Iterative Optimization for … | promised | `HITSZ-MAS/STORM` | arXiv (by hand) | cloned |
| Seamless Transition Control in Spring-Legged Quadrotors: A … | promised | `sysu19351064/Spring-legged-quadrotor` | IEEE PDF (scan) | cloned |
| TCNet: A Temporally Consistent Network for Self-supervised … | promised | `Kimsure/TCNet` | GitHub search (checked by hand) | cloned |
| UAV Video Deblurring via Motion-Aware Diffusion: A Path to … | promised | `ZHIQIANGHU2021/Motion-Aware-Diffusion` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2025_code_available.csv` | The 391 papers, with all the columns described in the ICRA README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (40 GB in all, 43 of them for `promised` papers; not meant to be committed) |
