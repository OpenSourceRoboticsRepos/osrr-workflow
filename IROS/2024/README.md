# IROS 2024: papers with available source code

This folder finds the papers of the *2024 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2024: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 7 files,
1,587 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2024_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. They were
merged on 2026-11-26 from the rules that grew during the four reviews; rerunning this
folder with the merged rules changed no result.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 27 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, and all matches that mention datasets or other
people's software, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 6 sentences):** "16-dimensional latent codes",
  "rotor speed feedback available in racing drone … software", "the open-source Mini
  Cheetah robot" (someone else's robot), a contribution list ("an efficient
  implementation of the synthesis pipeline"), a paper outline ("will present the software
  and hardware architecture of SmartKit"), and a project-page link whose only "code" was
  inside the URL (`dex-code-gen.github.io`).
- **Added (`OPEN_SOURCE_OWN`, 9 sentences):** papers that call their own system
  open-source, such as ROG-Map ("an open-source ROS package"), BuzzRacer, an open-source
  artificial hand, a method released inside Drake, and "This open-source system is
  available on GitHub". Open-source *training data* was not added.
- **Website (`WEBSITE_FIX` in `curation.py`):** the GELLO project page moved from
  `wuphilipp.github.io/gello/` to `…/gello_site/`, which links `gello_software`. The
  ArtNeRF page's "Code" button points to `choonsik93/ArtGS`, which was kept: the
  `artnerf` repository on the same page only holds the website's source.
- **Repository URLs (`URL_FIX` in `curation.py`):** every URL was checked with
  `git ls-remote` before cloning. Three were corrected: `ethzasl` → `ethz-asl`,
  `ProgressiveQueryReneNet` → `ProgressiveQueryRefineNet` (the "fi" ligature was lost in
  the PDF text), and `http://` → `https://`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL` and `ROS_VERSION` in `curation.py`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,587 |
| Abstract mentions code availability | **271** (17%) |
| `available` | 238 |
| `promised` | 27 |
| `data_only` | 6 |

### Repositories for the 238 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 144 |
| Repository found on the project website (39 of the 47 websites checked) | 39 |
| No repository URL (no link at all, or the website has none) | 55 |
| **Cloned** | **177** (17 GB) |
| Repository not found | 6 |

The 6 repositories that don't exist on GitHub:

- `BerkeleyAutomation/multicable-decluttering` (linked from the project website)
- `library87/OpenRoboExp`
- `Zheyu-Zhuang/RcP`
- `ZZYZhou/DSEC-MOS`
- `YONEX4090/MultiSafeHand`
- `SamsungLabs/hierarchical-act`

The 8 websites without a repository link were 404s (2: `arpg.github.io/scenesense`,
`woven-planet.github.io/DiffusionNOCS`), template pages with only template credits, or
pages with no code link at all.

### Docker (177 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **16** (9%) |
| `no` | 161 |

- **13 of the 16 have their own Dockerfile at the top level.** TCFM keeps it in `azure/`,
  and FogROS2-FT and OmniNxt use ready-made images.
- **6 more repos have their own Docker setup that the README doesn't mention:**
  DHP-Mapping, ArtGS, autograsper, GreedyPerspectives, colmap_underwater and
  constraints-as-terminations. Counting these, 22 repos (12%) come with Docker support of
  some kind.
- `e2etransfuser` was set to `no`: its whole Docker section is inside an HTML comment.
- Every cloned repository has a README.

### ROS (177 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **23** (13%) |
| `optional` | 3 (bopt_gmm, SwinMTL, gello_software) |
| `data` | 1 (dvrk_force_estimation: rosbags converted to CSV) |
| `no` | 150 |

- **Version of the 23:** ROS 1 in 21 (Noetic wherever a distro is named), ROS 2
  in 2 (FogROS2-FT on Humble, and mixed_sense).
- **Set to `no` by hand:** DITTO (only a commented-out conda line) and PRB_Net ("kinetic"
  energy).
- **Versions corrected by hand:** Noetic-Multi-Robot-Sandbox (ROS 2 only in a migration
  note), aaucns_rio (`catkin_make`, which the version pattern misses) and
  refined_panoptic_mapping (depends on the catkin package `panoptic_mapping_ros`).
- **ROS packages the README doesn't mention:** 10 repos contain `package.xml` files
  without saying anything about ROS. `ConsistentPanopticSLAM` has 29 and `lstol` 6; the
  others have one to three.

### pixi

No repository uses pixi: no `pixi.toml`, `pixi.lock` or `[tool.pixi]`, and no file
mentions it.

### Repositories of the 27 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 15 |
| **Cloned** | **13** (384 MB) |
| of which hold no code yet (only a README, licence or images) | 4 |
| Repository not found | 2 (`jplathrop/mpt`, `FudongGe/BEV2PR`) |

- **No code yet:** `xiaolousun/refine-pytracking`, `boilcy/Distributed-NeRF`, `WYCUniverStar/SCMP`, `IRMVLab/DSLO`.
- **Docker in the README (1):** `ethz-asl/neusurfemb` (own Dockerfile).
- **ROS packages the README doesn't mention:** `LuoXubo/JointLoc` (1).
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
| `available` papers with a link from a PDF | 30 (arXiv 18, IEEE PDF 12) |
| `available` papers with a link from the GitHub search | 15 |
| `promised` papers with a link from a PDF / the GitHub search | 4 / 2 |
| `page_code` papers (code only on the project page) | 39 (38 cloned) |
| `available` papers with a repository link now (all sources) | 228 of 238 |
| … cloned and inspected | 220 |
| … linked, not cloned | 0 |
| … repository not found | 8 |
| Cloned `available` repositories with Docker in the README | 21 of 220 |
| … that need ROS (README) | 38 of 220 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Deep Reinforcement Learning Framework and Methodology … | available | `luisfelipewb/RL4WasteCapture` | arXiv (scan) | cloned |
| A Multi-model Fusion of LiDAR-inertial Odometry via … | available | `aralab-unr/IMM_LIO` | IEEE PDF (scan) | cloned |
| BuzzRacer: A Palm-sized Autonomous Vehicle Platform for … | available | `Nick-Zhang1996/BuzzRacer` | GitHub search (checked by hand) | cloned |
| CAIS: Culvert Autonomous Inspection Robotic System | available | `aralab-unr/CAIS` | GitHub search (checked by hand) | cloned |
| CBGL: Fast Monte Carlo Passive Global Localisation of 2D … | available | `li9i/cbgl` | arXiv (scan) | cloned |
| Camera-Based Belief Space Planning in Discrete … | available | `janisfreund/path-tree-optimization` | IEEE PDF (scan) | cloned |
| Continual Learning for Autonomous Robots: A … | available | `elvinhajizada/CLP` | IEEE PDF (scan) | cloned |
| DiffusionNOCS: Managing Symmetry and Uncertainty in … | available | `woven-by-toyota/DiffusionNOCS` | GitHub search (checked by hand) | cloned |
| Driving Style Alignment for LLM-powered Driver Agent | available | `AIR-DISCOVER/Driving-Thinking-Dataset` | arXiv (scan) | cloned |
| Efficient Dynamic LiDAR Odometry for Mobile Robots with … | available | `tu-darmstadt-ros-pkg/dynamic_direct_lidar_odometry` | IEEE PDF (scan) | cloned |
| Embedded Valves for Distributed Control of Soft Pneumatic … | available | `free-laboratory/valve-embedded-McKibben` | IEEE PDF (scan) | cloned |
| EverySync: An Open Hardware Time Synchronization Sensor … | available | `NEU-REAL/EverySync-Hardware-Suite` | GitHub search (checked by hand) | cloned |
| FF-SRL: High Performance GPU-Based Surgical Simulation For … | available | `SanoScience/FF-SRL` | GitHub search (checked by hand) | cloned |
| Fixing symbolic plans with reinforcement learning in … | available | `cst0/object_space_solver` | IEEE PDF (scan) | **not found** |
| GMMCalib: Extrinsic Calibration of LiDAR Sensors using … | available | `TUMFTM/GMMCalib` | arXiv (scan) | cloned |
| HM3D-OVON: A Dataset and Benchmark for Open-Vocabulary … | available | `naokiyokoyama/ovon` | GitHub search (checked by hand) | cloned |
| I2EKF-LO: A Dual-Iteration Extended Kalman Filter Based … | available | `YWL0720/I2EKF-LO` | arXiv (scan) | cloned |
| Indoor Scene Change Understanding (SCU): Segment, … | available | `mariiak2021/EmbSCU` | GitHub search (checked by hand) | cloned |
| Interactive Learning of Physical Object Properties Through … | available | `ctu-vras/actsel` | arXiv (scan) | cloned |
| Interactive-FAR:Interactive, Fast and Adaptable Routing … | available | `Bottle101/Interactive-FAR` | IEEE PDF (scan) | cloned |
| MCGMapper: Light-Weight Incremental Structure from Motion … | available | `xieyuser/MCGMapper` | arXiv (scan) | cloned |
| MEMROC: Multi-Eye to Mobile RObot Calibration | available | `davidea97/MEMROC` | arXiv (scan) | cloned |
| MERSYS: A Collaborative Estimation and Dense Mapping … | available | `UESTC-ARS/MERSYS` | GitHub search (checked by hand) | cloned |
| MFCalib: Single-shot and Automatic Extrinsic Calibration … | available | `Es1erda/MFCalib` | arXiv (scan) | cloned |
| MonoForce: Self-supervised Learning of Physics-informed … | available | `ctu-vras/monoforce` | GitHub search (checked by hand) | cloned |
| OPENGRASP-LITE Version 1.0: A Tactile Artificial Hand with … | available | `https://gitlab.com/tum-mirmi-handgroup/opengrasp-lite` | arXiv (scan) | **not found** |
| One-Shot Transfer of Long-Horizon Extrinsic Manipulation … | available | `Stanford-TML/extrinsic_manipulation` | arXiv (by hand) | cloned |
| Preliminary Result of Cury: A Backdrivable Leg Design … | available | `horychen/CuryLegWebotSimulation` | GitHub search (checked by hand) | cloned |
| ROG-Map: An Efficient Robocentric Occupancy Grid Map for … | available | `hku-mars/ROG-Map` | arXiv (scan) | cloned |
| Radiance Fields for Robotic Teleoperation | available | `leggedrobotics/rf_ros` | arXiv (by hand) | cloned |
| Reality Fusion: Robust Real-time Immersive Mobile Robot … | available | `uhhhci/RealityFusion` | arXiv (scan) | cloned |
| Resource-Aware Collaborative Monte Carlo Localization with … | available | `idsia-robotics/Collaborative-Monte-Carlo-Localization` | arXiv (by hand) | cloned |
| SDPL-SLAM: Introducing Lines in Dynamic Visual SLAM and … | available | `argyrissm/SDPL-SLAM` | GitHub search (checked by hand) | cloned |
| SGOR: Outlier Removal by Leveraging Semantic and Geometric … | available | `GuiyuZhao/SGOR` | arXiv (scan) | cloned |
| SR-LIO: LiDAR-Inertial Odometry with Sweep Reconstruction | available | `ZikangYuan/sr_lio` | IEEE PDF (scan) | cloned |
| SceneSense: Diffusion Models for 3D Occupancy Synthesis … | available | `lorinachey/generative-3d-occupancy` | GitHub search (checked by hand) | cloned |
| SeeBelow: Sub-dermal 3D Reconstruction of Tumors with … | available | `raghavauppuluri13/seebelow` | arXiv (scan) | cloned |
| SiSCo: Signal Synthesis for Effective Human-Robot … | available | `ir-lab/SiSCo` | IEEE PDF (scan) | cloned |
| SwiftEagle: An Advanced Open-Source, Miniaturized FPGA UAS … | available | `ETH-PBL/SwiftEagle` | GitHub search (checked by hand) | cloned |
| Synergizing Morphological Computation and Generative … | available | `aimclub/rostok` | IEEE PDF (scan) | cloned |
| Text3DAug - Prompted Instance Augmentation for LiDAR … | available | `CeMOS-IS/Text3DAug-Augmentation` | GitHub search (checked by hand) | cloned |
| The Power of the Senses: Generalizable Manipulation from … | available | `carlosferrazza/M3L` | GitHub search (checked by hand) | cloned |
| Time-Ordered Ad-hoc Resource Sharing for Independent … | available | `open-rmf/rmf_reservation` | IEEE PDF (scan) | cloned |
| Uncertainty-Aware Semi-Supervised Semantic Key Point … | available | `WindyLab/semi-super-skp` | IEEE PDF (scan) | cloned |
| Visual-Geometry GP-based Navigable Space for Autonomous … | available | `mahmoud-a-ali/vg-nav` | arXiv (scan) | cloned |
| AO-Grasp: Articulated Object Grasp Generation | page_code | `stanford-iprl-lab/ao-grasp` | project page (checked by hand) | cloned |
| ActNeRF: Uncertainty-aware Active Learning of NeRF-based … | page_code | `ActNeRF/ActNeRF` | project page (checked by hand) | cloned |
| BaRiFlex: A Robotic Gripper with Versatility and Collision … | page_code | `UT-Austin-RobIn/bariflex_code` | project page (checked by hand) | cloned |
| Click to Grasp: Zero-Shot Precise Manipulation via Visual … | page_code | `tsagkas/click2grasp` | project page (checked by hand) | cloned |
| CoPa: General Robotic Manipulation through Spatial … | page_code | `HaoxuHuang/copa` | project page (checked by hand) | cloned |
| Depth Helps: Improving Pre-trained RGB-based Policy with … | page_code | `GeWu-Lab/DepthHelps-IROS2024` | project page (checked by hand) | cloned |
| Diff-Control: A Stateful Diffusion-based Policy for … | page_code | `ir-lab/Diff-Control` | project page (checked by hand) | cloned |
| DiffPrompter: Differentiable Implicit Visual Prompts for … | page_code | `DiffPrompter/diff-prompter` | project page (checked by hand) | cloned |
| Differentiable Fluid Physics Parameter Identification By … | page_code | `denzelzheng/DiffStir` | project page (checked by hand) | cloned |
| Dynamic Manipulation of Deformable Objects using Imitation … | page_code | `trannguyenle95/bilbo_bag` | project page (checked by hand) | cloned |
| EasyHeC++: Fully Automatic Hand-Eye Calibration with … | page_code | `ootts/EasyHeC` | project page (checked by hand) | cloned |
| Embodied Uncertainty-Aware Object Segmentation | page_code | `FANG-Xiaolin/uncos` | project page (checked by hand) | cloned |
| Exploiting Hybrid Policy in Reinforcement Learning for … | page_code | `Charlie0257/HyTL` | project page (checked by hand) | cloned |
| Fast Spatial Reasoning of Implicit 3D Maps through … | page_code | `ChaerinMin/TSDF-sampling` | project page (checked by hand) | cloned |
| GRID: Scene-Graph-based Instruction-driven Robotic Task … | page_code | `jackyzengl/GRID` | project page (checked by hand) | cloned |
| GeRM: A Generalist Robotic Model with Mixture-of-experts … | page_code | `Songwxuan/GeRM` | project page (checked by hand) | cloned |
| Interactive Reinforcement Learning from Natural Language … | page_code | `ImeneTar/ECLAIR` | project page (checked by hand) | cloned |
| JUICER: Data-Efficient Imitation Learning for Robotic … | page_code | `ankile/imitation-juicer` | project page (checked by hand) | cloned |
| Knowledge-based Programming by Demonstration using … | page_code | `kb-pbd/kb-pbd` | project page (checked by hand) | cloned |
| LEEPS: Learning End-to-End Legged Perceptive Parkour … | page_code | `P1terQ/LEEPS` | project page (checked by hand) | cloned |
| Language-Embedded Gaussian Splats (LEGS): Incrementally … | page_code | `BerkeleyAutomation/L3GS` | project page (checked by hand) | cloned |
| Learning Concept-Based Causal Transition and Symbolic … | page_code | `FQYQC/ConTranPlan` | project page (checked by hand) | cloned |
| ManiFoundation Model for General-Purpose Robotic … | page_code | `NUS-LinS-Lab/ManiFM` | project page (checked by hand) | cloned |
| Map-Aware Human Pose Prediction for Robot Follow-Ahead | page_code | `Qingyuan-Jiang/iros2024_poseForecasting` | project page (checked by hand) | cloned |
| NeuralLabeling: A versatile toolset for labeling vision … | page_code | `FlorisE/neural-labeling` | project page (checked by hand) | cloned |
| OTVIC: A Dataset with Online Transmission for … | page_code | `cn-hezhu/OTVIC` | project page (checked by hand) | cloned |
| Object Instance Retrieval in Assistive Robotics: … | page_code | `EmergentSystemLabStudent/MultiViewRetrieve` | project page (checked by hand) | cloned |
| PICaSo: A Collaborative Robotics System for Inpainting on … | page_code | `shadynasrat/picaso` | project page (checked by hand) | cloned |
| QueSTMaps: Queryable Semantic Topological Maps for 3D … | page_code | `quest-maps/quest-maps` | project page (checked by hand) | cloned |
| RISE: 3D Perception Makes Real-World Robot Imitation … | page_code | `rise-policy/rise` | project page (checked by hand) | cloned |
| SOS-Match: Segmentation for Open-Set Robust Correspondence … | page_code | `mit-acl/SOS-SLAM` | project page (checked by hand) | **not found** |
| SculptDiff: Learning Robotic Clay Sculpting from Humans … | page_code | `alison-bartsch/SculptDiff` | project page (checked by hand) | cloned |
| Sim-to-Real Domain Shift in Online Action Detection | page_code | `c-patsch/HKI` | project page (checked by hand) | cloned |
| Simulation-Assisted Learning for Efficient Bin-Packing of … | page_code | `RROS-Lab/IROS2024-Bin-Packing` | project page (checked by hand) | cloned |
| TURTLMap: Real-time Localization and Dense Mapping of … | page_code | `umfieldrobotics/TURTLMap` | project page (checked by hand) | cloned |
| Task-Oriented Dexterous Hand Pose Synthesis Using … | page_code | `JYChen18/TaskDexGrasp` | project page (checked by hand) | cloned |
| The Design of the Barkour Benchmark for Robot Agility | page_code | `google-deepmind/barkour_robot` | project page (checked by hand) | cloned |
| Towards Dynamic and Small Objects Refinement for … | page_code | `Rorisis/DSRNSS_codes` | project page (checked by hand) | cloned |
| Waypoint-Based Reinforcement Learning for Robot … | page_code | `VT-Collab/rl-waypoints` | project page (checked by hand) | cloned |
| BaSeNet: A Learning-based Mobile Manipulator Base Pose … | promised | `Lakshadeep/basenet` | GitHub search (checked by hand) | cloned |
| Fast and Communication-Efficient Multi-UAV Exploration Via … | promised | `NKU-MobFly-Robotics/GVP-MREP` | arXiv (by hand) | cloned |
| HPHS: Hierarchical Planning based on Hybrid Frontier … | promised | `bit-lsj/HPHS` | arXiv (scan) | cloned |
| SparseGTN: Human Trajectory Forecasting with Sparsely … | promised | `Henry1iu/SparseGCN` | IEEE PDF (scan) | cloned |
| Transcrib3D: 3D Referring Expression Resolution through … | promised | `ripl/Transcrib3D` | arXiv (by hand) | cloned |
| WSCLoc: Weakly-Supervised Sparse-View Camera … | promised | `jialuwang123321/wscloc` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2024_code_available.csv` | The 271 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (17 GB in all, 13 of them for `promised` papers; not meant to be committed) |
