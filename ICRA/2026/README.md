# ICRA 2026: papers with available source code

This folder finds the papers of the *2026 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2026:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 10 files,
1,882 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2026_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (2026-11-26); no generic rule was changed for it.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): ROOM
  ("Code and data: https://…", website 404) now matches, the `mavlab.tudelft.nl` and
  Hugging Face websites are now read (`speck-optical-flow` and `zdai257/GazeMoE` cloned),
  and the website pick chooses `jxyjxyw/Stereo-Inertial-Poser` by itself, so its `URL_FIX`
  entry was removed.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 40 `promised` papers" below. The
  tables for `available` papers did not change.
- 2026-11-30: one repository link found in the paper's PDF (`../../pipeline/scan_pdfs.py`, step 2b): the robotic
  telesurgery QoS paper's "source code and dataset … in our GitHub repository",
  `UVA-DSA/telesurgery-qos-analysis` (no Docker, no ROS).

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, and all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 papers):** sentences where "implementation" or
  "software" doesn't mean released code: a paper outline ("presents the design,
  implementation, and validation"), "We provide an implementation in assistive robotics",
  "We discuss an implementation of this algorithm", "software crashes" in the motivation,
  and "existing factor graph-based software libraries".
- **Added (`OPEN_SOURCE_OWN`, 18 sentences):** papers that call their own system
  open-source, such as RealMirror, Psychic, multipanda_ros2, UCA-SLAM, I-FailSense, the
  STLcBOT planner and several open-source simulators and benchmarks. Open-source
  *datasets* and hardware *designs* alone were not added.
- **Website picks (`WEBSITE_FIX`):** the BiGraspFormer website lost `/view` in its URL
  and was corrected. The Stereo-Inertial-Poser page's first repository link is the IMU
  firmware (`rfmarkit-esp-node`, "Code (IMU)"); the pick is the method's repository,
  `jxyjxyw/Stereo-Inertial-Poser`, linked on the same page. GazeMoE's code is a Hugging
  Face repository (`huggingface.co/zdai257/GazeMoE`), cloned with git like the others.
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote` before
  cloning. Four were corrected: `Latent-RAG` → `Latent-RAG_ICRA26` (renamed),
  `-Placement-Aria` → the full repository name (cut at an em dash), `MOVE5` → `MOVE`
  (footnote digit), and `smartslab` → `smartslab/Color-Pair-Guided-Zero-Shot-6D-Pose`
  (a space after the owner). One link points to an organization, not a repository
  (`NASA-JSC-Robotics`), and is recorded as `invalid_url`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL` and `ROS_VERSION` in `curation.py`):**
  see the notes under the results.
- **IEEE PDF links (2026-12-07, `DOCKER_MANUAL`):** `robotics-upo/mr-radio-localization` set to `planned` for Docker: "COMING SOON: … docker images".

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,882 |
| Abstract mentions code availability | **358** (19%) |
| `available` | 315 |
| `promised` | 40 |
| `data_only` | 3 |

### Repositories for the 315 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 171 |
| Repository found on the project website (79 of the 101 websites checked) | 79 |
| Repository found in the paper's PDF | 1 |
| No repository URL (no link at all, or the website has none) | 64 |
| **Cloned** | **243** (17 GB) |
| Repository not found | 7 |
| Invalid URL | 1 |

The 7 repositories that don't exist on GitHub: `2538441690/CMDFM`, `typist2001/SCDCE-3D`,
`RobinWangSD/Diffusion-Modal-Coupling`, `dejin-wang/SRPO_anonymous_code`,
`yeonwoo29/MonoKey` (the same owner's `MonoEM`, another ICRA 2026 paper, exists),
`ai4ce/DeepCoFi` and `michigan-traffic-lab/OMAP-VLN`. None of the owners has a similarly
named repository.

Of the 101 websites, 5 were 404s and 17 had no code link.

### Docker (243 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **20** (8%) |
| `dependency` | 1 (`autofocus-il`: the third-party `bridge_data_robot` server) |
| `no` | 220 |
| `no_readme` | 2 |

- **13 of the 20 include their own Dockerfile.** The other 7 use an external image or
  container: agimus-demos (the project's dev container), price-is-not-right (a compose
  file in `examples/`), Terra and sm2ith (ROS 2 images), FINS, User-Centric-Object-Navigation
  (the OmniGibson image, patched inside the container) and Latent-Safety-Filters (the
  ManiSkill image).
- **6 more repos have their own Docker files that the README doesn't mention:**
  robot-control-stack, holosoma, DT-VI-Calib, Symskill, homer and UTTG. Counting these,
  26 repos (11%) come with Docker files of some kind.
- Set to `no` by hand: DiSPo ("tested with docker environment"), robot-control-stack (a
  passing mention), Symskill (its Docker section is inside an HTML comment) and homer
  (only a `docker/` folder in the file tree).

### ROS (243 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **18** (7%) |
| `optional` | 7 |
| `data` | 3 |
| `no` | 213 |
| `no_readme` | 2 |

- **Version of the 18:** ROS 2 in 11, ROS 1 in 6 (TopAY, RipNeon,
  Find-Anything-Like-Humans, FactorMPC, EvMotionSeg, M-DP) and unknown in 1 (AFSP, which
  needs the CARLA ROS bridge). Unlike ICRA 2024 (14 / 2) and ICRA 2025 (15 / 6), ROS 2
  outnumbers ROS 1.
- **`optional` (set by hand):** ROS only for the robot or as an extra interface:
  Consensus-DS, otas, UnrealRoboticsLab, cuniform_sampling, mujoco_mpc_deploy, WatchDog
  and Tactile-Navigation.
- **`data` (set by hand):** SonarSweep, MUSE and dvrk_multimodal_data_collection use ROS
  bags only for the dataset.
- **Set to `no` by hand:** real2gen (`catkin_pkg` as a setuptools workaround),
  robot-control-stack (describes itself as ROS-free), GMR, e2vla and Kinesis (incidental
  matches).
- **Version corrected by hand:** DB-TSDF is ROS 2; ROS 1 is named only as the format of a
  downloaded dataset.
- **ROS packages the README doesn't mention:** 8 repos contain `package.xml` files
  without the README requiring ROS.

### pixi

Two repositories use pixi as an install method and mention it in the README:
`bdaiinstitute/judo` (`pixi.lock` and a `[tool.pixi]` table in `pyproject.toml`) and
`6cyc6/gausstwin` (`pixi.toml`, `pixi.lock`). Ten others only list `.pixi` in
`.gitignore`.

### Repositories of the 40 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 21 |
| **Cloned** | **20** (949 MB) |
| of which hold no code yet (only a README, licence or images) | 7 |
| Repository not found | 1 (`Castiel-Lee/MM3DetMD`) |

- **No code yet:** `chenjiahongbq/DKPMV`, `npu-ius-lab/OCLPlace`, `th-nesh/Step`, `kxxbeomjun/BridgeTA`, `lrm20011/WTRP_Searcher`, `sudo-robot0/RaCo-SLAM`, `IRMVLab/GPU-SDF`.
- **Own Docker files the README doesn't mention:** `JerryD233/PDLNet`.
- **ROS in the README (2):** `LTU-RAI/MRIO` (ROS 2), `sudo-robot0/RaCo-SLAM` (ROS 1).
- No repository uses or mentions pixi.
- `NightwatchFox11/DMTrack` → `Nightwatch-Fox11/DMTrack` (`URL_FIX`: hyphen lost; same owner as `CGTrack`).
- `RaCo-SLAM` counts as ROS (its README has catkin and roslaunch instructions) although the repository holds no code yet.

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
| `available` papers with a link from a PDF | 29 (arXiv 25, IEEE PDF 4) |
| `available` papers with a link from the GitHub search | 13 |
| `promised` papers with a link from a PDF / the GitHub search | 8 / 2 |
| `page_code` papers (code only on the project page) | 129 (124 cloned) |
| `available` papers with a repository link now (all sources) | 292 of 315 |
| … cloned and inspected | 283 |
| … linked, not cloned | 0 |
| … repository not found | 8 |
| Cloned `available` repositories with Docker in the README | 30 of 283 |
| … that need ROS (README) | 30 of 283 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Comprehensive Analysis of the Effects of Network Quality … | available | `UVA-DSA/telesurgery-qos-analysis` | IEEE PDF (scan) | cloned |
| Beyond Collision Cones: Dynamic Obstacle Avoidance for … | available | `tkkim-robot/safe_control` | arXiv (scan) | cloned |
| Beyond Domain Randomization: Event-Inspired Perception for … | available | `VittorioGiammarino/Eb-LAIfO` | arXiv (scan) | cloned |
| Bridging the Sim-to-Real Gap with multipanda_ros2: A … | available | `tenfoldpaper/multipanda_ros2` | IEEE PDF (scan) | cloned |
| CDF-Glove: A Cable-Driven Force Feedback Glove for … | available | `CDF-Glove/CDF-Glove` | GitHub search (checked by hand) | cloned |
| CFEAR-Teach-and-Repeat: Fast and Accurate Radar-only … | available | `TUM-PercInS/CFEAR-TR` | GitHub search (checked by hand) | cloned |
| COMPAct: Computational Optimization and Automated Modular … | available | `singhaman1750/COMPAct` | arXiv (scan) | cloned |
| CU-Multi: A Dataset for Multi-Robot Collaborative Perception | available | `arpg/CU-Multi` | arXiv (scan) | cloned |
| ClustViT: Clustering-based Token Merging for Semantic … | available | `DTU-PAS/clustvit` | arXiv (scan) | cloned |
| CoPlanner: An Interactive Motion Planner with … | available | `ruiguoz/Contingency-Diffusion-Planner` | GitHub search (checked by hand) | cloned |
| Fast Motion Planning for Non-Holonomic Mobile Robots via a … | available | `alexglzg/corridor_navigation` | arXiv (scan) | cloned |
| FineCycle: Towards a Full-Cycle Management Paradigm for … | available | `FINS-Fines/FineCycle` | GitHub search (checked by hand) | cloned |
| FineNav: A Versatile Framework Enhancing Ground Robot … | available | `FINS-Fines/FineNav` | GitHub search (checked by hand) | cloned |
| GATO: GPU-Accelerated and Batched Trajectory Optimization … | available | `a2r-lab/GATO` | arXiv (scan) | cloned |
| GaussianCaR: Gaussian Splatting for Efficient Camera-Radar … | available | `santimontiel/gaussiancar` | arXiv (scan) | cloned |
| How to Model Your Crazyflie Brushless | available | `Data-Science-in-Mechanical-Engineering/CrazyflieBrushJAX` | IEEE PDF (by hand) | cloned |
| Human Motion Intent Inferencing in Teleoperation Through a … | available | `namwob44/Psychic` | arXiv (scan) | cloned |
| I-FailSense: Towards General Robotic Failure Detection … | available | `clemgris/I-FailSense` | arXiv (by hand) | cloned |
| LEAR: Learning Edge-Aware Representations for … | available | `EasonChen99/LEAR` | arXiv (scan) | cloned |
| Octree Diffusion for Semantic Scene Generation and … | available | `XUJIAZHANG2002/Octree-Latent-Diffusion-for-Semantic-3D-Scene-Generation-and-Completion` | arXiv (scan) | cloned |
| Onion-LO++: An Adaptive and Degradation-Resistant … | available | `huashu996/Onion-LO-Plus` | GitHub search (checked by hand) | cloned |
| PersONAL: Towards a Comprehensive Benchmark for … | available | `ZiliottoFilippoDev/PersONAL` | arXiv (scan) | cloned |
| PinPoint3D: Fine-Grained 3D Part Segmentation from a Few … | available | `Quit123/PinPoint3D` | GitHub search (checked by hand) | cloned |
| PokeNet: Learning Kinematic Models of Articulated Objects … | available | `gupta-anmol99/Object-Kinematic-Modeling` | arXiv (by hand) | cloned |
| ROOM: A Physics-Based Continuum Robot Simulator for … | available | `iamsalvatore/room` | arXiv (by hand) | **not found** |
| Radio-based Multi-Robot Odometry and Relative Localization | available | `robotics-upo/mr-radio-localization` | IEEE PDF (scan) | cloned |
| SE(3)-LIO: Smooth IMU Propagation With Jointly Distributed … | available | `url-kaist/se3-lio` | GitHub search (checked by hand) | cloned |
| Safe Model Predictive Diffusion with Shielding | available | `cps-atlas/safe-mpd` | arXiv (scan) | cloned |
| SeFA-Policy: Fast and Accurate Visuomotor Policy Learning … | available | `RongXueZoe/SeFA` | arXiv (scan) | cloned |
| Semi-SMD: Semi-Supervised Metric Depth Estimation via … | available | `xieyuser/Semi-SMD` | arXiv (scan) | cloned |
| Simple Models, Real Swimming: Digital Twins for … | available | `srl-ethz/fishsim` | arXiv (by hand) | cloned |
| Sparse Variable Projection in Robotic Perception: … | available | `UMich-RobotExploration/variable-projection` | arXiv (scan) | cloned |
| Stream-to-Act: ROS 2 Native Token Streaming for Continuous … | available | `aveeslab/stream-to-act` | GitHub search (checked by hand) | cloned |
| TADPO: Reinforcement Learning Goes Off-road | available | `tadpo-algorithm/tadpo` | arXiv (scan) | cloned |
| Towards Adaptable Humanoid Control via Adaptive Motion … | available | `InternRobotics/AdaMimic` | arXiv (scan) | cloned |
| Towards Versatile Opti-Acoustic Sensor Fusion and … | available | `ivanacollg/stereosonar_camera_mapping` | GitHub search (checked by hand) | cloned |
| Twist2 : Scalable, Portable, and Holistic Humanoid Data … | available | `amazon-far/TWIST2` | GitHub search (checked by hand) | cloned |
| UCA-SLAM: Tightly Coupled Visual-LiDAR SLAM with DoF-wise … | available | `NKU16y/UCA_SLAM_open` | GitHub search (checked by hand) | cloned |
| Validation of Space Robotics in Underwater Environments … | available | `DISCOWER/space_validation` | arXiv (by hand) | cloned |
| Y-MAP-Net: Learning from Foundation Models for Real-Time, … | available | `FORTH-ICS-CVRL-HCCV/Y-MAP-Net` | GitHub search (checked by hand) | cloned |
| You Only Pose Once: A Minimalist’s Detection Transformer … | available | `pitin-ev/YOPO` | arXiv (by hand) | cloned |
| pRRTC: GPU-Parallel RRT-Connect for Fast, Consistent, and … | available | `CoMMALab/pRRTC` | arXiv (scan) | cloned |
| ABPolicy: Asynchronous B-Spline Flow Policy for Real-Time … | page_code | `teee000/ABPolicy-code` | project page (checked by hand) | cloned |
| ADM-DP: Adaptive Dynamic Modality Diffusion Policy through … | page_code | `Enyi-Bean/ADM_DP` | project page (checked by hand) | cloned |
| Active Tactile Exploration for Rigid Body Pose and Shape … | page_code | `DAIRLab/dair_pll` | project page (checked by hand) | cloned |
| AdapGrasp: A Stiffness and Grasp Affordance Dataset with a … | page_code | `Embodied-Soft-Intelligence/AdapGrasp` | project page (checked by hand) | cloned |
| AdaptPNP: Integrating Prehensile and Non-Prehensile Skills … | page_code | `nolann030628/AdaptPNP` | project page (checked by hand) | cloned |
| Adaptor: Advancing Assistive Teleoperation with Few-Shot … | page_code | `RainyRobo/Adaptor` | project page (checked by hand) | **not found** |
| Agile in the Face of Delay: Asynchronous End-to-End … | page_code | `HITSZ-MAS/Agile-Asynch-Nav` | project page (checked by hand) | cloned |
| Amplify: Actionless Motion Priors for Robot Learning from … | page_code | `pairlab/AMPLIFY` | project page (checked by hand) | cloned |
| Autonomous UAV–Quadruped Docking in Complex Terrains via … | page_code | `Asukajr/Autonomous-UAV-Quadruped-Docking` | project page (checked by hand) | cloned |
| Background Fades, Foreground Leads: Curriculum-Guided … | page_code | `wyhallenwu/FadeLead` | project page (checked by hand) | cloned |
| Beyond the Teacher: Leveraging Mixed-Skill Demonstrations … | page_code | `FocasLab/ICRA-IL-2026` | project page (checked by hand) | cloned |
| Bi-Adapt: Few-shot Bimanual Adaptation for Novel … | page_code | `isabella4444x/Biadapt` | project page (checked by hand) | cloned |
| CAVER: Curious Audiovisual Exploring Robot | page_code | `UT-Austin-RobIn/interactive_audio` | project page (checked by hand) | cloned |
| CEDex: Cross-Embodiment Dexterous Grasp Generation at … | page_code | `GeorgeWuzy/CEDex-Grasp` | project page (checked by hand) | cloned |
| COMPASS: Cross-embOdiment Mobility Policy via ResiduAl RL … | page_code | `NVlabs/COMPASS` | project page (checked by hand) | cloned |
| Cobalt: Crowdsourcing Robot Learning via Cloud-Based … | page_code | `pairlab/COBALT` | project page (checked by hand) | cloned |
| CoorGrasp: Coordinated Contact Control for Adaptive … | page_code | `ada-grasp-ctrl/ada-grasp-ctrl` | project page (checked by hand) | cloned |
| Cross-Embodiment Transfer via Behavior-Aligned … | page_code | `ajaysridhar0/barx` | project page (checked by hand) | cloned |
| DAGDiff: Guiding Dual-Arm Grasp Diffusion to Stable and … | page_code | `DAG-Diff/dual-arm-grasp-diffusion` | project page (checked by hand) | cloned |
| DRUM: Diffusion-based Raydrop-aware Unpaired Mapping for … | page_code | `miya-tomoya/drum` | project page (checked by hand) | cloned |
| DSPv2: Improved Dense Policy for Effective and … | page_code | `Selen-Suyue/DSPv2` | project page (checked by hand) | cloned |
| DYMO-Hair: Generalizable Volumetric DYnamics Modeling for … | page_code | `chengyzhao/HairCombSim` | project page (checked by hand) | cloned |
| DemoDiffusion: One-Shot Human Imitation Using Pre-Trained … | page_code | `demodiffusion/demodiffusion` | project page (checked by hand) | cloned |
| Dexterity from Smart Lenses: Multi-Fingered Robot … | page_code | `facebookresearch/AINA` | project page (checked by hand) | cloned |
| Diffusion-Based Low-Light Image Enhancement with Color and … | page_code | `casted/SCEM_code` | project page (checked by hand) | cloned |
| Disentangled Point Diffusion for Precise Object Placement | page_code | `lyuxinghe/TAX-DPD` | project page (checked by hand) | cloned |
| Dream2Flow: Bridging Video Generation and Open-World … | page_code | `KDharmarajanDev/Dream2Flow` | project page (checked by hand) | cloned |
| Dribble Master: Learning Agile Humanoid Dribbling through … | page_code | `Zhuoheng0910/DribbleMaster` | project page (checked by hand) | cloned |
| DriveCritic: Towards Context-Aware, Human-Aligned … | page_code | `Song-Jingyu/DriveCritic` | project page (checked by hand) | **not found** |
| EC3R-SLAM: Efficient and Consistent Monocular Dense SLAM … | page_code | `hulxgit/EC3R-SLAM` | project page (checked by hand) | cloned |
| EZREAL: Enhancing Zero-Shot Outdoor Robot Navigation … | page_code | `louiszengCN/EzReal` | project page (checked by hand) | cloned |
| EasyMimic: A Low-Cost Framework for Robot Imitation … | page_code | `Zt375356/EasyMimic-Project` | project page (checked by hand) | cloned |
| EveryDayVLA: A Vision-Language-Action Model for Affordable … | page_code | `everydayvla/EveryDayVLA` | project page (checked by hand) | cloned |
| Failure Identification in Imitation Learning via … | page_code | `CEA-LIST/FIDeL` | project page (checked by hand) | cloned |
| FindAnything: Open-Vocabulary and Object-Centric Mapping … | page_code | `ethz-mrl/OKVIS2-X` | project page (checked by hand) | cloned |
| ForSim: Stepwise Forward Simulation for Traffic Policy … | page_code | `CurryChen77/ForSim` | project page (checked by hand) | cloned |
| From Demonstrations to Safe Deployment: Path-Consistent … | page_code | `JulianBalletshofer/pacs-ros2` | project page (checked by hand) | cloned |
| GIFT: Generalizing Intent for Flexible Test-Time Rewards | page_code | `MIT-CLEAR-Lab/GIFT` | project page (checked by hand) | cloned |
| GSAT: Geometric Traversability Estimation using … | page_code | `sparolab/GSAT_Traversability` | project page (checked by hand) | cloned |
| GarmentPile++: Affordance-Driven Cluttered Garments … | page_code | `d-finite/GarmentPile2` | project page (checked by hand) | cloned |
| GaussianFormer3D: Multi-Modal Gaussian-based Semantic … | page_code | `lunarlab-gatech/GaussianFormer3D` | project page (checked by hand) | cloned |
| Generate, Transfer, Adapt: Learning Functional Dexterous … | page_code | `hxy-123/CorDex-Grasp` | project page (checked by hand) | cloned |
| HAND Me the Data: Fast Robot Adaptation via Hand Path … | page_code | `handretrieval/hand` | project page (checked by hand) | cloned |
| HetroD: A High-Fidelity Drone Dataset and Benchmark for … | page_code | `bob020416/DroneTrafficTools` | project page (checked by hand) | cloned |
| Hierarchical DLO Routing with Reinforcement Learning and … | page_code | `choicelab/DLORoute_Prompt` | project page (checked by hand) | cloned |
| History-Aware Visuomotor Policy Learning via Point Tracking | page_code | `rise-policy/HistRISE` | project page (checked by hand) | cloned |
| How Well do Diffusion Policies Learn Kinematic Constraint … | page_code | `lexifol/bimanual_diff_kinematic` | project page (checked by hand) | cloned |
| Hybrid Diffusion Policies with Projective Geometric … | page_code | `Apollo-Lab-Yale/hpga-dp` | project page (checked by hand) | cloned |
| IMPACT: Intelligent Motion Planning with Acceptable … | page_code | `yiyang0207/IMPACT` | project page (checked by hand) | cloned |
| JuggleRL: Mastering Ball Juggling with a Quadrotor via … | page_code | `thu-uav/JuggleRL_train` | project page (checked by hand) | cloned |
| KISS-IMU: Self-supervised Inertial Odometry with … | page_code | `sparolab/KISS-IMU` | project page (checked by hand) | cloned |
| KITE: Keyframe-Indexed Tokenized Evidence for VLM-Based … | page_code | `m80hz/kite` | project page (checked by hand) | cloned |
| KeySG: Hierarchical Keyframe-Based 3D Scene Graphs | page_code | `keysg-lab/KeySG` | project page (checked by hand) | cloned |
| Kinodynamic Task and Motion Planning using VLM-guided and … | page_code | `Minseo10/VLM-KTAMP` | project page (checked by hand) | cloned |
| LEGO: Latent-space Exploration for Geometry-aware … | page_code | `EndeavoringYoon/LEGO` | project page (checked by hand) | cloned |
| LISN: Language-Instructed Social Navigation with VLM-based … | page_code | `Social-Nav/tvss_nav` | project page (checked by hand) | cloned |
| LaViRA: Language-Vision-Robot Actions Translation for … | page_code | `NJU-R-L-Group-Embodied-Lab/lavira-code` | project page (checked by hand) | cloned |
| LeHome: A Simulation Environment for Deformable Object … | page_code | `lehome-official/lehome` | project page (checked by hand) | cloned |
| Learning Composable Skills by Discovering Spatial and … | page_code | `NeilNie/STACK` | project page (checked by hand) | **not found** |
| Learning Dexterous Manipulation with Quantized Hand State | page_code | `rise-policy/DQ-RISE` | project page (checked by hand) | cloned |
| Learning Geometry-Aware Nonprehensile Pushing and Pulling … | page_code | `Li-Yunshuang/GD2P` | project page (checked by hand) | cloned |
| Learning to Design Soft Hands using Reward Models | page_code | `Hakuna25/Learning_to_design_softhands` | project page (checked by hand) | cloned |
| M2oE: Modular Mixture of Experts for Multi-Morphology … | page_code | `RyuuChou17/isaaclab-multirobot` | project page (checked by hand) | cloned |
| MLA: A Multisensory Language-Action Model for Multimodal … | page_code | `ZhuoyangLiu2005/MLA` | project page (checked by hand) | cloned |
| Manual2Skill++: Connector-Aware General Robotic Assembly … | page_code | `crtie/Manual2SkillPP_official` | project page (checked by hand) | cloned |
| Mash, Spread, Slice! Learning to Manipulate Object States … | page_code | `priyankamandikal/sparta-robot` | project page (checked by hand) | cloned |
| Multimodal Knowledge Distillation for Egocentric Action … | page_code | `visinf/KARMMA` | project page (checked by hand) | cloned |
| NORM-Nav: Zero-Shot Mobile Robot Navigation with Natural … | page_code | `EI-Nav/NORM-Nav` | project page (checked by hand) | cloned |
| NaviGait: Navigating Dynamically Feasible Gait Libraries … | page_code | `dynamicmobility/navigait` | project page (checked by hand) | cloned |
| NaviTrace: Evaluating Embodied Navigation of … | page_code | `leggedrobotics/navitrace_evaluation` | project page (checked by hand) | cloned |
| NovaFlow: Zero-Shot Manipulation via Actionable Flow from … | page_code | `bdaiinstitute/NovaFlow` | project page (checked by hand) | cloned |
| OVerSeeC: Open-Vocabulary Costmap Generation from … | page_code | `ut-amrl/overseec` | project page (checked by hand) | cloned |
| Observer–Actor: Active Vision Imitation Learning with … | page_code | `kelthuzadyl/ObAct` | project page (checked by hand) | cloned |
| PCASim: Promptable Closed-loop Adversarial Simulation for … | page_code | `Zhenhaooo/PCASim` | project page (checked by hand) | cloned |
| PEEK: Guiding and Minimal Image Representations for … | page_code | `peek-robot/peek` | project page (checked by hand) | cloned |
| PaiP: An Operational Aware Interactive Planner for Unknown … | page_code | `Travelers-lab/operational_aware_planner` | project page (checked by hand) | cloned |
| PegasusFlow: Parallel Rolling-Denoising Score Sampling for … | page_code | `MasterYip/PegasusFlow` | project page (checked by hand) | cloned |
| Phys2Real: Fusing VLM Priors with Interactive Online … | page_code | `phys2real/phys2real` | project page (checked by hand) | cloned |
| Preference-Conditioned Reinforcement Learning for … | page_code | `nikitasarawgi/step-bpp` | project page (checked by hand) | cloned |
| Prepare Before You Act: Learning From Humans to Rearrange … | page_code | `ReSET2025Paper/ReSET` | project page (checked by hand) | cloned |
| Preventing Robotic Jailbreaking via Multimodal Domain … | page_code | `Mhackiori/J-DAPT` | project page (checked by hand) | cloned |
| Prior-Constrained Explorative Guidance for Generalization … | page_code | `rml-unist/PCEG-code` | project page (checked by hand) | cloned |
| Push Anything: Single- and Multi-Object Pushing From First … | page_code | `DAIRLab/dairlib` | project page (checked by hand) | cloned |
| Query-Based Adaptive Aggregation for Multi-Dataset Joint … | page_code | `arplaboratory/QAA` | project page (checked by hand) | cloned |
| RAVEN: Resilient Aerial Navigation via Open-Set Semantic … | page_code | `castacks/RAVEN` | project page (checked by hand) | cloned |
| RGS: Reflection-aware Gaussian Splatting via Learning … | page_code | `xiaobiaodu/RGS` | project page (checked by hand) | cloned |
| RL-augmented Adaptive Model Predictive Control for Bipedal … | page_code | `rl-augmented-mpc/IsaacLab4.5` | project page (checked by hand) | cloned |
| RM-RL: Role-Model Reinforcement Learning for Precise Robot … | page_code | `NTUMARS/RMRL` | project page (checked by hand) | cloned |
| ROPA: Synthetic Robot Pose Generation for RGB-D Bimanual … | page_code | `ropaaug/ROPA` | project page (checked by hand) | cloned |
| RadarSFD: Single-Frame Diffusion with Pretrained Priors … | page_code | `phi-lab-rice/RadarSFD` | project page (checked by hand) | cloned |
| Real-to-Sim Robot Policy Evaluation with Gaussian … | page_code | `kywind/real2sim-eval` | project page (checked by hand) | cloned |
| Reducing Oracle Feedback with Vision-Language Embeddings … | page_code | `uditaghosh/roved` | project page (checked by hand) | cloned |
| Reliable and Scalable Robot Policy Evaluation with … | page_code | `irom-princeton/rapid-policy-evaluation` | project page (checked by hand) | cloned |
| Residual Off-Policy RL for Finetuning Behavior Cloning … | page_code | `amazon-far/residual-offpolicy-rl` | project page (checked by hand) | cloned |
| Robo Eval: Where Robotic Manipulation Meets Structured and … | page_code | `Robo-Eval/RoboEval` | project page (checked by hand) | cloned |
| SCOOP’D: Learning Mixed-Liquid-Solid Scooping via Sim2Real … | page_code | `SresserS/SCOOPD_Codebase` | project page (checked by hand) | cloned |
| SVR-GS: Spatially Variant Regularization for Probabilistic … | page_code | `AshkanTaghipour/SVR-GS` | project page (checked by hand) | cloned |
| ScheduleStream: Temporal Planning with Samplers for … | page_code | `NVlabs/ScheduleStream` | project page (checked by hand) | cloned |
| Searching in Space and Time: Unified Memory-Action Loops … | page_code | `ut-amrl/STAR` | project page (checked by hand) | cloned |
| ShapeForce: Low-Cost Soft Robotic Wrist for Contact-Rich … | page_code | `nolann030628/ShapeForce` | project page (checked by hand) | cloned |
| Sight Over Site: Perception-Aware Reinforcement Learning … | page_code | `jvw01/sight-over-site` | project page (checked by hand) | cloned |
| SignBot: Learning Human-to-Humanoid Sign Language … | page_code | `qiaoguanren/Signbot` | project page (checked by hand) | cloned |
| Sim2real Image Translation Enables Viewpoint-Robust … | page_code | `jmcoholich/mango-release` | project page (checked by hand) | cloned |
| SlotVLA: Towards Modeling of Object-Relation … | page_code | `slot-vla/slot-vla` | project page (checked by hand) | cloned |
| SoftMimicGen: A Data Generation System for Scalable Robot … | page_code | `NVlabs/SoftMimicGen` | project page (checked by hand) | cloned |
| StreamVLN: Streaming Vision-and-Language Navigation via … | page_code | `OpenRobotLab/StreamVLN` | project page (checked by hand) | cloned |
| Strive: Structured Representation Integrating VLM … | page_code | `igzat1no/STRIVE` | project page (checked by hand) | cloned |
| TIGeR: Tool-Integrated Geometric Reasoning in … | page_code | `hany01rye/tiger` | project page (checked by hand) | cloned |
| Tactile Hide and Seek: Bimanual Object Blind Search and … | page_code | `tactile-hide-and-seek/THAS` | project page (checked by hand) | cloned |
| Task Generalization with Pathwise Conditioning of Gaussian … | page_code | `AdrianPrados/GaussianPathwiseLfD` | project page (checked by hand) | cloned |
| The Better You Learn, The Smarter You Prune: Towards … | page_code | `LiAutoAD/LightVLA` | project page (checked by hand) | cloned |
| The Robot’s Inner Critic: Self-Refinement of Social … | page_code | `LimJiyu99/crisp-robot-behavior` | project page (checked by hand) | cloned |
| The Temporal Trap: Entanglement in Pre-Trained Visual … | page_code | `tsagkas/pvrobo` | project page (checked by hand) | cloned |
| Track Any Motions under Any Disturbances | page_code | `GalaxyGeneralRobotics/OpenTrack` | project page (checked by hand) | cloned |
| TrajBooster: Boosting Humanoid Whole-Body Manipulation via … | page_code | `jiachengliu3/OpenTrajBooster` | project page (checked by hand) | cloned |
| TranTac: Leveraging Transient Tactile Signals for … | page_code | `yourname/TranTac` | project page (checked by hand) | **not found** |
| TransDexNet: An End-to-end Motion Retargeting Network with … | page_code | `joyyyy-gaint/TransDexNet` | project page (checked by hand) | cloned |
| UltraHiT: A Hierarchical Transformer Architecture for … | page_code | `LeapLabTHU/UltraHiT` | project page (checked by hand) | cloned |
| Uncertainty-Aware Vision-based Risk Object Identification … | page_code | `HCIS-Lab/CRTP` | project page (checked by hand) | cloned |
| Unified Humanoid Fall-Safety Policy from A Few … | page_code | `LeCAR-Lab/FIRM` | project page (checked by hand) | **not found** |
| V-MORALS: Visual Morse Graph-Aided Estimation of Regions … | page_code | `slurm-lab-usc/V-MORALS` | project page (checked by hand) | cloned |
| VFP: Variational Flow-Matching Policy for Multi-Modal … | page_code | `zql-kk/FlowPolicy` | project page (checked by hand) | cloned |
| ViTaS: Visual Tactile Soft Fusion Contrastive Learning for … | page_code | `SkyRainWind/ViTaS` | project page (checked by hand) | cloned |
| Viability-Preserving Passive Torque Control | page_code | `zhang-zizhe/VPP-TC` | project page (checked by hand) | cloned |
| Viper: Verifiable Imitation Learning Policy for Efficient … | page_code | `Cheng122/Viper` | project page (checked by hand) | cloned |
| VividFace: Real-Time and Realistic Facial Expression … | page_code | `lipzh5/VividFace` | project page (checked by hand) | cloned |
| Volumetric Ergodic Control | page_code | `MurpheyLab/vec` | project page (checked by hand) | cloned |
| WideDepth: Millimeter-Accurate Benchmark for Fisheye Depth … | page_code | `IlyaInd/widedepth` | project page (checked by hand) | cloned |
| World Model Failure Classification and Anomaly Detection … | page_code | `autoinspection-classification/GaugeFailClassification` | project page (checked by hand) | cloned |
| CMoE: Contrastive Mixture of Experts for Motion Control … | promised | `Hoshi-No-Ai/CMoE` | arXiv (by hand) | cloned |
| Enhancing Vision-Based Policies with Omni-View and … | promised | `xiaowei1015/robot-kd` | arXiv (scan) | cloned |
| Learning Collision-free Object Goal Pushing for Quadruped … | promised | `gabrilai3/ICRA2026-Object-Push-Safe-Corridor` | IEEE PDF (scan) | cloned |
| Learning Visuomotor Policy for Multi-Robot Laser Tag Game | promised | `woodyhaki/laser-tag` | arXiv (scan) | cloned |
| MotionTrans: Human VR Data Enable Motion-Level Learning … | promised | `michaelyuancb/motiontrans` | arXiv (by hand) | cloned |
| Multi-Robot Trajectory Planning via Constrained Bayesian … | promised | `AiRLab-UNO/STLcBoT-KCBS` | arXiv (by hand) | cloned |
| Re-MAE: Rethinking Masked Autoencoders towards … | promised | `JH-Research/Re-MAE` | IEEE PDF (scan) | cloned |
| Relative Position Matters: Trajectory Prediction and … | promised | `LogosIntelligenceLab/Polaris` | GitHub search (checked by hand) | cloned |
| Rethinking the Practicality of Vision-language-action … | promised | `OpenHelix-Team/LLaVA-VLA` | arXiv (scan) | cloned |
| SRCF-UAV: Sparse Radar-Camera Fusion for 3D UAV Detection | promised | `zhaoyiming/SRCF-UAV` | GitHub search (checked by hand) | cloned |

## Code links in the full text (2026-12-14)

The arXiv versions of all 1,874 ICRA 2026 papers were looked up (`pipeline/find_arxiv.py`; 1,171 found,
files in `../../inbox/arxiv_conf2026/`) and their full text scanned for repository links with the rules of
`pipeline/scan_pdfs.py` (before the References section, scored by the sentence that leads to the link).
780 of the 1,171 papers are not in this folder (their IEEE abstract does not mention code); the scan
picked a link in 79 of them, and every pick was read in context. The 74 papers whose full text links
their own code are listed in `fulltext_code.csv`. The 99 papers with candidate links but no clear pick
were not used (as for RA-L).

An IEEE Xplore full-text search for "github" (export and lists in `../../inbox/ieee_fulltext/`) returned
150 ICRA 2026 papers not in this folder: 114 have an arXiv version (25 of them are among the 74), and the
IEEE PDFs of the other 36 were downloaded by hand (`pdfs/`, local only) and read: 22 link their own code
(`../../inbox/ieee_fulltext/ICRA_2026_ieee_scan.csv` has the decision for each). These 96 papers are added
by step 1d (`pipeline/add_fulltext_code.py`) with code status **`fulltext_code`** and link source
`arxiv_fulltext` (74) or `ieee_fulltext` (22). Like the `page_code` and `paper_code` papers, they are not
counted in the tables above.

| | Papers |
|---|---|
| ICRA 2026 papers / with an arXiv version | 1,874 / 1,171 |
| … not in this folder | 780 |
| … … link picked by the scan | 79 |
| … … added: own code linked in the arXiv version | 74 |
| … … not added | 5 |
| … not in this folder, returned by the full-text search, IEEE PDF read | 36 (22 added) |
| Added (`fulltext_code`) | 96 |
| … cloned and inspected | 91 (Docker 5 + 1 `dependency`; ROS 16 + 1 `optional`; pixi 2) |
| … repository not found (not published yet) | 5 |
| … forked into OpenSourceRoboticsRepos | 90 (not the empty `YangDL-BEIHANG/EventFrameFlow`) |

Five links were rejoined by hand where the PDF breaks them across lines (for example
`TSummersLab/gcspy-precedence-specifications`, `acfr/emerging_barrier_mbd`, `LanWu076/disflow_ros2`); for
`IntelligentControlSystems/l4acados` the code footnote was taken, not the GitLab link next to it, which
holds the experiment data and video. Not added: a dataset (`UMich-BipedLab/Digit_Fall_Prediction_Dataset`),
a video-only repository (`TUM-AVS/ICRA2026_Drifting_in_the_future`), the BOP datasets on Hugging Face, and
others' code (nuPlan's devkit; Scan Context and evalio, used by COSMO-Bench). Not found:
`mgoarin7363/GATP`, `StephenYing/Action`, `Tiwari-Pranav/ghost-In-the-Arm`,
`AutonomousFieldRoboticsLab/Mapping_Pamir_Software`. Docker and ROS matches reviewed by hand: `curation.py`
(`boschresearch__GRACE` Docker `dependency`, `denglinc__legged_estimation` ROS `optional`,
`LanWu076__disflow_ros2` ROS 2). Step 2 also found a repository on the project page of one `available`
paper whose page had not been fetched before (`MLDXY/VLA-long-tail`, 11696842).

From the 36 IEEE PDFs (2026-12-14), not added: 11 papers that link only a project page (`github.io`), a
dataset (`JEDominguezVidal/human_force_prediction_extended_dataset`), "additional data" with results
(`less-lab-uva/m4pc`) and a library the method uses (ProxSuite). Added with a note: the authors'
laboratory ROS 2 platform (`JunchenWang/ros2_robot_control`), robot workspace (`KIT-IRS/Roberto`) and
ergodic search implementation (`PlanetaryRobotics/ergodic-search`), each named as what the method was
built on. Two links were rejoined by hand (`MerlinLaboratory/DynDLO_Learning_Based_Trajectory_Planning_for_Dynamic_Robotic_Manipulation_of_DLOs`;
`ecmpurlsg/Enhancing-Classical-Motion-Planners-Using-RL-with-Safety-Guarantees`, whose hyphen the line
break drops). `qiyuan53/NCL` and `hhhaaaa/FR-CDNet` hold only a README and `YangDL-BEIHANG/EventFrameFlow`
is empty ("will be released"); `alextarvo/cosarad` does not exist (the authors' `alextarvo/cossad` is
the code of a later ICPR 2026 paper, so it was not used). Docker and ROS matches reviewed by hand:
`curation.py` (`KIT-IRS__Roberto` Docker `yes`, its own container run with Podman;
`cviss-lab__3dgs-holoinspector` ROS 1; `aralab-unr__Autonomous-Balloon` ROS 2).

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2026_code_available.csv` | The 583 rows (315 `available`, 40 `promised`, 3 `data_only`, 129 `page_code`, 96 `fulltext_code`), with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `fulltext_code.csv` | The 96 papers whose full text (74 arXiv versions, 22 IEEE PDFs) links their own code (step 1d; doi, code_url, note, source) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (53 GB in all, 20 of them for `promised` papers; not meant to be committed) |
