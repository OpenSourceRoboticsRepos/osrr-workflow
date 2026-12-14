# IROS 2026: papers with available source code

This folder finds the papers of the *2026 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2026: the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 7 files,
1,592 papers, no duplicate DOIs). IROS 2025 had 1,992 papers, so the export was checked for
completeness: all 1,592 rows were added to Xplore on the same date (23 November 2026), and
the gaps in the page numbering are smaller than IROS 2025's. The export looks complete;
IROS 2026 simply has fewer papers.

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

Each step adds columns to `IROS_2026_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (2026-11-26); no generic rule was changed for it.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "Code and
  additional material at <URL>" now counts, which adds the directional-constraints safe RL
  paper (website repository `paolo-magliano/directional_atacom`).
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 40 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, and all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** "prevent their simultaneous implementation"
  (control, not code), a dataset paper ("enabling easy implementation and evaluation in
  future research", A2RL Vmax) and a baseline evaluation ("We provide implementation and
  evaluation for off-the-shelf …").
- **Added (`OPEN_SOURCE_OWN`, 14 sentences):** papers that call their own system
  open-source, such as the LOTUSim maritime simulator, an open-source ROS 1/2 package, the
  MVP-Tac firmware, PropHand, CognitiveDroneBench, GRACE and RIX. Following IROS 2025,
  open-source robot platforms were included; datasets, other people's hands or legs, and
  LLMs were not.
- **Website picks:** the doubtful picks (VolumeDP, RTFF_Policy, CognitiveDrone,
  multi-robot-mpc) were checked against the page text and kept. VolumeDP's pick,
  `ZTX2021/LIBERO_openvla`, doesn't exist and is recorded as not found.
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote` before
  cloning. One was corrected: `http://github.com/HITSZ-NRSL/RefineNet` → `https://…`, so
  that it matches the cloned repository.
- **Docker and ROS (`DOCKER_MANUAL` and `ROS_MANUAL` in `curation.py`):** see the notes
  under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,592 |
| Abstract mentions code availability | **240** (15%) |
| `available` | 197 |
| `promised` | 40 |
| `data_only` | 3 |

### Repositories for the 197 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 105 |
| Repository found on the project website (48 of the 59 websites checked) | 48 |
| No repository URL (no link at all, or the website has none) | 44 |
| **Cloned** | **145** (21 GB) |
| Repository not found | 8 |

The 8 repositories that don't exist publicly: `ZTX2021/LIBERO_openvla`,
`3dv-casia/HiSfM`, `Junzhou-Chen/ST_Merge`, `jiajun344/TrajPred-…` (the name is cut at
GitHub's 100-character limit, and the owner has no TrajPred repository),
`flowtouch/flowtouch`, `aniruddhsikdar1/CoLoRA`, `AICPS/HydraCollab` and
`Son4ta/StageNav`. None of the owners has a similarly named repository.

`seouchoikr/AutomateOptics` holds no code, only a README and about 2 GB of GIFs and
videos. A full clone failed three times on a dropped connection, so it was cloned
without the `gifs/` and `mp4/` folders (`git clone --filter=blob:limit=1m --sparse`).
This doesn't affect any result, because those folders contain only media.

Of the 59 websites, 1 was a 404, 1 failed to connect and 9 had no code link.

### Docker (145 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **14** (10%) |
| `dependency` | 3 (llm-pddlstream: Drake image; humembr: pgvector database; chat2scenic: Milvus) |
| `no` | 127 |
| `no_readme` | 1 |

- **11 of the 14 include their own Dockerfile.** The other 3: robot_rl (a dev container
  for the hardware interface), nmoma (a published image) and neverwhere (an environment
  under `neverwhere_envs/docker`, which `own_docker` doesn't count as top-level).
- **1 more repo has its own Docker files that the README doesn't mention:**
  IsaacLab-HARL. Counting it, 15 repos (10%) come with Docker files of some kind.
- Set to `no` by hand: tasc (only an `AM_I_DOCKER` environment variable).

### ROS (145 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **13** (9%) |
| `optional` | 5 |
| `no` | 126 |
| `no_readme` | 1 |

- **Version of the 13:** ROS 1 in 7 (SSL-Semantic-NBV, What-is-my-robot-thinking, FaIS,
  rheos, nmoma, the CognitiveDrone data collector, Chain-SLAM), ROS 2 in 5 (SyncSBC,
  Placeability, target_protection, AION, FAR-LIO) and both in 1 (ART-VS: ROS 1 for the
  simulation benchmark, ROS 2 on the real robot).
- **`optional` (set by hand):** ROS only for deployment on the robot, the hardware or an
  extra mode: qdtraj, tensegrity-gelfoot, robot_rl ("ROS2 is NOT a dependency"), tasc
  (teleoperation through moveit_servo) and rl_for_curobo (the asynchronous mode).
- **Set to `no` by hand:** RVN-Bench, which only uses the ROS occupancy-map file format.
- **ROS packages the README doesn't mention:** 4 repos contain `package.xml` files without
  the README requiring ROS (LAG-IO, CDE, vlsa-aegis, DR-CBF).

### pixi

No repository uses pixi as its own install method. `kappel/qdtraj_public_source_code` has
a pixi environment in `other_pkgs/qd_pixi_env/`, and its README mentions pixi.
`andvg3/eVGGT` bundles VGGT, whose `pyproject.toml` has a `[tool.pixi]` table.

### Repositories of the 40 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 16 |
| **Cloned** | **15** (499 MB) |
| of which hold no code yet (only a README, licence or images) | 4 |
| Repository not found | 1 (`vision4robotics/DSTD`) |

- **No code yet:** `mylwx/OccNL`, `haidongwang96/SEHN`, `LParsee/SeaSIG`, `GL-ZHU925/PanoAffordanceNet`.
- **ROS in the README (3):** `Robotics-STAR-Lab/C2-Explorer` (ROS 1), `lisushang87/HaptiLink` (ROS 2), `FastNav1/FastNav` (ROS 1 and 2).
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
| `available` papers with a link from a PDF | 26 (arXiv 22, IEEE PDF 4) |
| `available` papers with a link from the GitHub search | 7 |
| `promised` papers with a link from a PDF / the GitHub search | 7 / 4 |
| `page_code` papers (code only on the project page) | 58 (57 cloned) |
| `available` papers with a repository link now (all sources) | 186 of 197 |
| … cloned and inspected | 177 |
| … linked, not cloned | 0 |
| … repository not found | 9 |
| Cloned `available` repositories with Docker in the README | 19 of 177 |
| … that need ROS (README) | 20 of 177 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Generative Partially Specified Finite State Machine … | available | `CollaborativeRoboticsLab/gpsfsm-2026` | IEEE PDF (scan) | cloned |
| An Open-Source Robotics Research Platform for Autonomous … | available | `nct-tso-robotics/surgical-robot-testbed` | arXiv (by hand) | cloned |
| BronchoTop: Bronchoscopy Navigation via RGB-Only … | available | `ropertunizar/bronchotop` | GitHub search (checked by hand) | cloned |
| Calousel: Extrinsic Calibration of Non-overlapping … | available | `Isornorphism/calousel` | arXiv (scan) | cloned |
| CoLI: A Reproducible Platform for Continuum Robot Learning … | available | `TangRobot/CoLI` | arXiv (by hand) | cloned |
| DM3-Nav: Decentralized Multi-Agent Multimodal Multi-Object … | available | `Multi-Agent-Robotics-and-Autonomy-Lab/DM3_Nav` | GitHub search (checked by hand) | cloned |
| FIRE-LIVWO: Robust LiDAR-Inertial-Visual-Wheel Odometry … | available | `KJ-Falloutlast/FIRE-LIVWO` | arXiv (scan) | cloned |
| Fast-BEV++: Fast by Algorithm, Deployable by Design | available | `ymlab/advanced-fastbev` | arXiv (scan) | cloned |
| Function-based Parametric Co-Design Optimization of … | available | `aminmirz/HandCDO` | arXiv (by hand) | cloned |
| Fusion-Poly: A Polyhedral Framework Based on … | available | `K544-AD/Fusion-Poly` | arXiv (scan) | cloned |
| GLAM-SLAM: Real-time Gaussian Large-scale Mapping via Flow … | available | `pmermigkas/GLAM-SLAM` | arXiv (scan) | cloned |
| GRACE: A Tunable Metric Unifying Accuracy and Efficiency … | available | `tohoku-nlp/grace` | IEEE PDF (scan) | cloned |
| GS-CPE: Unified 6-Degree-of-Freedom Camera Pose Estimation … | available | `cviss-lab/GS-CPE` | arXiv (scan) | **not found** |
| HJCD-IK: GPU-Accelerated Inverse Kinematics through … | available | `a2r-lab/HJCD-IK` | arXiv (scan) | cloned |
| HapticVLA: Contact-Rich Manipulation via … | available | `Advanced-Robotic-Manipulation/crab` | GitHub search (checked by hand) | cloned |
| IMPRINT: Image-Conditioned Query Enrichment for Long-Tail … | available | `JelinR/IMPRINT` | arXiv (scan) | cloned |
| LOTUSim: Multi-Domain Simulator for Marine Robotics | available | `naval-group/LOTUSim` | arXiv (scan) | cloned |
| Language-Guided Representation Learning for Robust … | available | `Mashood3624/Language_Tactile` | arXiv (by hand) | cloned |
| MS-AIS: Multi-Sensor Autonomous Inspection System | available | `aralab-unr/MS_AIS` | IEEE PDF (scan) | cloned |
| MoRE: Mixture of Residual Experts for Learning Multiple … | available | `TeleHuman/MoRE` | GitHub search (checked by hand) | cloned |
| NeuroSymLand: Neuro-Symbolic Landing-Site Assessment for … | available | `Janus117/NeuroSymbolicLand` | arXiv (scan) | cloned |
| No Adaptation Without Observation: … | available | `linlianjiang/noob` | arXiv (by hand) | cloned |
| Probabilistic Joint Calibration of Camera, LiDAR, Radar, … | available | `UniBwTAS/sensor_calib_tas` | IEEE PDF (scan) | cloned |
| PropHand: A Force-Aware Open-Source Dexterous Robot Hand | available | `CMUxilinzhang/prophand` | GitHub search (checked by hand) | cloned |
| Quality-Adaptive Multi-UAV 3D Reconstruction with Sparse … | available | `Chroma-CITI/QUARTZ` | arXiv (scan) | cloned |
| RigPI: Dynamic Parameter Identification of Rigid Body via … | available | `Eigenoperator/RigPI` | GitHub search (checked by hand) | cloned |
| RobotFD: GPU-Accelerated Fréchet Distance for Robot Path … | available | `ZhehuYuan/RobotFD` | GitHub search (checked by hand) | cloned |
| Robust and Efficient MuJoCo-based Model Predictive Control … | available | `chen-dylan-liang/wasp-differentiated-mujoco` | arXiv (scan) | cloned |
| SVIn+: Multi-Modal Framework for Robust Underwater State … | available | `cmburgul/SVIn-Plus` | arXiv (by hand) | cloned |
| Safe Execution of RL Policies via Acceleration-based … | available | `safe-rl-qp/safe-rl-qp-mc-rtc-superbuild` | arXiv (by hand) | cloned |
| TIDY: Thermal Infrared Image Denoising via Wavelet Domain … | available | `williamrheeth/TIDY` | arXiv (scan) | cloned |
| TrackDeform3D: Markerless and Autonomous 3D Keypoint … | available | `roahmlab/trackDeform3D-core-tracking` | arXiv (scan) | cloned |
| Which Reconstruction Model Should a Robot Use? Routing … | available | `scout-model-routing/scout` | arXiv (by hand) | cloned |
| ACLM: ADMM-Based Distributed Model Predictive Control for … | page_code | `GTLIDAR/aclm_workspace` | project page (checked by hand) | cloned |
| Assistance Without Interruption: A Benchmark and LLM-based … | page_code | `Cognition2Action-Lab/NIABench` | project page (checked by hand) | cloned |
| Attentive Feature Aggregation or: How Policies Learn to … | page_code | `tsagkas/pvrobo` | project page (checked by hand) | cloned |
| BEACON: Language-Conditioned Navigation Affordance … | page_code | `HsinyuG/BEACON` | project page (checked by hand) | cloned |
| Beyond Visual Grasping: Benchmarking Complex Grasping from … | page_code | `airvlab/GCABench` | project page (checked by hand) | cloned |
| CEER: Compliant End-Effector and Root Control as a Unified … | page_code | `ee-root-compliance/hiearchical_compliance` | project page (checked by hand) | cloned |
| CONTACT: CONtact-aware TACTile Learning for Robotic … | page_code | `AdeeshDesai/CONTACT` | project page (checked by hand) | cloned |
| CRAFT: Video Diffusion for Bimanual Robot Data Generation | page_code | `craftaug/craft` | project page (checked by hand) | cloned |
| ColoACT: Multi-Cue Action Chunking for Smooth Autonomous … | page_code | `Adamhu1/ColoACT_code` | project page (checked by hand) | cloned |
| DeeperRadar: End-to-End MIMO Radar Design and Multi-Modal … | page_code | `egoldensh/DeepeRadar` | project page (checked by hand) | cloned |
| DexFIT: Force Informed Transfer for Dexterous Manipulation … | page_code | `JayLee00/Dex-FIT` | project page (checked by hand) | cloned |
| DexViTac: Collecting Human Visuo-Tactile-Kinematic … | page_code | `xitong-c/DexViTac_Code` | project page (checked by hand) | cloned |
| EndoMD-SLAM: Endoscopic Gaussian Splatting SLAM under … | page_code | `phai-lab/EndoMD-SLAM` | project page (checked by hand) | cloned |
| EquiBim: Learning Symmetry-Equivariant Policy for Bimanual … | page_code | `ZhangZhiyuanZhang/lerobot-equibim` | project page (checked by hand) | cloned |
| FDC-MPPI: Fast Disturbance-Compensated MPPI for Onboard … | page_code | `LangCode-hub/FDC-MPPI` | project page (checked by hand) | cloned |
| FLUX: Accelerating Cross-Embodiment Generative Navigation … | page_code | `Zeying-Gong/FLUX` | project page (checked by hand) | cloned |
| From Local Corrections to Generalized Skills: Improving … | page_code | `VT-Collab/memo` | project page (checked by hand) | cloned |
| GAIDE: Graph-based Attention Masking for Spatial- and … | page_code | `DavoodSZ/GAIDE` | project page (checked by hand) | cloned |
| GeoVLA: Empowering 3D Representations in … | page_code | `linsun449/geovla.code` | project page (checked by hand) | cloned |
| HA-VLN 2.0 : An Open Benchmark and Leaderboard for … | page_code | `F1y1113/HA-VLN` | project page (checked by hand) | cloned |
| HANDFUL: Sequential Grasp-Conditioned Dexterous … | page_code | `handful-dex/HANDFUL` | project page (checked by hand) | cloned |
| Heterogeneous Robot Collaboration in Unstructured … | page_code | `KumarRobotics/SPINE-HT` | project page (checked by hand) | cloned |
| Hydra++: Real-Time Hierarchical 3D Scene Graph … | page_code | `MIT-SPARK/Hydra` | project page (checked by hand) | cloned |
| ImagiNav: Scalable Embodied Navigation via Generative … | page_code | `J1dan/ImagiNav-release` | project page (checked by hand) | cloned |
| LAGO Policy: Latency-Aware Asynchronous Diffusion Policies … | page_code | `Robotics-STAR-Lab/LAGO-Policy` | project page (checked by hand) | cloned |
| LagMemo: Language 3D Gaussian Splatting Memory for … | page_code | `weekgoodday/LagMemo` | project page (checked by hand) | cloned |
| Learning Tactile-Aware Quadrupedal Loco-Manipulation … | page_code | `PokuangZhou/tactile-aware-quadrupedal-loco-manipulation` | project page (checked by hand) | cloned |
| MTD-Map: Single-Stage Long-Term LiDAR Map Maintenance … | page_code | `Taeyoung96/mtd_map` | project page (checked by hand) | cloned |
| Memory Over Maps: 3D Object Localization Without … | page_code | `RuiZhou-cn/memory-over-maps` | project page (checked by hand) | cloned |
| MuxGel: Simultaneous Dual-Modal Visuo-Tactile Sensing via … | page_code | `zhixianhu/muxGel` | project page (checked by hand) | cloned |
| NavTrust: Benchmarking Trustworthiness for Embodied … | page_code | `tasl-lab/NavTrust` | project page (checked by hand) | cloned |
| Navigating the Proximity-Safety Balance: Constraint … | page_code | `tasl-lab/nav-ps-balance` | project page (checked by hand) | cloned |
| NoContactNoWorries: Estimating Contact through Vision and … | page_code | `soham2560/NoContactNoWorries` | project page (checked by hand) | cloned |
| OGM-CBF: Occupancy Grid Map-based Control Barrier Function … | page_code | `tau-alma/OGM-CBF` | project page (checked by hand) | cloned |
| PREFAIL: Identifying Precursors to Failures in Robotic … | page_code | `zshanggu/PREFAIL` | project page (checked by hand) | cloned |
| PRISM: Precision and contact-rich Real-world Industrial … | page_code | `Tengbo-Yu/PRISM` | project page (checked by hand) | cloned |
| PROTEA: Securing Robot Task Planning and Execution | page_code | `PROTEA-Secure/defense_protea` | project page (checked by hand) | cloned |
| PixelLoop: Shortcut Topological Navigation with … | page_code | `sarthakchittawar/pixelloop` | project page (checked by hand) | cloned |
| Preserving Guidance in Cost-Volume Retrieval under Extreme … | page_code | `jinsuyoo/graft-stereo` | project page (checked by hand) | cloned |
| Prox-Nav: Constrained Reinforcement Learning for Safe … | page_code | `ralyassi/SocialNav` | project page (checked by hand) | cloned |
| QTac: Quantitative Robotic Grasping with Tactile Sensing | page_code | `Kibry-spin/open-QTac` | project page (checked by hand) | cloned |
| RadLoc: Radar-based 3-DoF Global Localization via Fast, … | page_code | `sparolab/RadLoc` | project page (checked by hand) | cloned |
| Red-Teaming Vision-Language-Action Models via Quality … | page_code | `qdigvla/Q-DIG` | project page (checked by hand) | cloned |
| RoboDream: Compositional World Models for Scalable Robot … | page_code | `Jay-Ye/RoboDream` | project page (checked by hand) | cloned |
| SKooP: Symmetric Koopman Predictions for Faster and More … | page_code | `evelyd/SymmetricKoopmanPredictions` | project page (checked by hand) | cloned |
| SRMP: Search-Based Robot Motion Planning Library | page_code | `imishani/srmp-docs` | project page (checked by hand) | cloned |
| Safe Consensus of Cooperative Manipulation with … | page_code | `ZSMandreas/Safe-Consensus-with-Hierarchical-ET-CBF` | project page (checked by hand) | cloned |
| Safe-Night VLA: Seeing the Unseen via Thermal-Perceptive … | page_code | `Thisanwerss/Safe-Night-VLA` | project page (checked by hand) | cloned |
| SpatialAnt: Autonomous Zero-Shot Robot Navigation via … | page_code | `IMNearth/Spatial-X` | project page (checked by hand) | cloned |
| StageCraft: Execution Aware Mitigation of Distractor and … | page_code | `prabinrath/primitive_actions` | project page (checked by hand) | cloned |
| TIMID: Time-Dependent Mistake Detection in Videos of Robot … | page_code | `ropertunizar/TIMID` | project page (checked by hand) | cloned |
| TactileReflex: Noise-Statistics-Driven Vision-Tactile … | page_code | `shayfeng/tactile-reflex-open-source` | project page (checked by hand) | cloned |
| Towards Capability-Aware Traversability Navigation for … | page_code | `EESC-LabRoM/capability-aware-traversability` | project page (checked by hand) | cloned |
| TransCurriculum: Multi-Dimensional Curriculum Learning for … | page_code | `prakharmishra27/TransCurriculum` | project page (checked by hand) | cloned |
| Unified Visuomotor Targets: Supervising VLAs Beyond … | page_code | `DeFisch/UVT` | project page (checked by hand) | cloned |
| Unsupervised Discovery of Failure Taxonomies from … | page_code | `phoenixrider12/failure_clustering` | project page (checked by hand) | cloned |
| Vectorizing Projection in Manifold-Constrained Motion … | page_code | `CoMMALab/McVAMP` | project page (checked by hand) | cloned |
| What’s Hidden Matters: Identifying Planning-Critical … | page_code | `pages/auth` | project page (checked by hand) | **not found** |
| Boundary-by-Mask: Few-Shot Instance Segmentation with … | promised | `YutakaYoshinaga/BoundaryByMask` | GitHub search (checked by hand) | cloned |
| LLaDA-VLA: Vision Language Diffusion Action Models | promised | `wenyuqing/LLaDA-VLA` | arXiv (by hand) | cloned |
| Latent-Centroid Steering: Single-Pass Classifier-Free … | promised | `codingmlinprocess/LCS` | arXiv (scan) | cloned |
| LooperMuscle: Fast and Stable Learning of Humanoid … | promised | `LooperMuscle/Code` | arXiv (by hand) | cloned |
| NGPS: GPS-Denied Aerial Geo-Localization and 2.5D … | promised | `snktshrma/ngps_flight` | arXiv (by hand) | cloned |
| ODeform: Learning Continuous 4D Motion for Shape … | promised | `danivelikova/odeform` | arXiv (scan) | cloned |
| OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation … | promised | `Robotics-STAR-Lab/OnFly` | arXiv (scan) | cloned |
| PanoGS-SLAM: Panoramic 3D Gaussian Splatting SLAM | promised | `yongxuqixiang/PanoGS-SLAM` | GitHub search (checked by hand) | cloned |
| RCG: Safety-Critical Scenario Generation for Robust … | promised | `cmubig/RCG` | GitHub search (checked by hand) | cloned |
| REAL: Robust Extreme Agility via Spatio-Temporal Policy … | promised | `JIAlonglong/REAL` | arXiv (by hand) | cloned |
| SemanticFlow: A Self-Supervised Framework for Joint Scene … | promised | `YQChen8/SemanticFlow` | GitHub search (checked by hand) | cloned |

## Code links in the full text (2026-12-14)

The arXiv versions of all 1,578 IROS 2026 papers were looked up (`pipeline/find_arxiv.py`; 897 found,
files in `../../inbox/arxiv_conf2026/`) and their full text scanned for repository links with the rules of
`pipeline/scan_pdfs.py`. 666 of the 897 papers are not in this folder (their IEEE abstract does not
mention code); the scan picked a link in 67 of them, and every pick was read in context: 61 link their own
code. An IEEE Xplore full-text search for "github" (export and lists in `../../inbox/ieee_fulltext/`)
returned 141 IROS 2026 papers not in this folder; 100 have an arXiv version, and the IEEE PDFs of the
other 41 were downloaded by hand (`pdfs/`, local only) and read: 16 link their own code. These 77 papers
are listed in `fulltext_code.csv` and added by step 1d (`pipeline/add_fulltext_code.py`) with code status
**`fulltext_code`** and link source `arxiv_fulltext` (61) or `ieee_fulltext` (16). Like the `page_code`
papers, they are not counted in the tables above. The 63 arXiv papers with candidate links but no clear
pick were not used (as for RA-L).

| | Papers |
|---|---|
| IROS 2026 papers / with an arXiv version | 1,578 / 897 |
| … not in this folder, link picked in the arXiv version | 67 (61 added) |
| … not in this folder, returned by the full-text search, IEEE PDF read | 41 (16 added) |
| Added (`fulltext_code`) | 77 |
| … cloned and inspected | 74 (Docker 10; ROS 9 + 1 `optional` + 1 `data`; pixi 1) |
| … repository not found (not published yet) | 3 |
| … forked into OpenSourceRoboticsRepos | 74 |

Not added from the arXiv scan: a dataset (`RNP-lab/viking_hill_radar_lidar_camera_dataset`) and others'
code (MuJoCo Menagerie, Isaac ROS Visual SLAM, `hdl_localization`, Stretch AI, a QP library cited by
MR-MPCC). Not added from the IEEE PDFs: 22 papers that link only a project page (`github.io`), a dataset
(`RoboTrainerAID/assessment_dataset`), one that says "available at GitHub link" with no link, and one that
names a baseline's repository. Two links were rejoined by hand (`junilm24/IROS26_CuboidMACC` from an IEEE PDF, `chengoy30/RL-ET-DeePC-for-soft-robotic-arm-control` from an arXiv version);
`EmanuelSamir/safe-nav-smoke` is linked at its `iros` branch, and `Vialander/TEHRL` ("code will be
available") holds only a README. Not found: `robust-comm-marlIROS2026/Value-Aware-Prediction-Under-Communication-Loss`,
`p-xiexin/MetaTune`, `Suhani92/GlassFormer`. Docker and ROS matches reviewed by hand: `curation.py`
(`edfrag__command-behavior-consistency` ROS `data`, `ExistentialRobotics__oren` ROS `optional`, ROS 2).

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2026_code_available.csv` | The 375 rows (197 `available`, 40 `promised`, 3 `data_only`, 58 `page_code`, 77 `fulltext_code`), with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `fulltext_code.csv` | The 77 papers whose full text links their own code (step 1d; doi, code_url, note, source: 61 `arxiv_fulltext`, 16 `ieee_fulltext`) |
| `repos/<owner>__<repo>/` | Cloned repositories (49 GB in all, 15 of them for `promised` papers; not meant to be committed) |
