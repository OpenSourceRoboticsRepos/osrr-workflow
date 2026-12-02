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
  `merging-decision-transformer` → `merging-decision-transformers`. Two links point to an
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
| of which hold no code yet (only a README, licence or images) | 6 |
| Repository not found | 4 (`YixFeng/blocklocalization`, `szturobotics/Stair-detection-and-modeling-project`, `gitlab.kuleuven.be/detry-lab/public`, `xjtu-csgao/SatforHDMap`) |

- **No code yet:** `wangmohan17/FFLOGO`, `PJLab-ADG/VeloVox`, `PengYu-team/Co-LRIO`, `NeuCV-IRMI/VPE-SLAM`, `RunkaiZhao/LiLaDet`, `hexunjie/Ro-temd`.
- **Docker in the README (3):** `aron-lin/seqtrack3d` (ready-made image), `AronCao49/MoPA` (own Dockerfile), `arc-l/remp` (ready-made image).
- **ROS in the README (2):** `Mr-Zqr/LIKO` (ROS 1), `HITSZ-NRSL/RIM` (ROS 1).
- No repository uses or mentions pixi.
- `MoPA` is set to `no` for ROS by hand (`ROS_MANUAL`): its "ROs" are rare objects.

## Repositories found in PDFs and by GitHub search (2026-12-01)

IEEE Xplore abstracts often give no link, so the PDFs of the papers without one were scanned
(`pipeline/scan_pdfs.py`): IEEE PDFs downloaded by hand and the arXiv versions downloaded by
`pipeline/find_arxiv.py`. Every pick was checked by hand (the reason for each is in
`pdf_links.csv`). Since 2026-12-01 new repositories are linked and forked but **not cloned**
(`not_cloned`), so their Docker, ROS and pixi columns are empty; the tables above count only cloned
repositories and were written before these links were added. Links from the GitHub search
(`pipeline/find_github.py`, list in `search_links.csv`) are **not given by the paper**: the
repository has the paper's title in its README or description and is tied to an author, and each was
checked by hand; they are counted apart from the authors' own links.

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 20 (arXiv 20, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 14 |
| `promised` papers with a link from a PDF / the GitHub search | 7 / 6 |
| `available` papers with a repository link now (all sources) | 198 of 221 |
| … cloned and inspected | 158 |
| … linked, not cloned | 34 |
| … repository not found | 4 |
| Cloned `available` repositories with Docker in the README | 13 of 158 |
| … that need ROS (README) | 18 of 158 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Two-step Nonlinear Factor Sparsification for Scalable … | available | `lewisjiang/ops` | GitHub search (checked by hand) | not cloned |
| AMSwarmX: Safe Swarm Coordination in CompleX Environments … | available | `utiasDSL/AMSwarmX` | arXiv (scan) | not cloned |
| An Efficient Solution to the 2D Visibility Problem in … | available | `IbrahimSquared/visibility-heuristic-path-planner` | arXiv (by hand) | not cloned |
| AutoTAMP: Autoregressive Task and Motion Planning with … | available | `yongchao98/AutoTAMP` | arXiv (by hand) | not cloned |
| Benchmarking Classical and Learning-Based Multibeam Point … | available | `luxiya01/mbes-registration-data` | GitHub search (checked by hand) | not cloned |
| Colmap-PCD: An Open-source Tool for Fine Image-to-point … | available | `XiaoBaiiiiii/colmap-pcd` | arXiv (scan) | not cloned |
| EgoPAT3Dv2: Predicting 3D Action Target from 2D Egocentric … | available | `ai4ce/EgoPAT3Dv2` | arXiv (by hand) | not cloned |
| Enabling Large-scale Heterogeneous Collaboration with … | available | `KumarRobotics/MOCHA` | arXiv (by hand) | not cloned |
| Fully Onboard Low-Power Localization with Semantic Sensor … | available | `ETH-PBL/Nano-SMCL` | arXiv (scan) | not cloned |
| Gaussian Process-based Traversability Analysis for Terrain … | available | `abeleinin/gp-navigation` | GitHub search (checked by hand) | not cloned |
| Grasp-Anything: Large-scale Grasp Dataset from Foundation … | available | `andvg3/Grasp-Anything` | arXiv (by hand) | not cloned |
| HIO-SDF: Hierarchical Incremental Online Signed Distance … | available | `vvasilo/HIO-SDF` | GitHub search (checked by hand) | not cloned |
| Heuristic-based Incremental Probabilistic Roadmap for … | available | `Zhefan-Xu/CERLAB-UAV-Autonomy` | GitHub search (checked by hand) | not cloned |
| IMU-Aided Event-based Stereo Visual Odometry | available | `NAIL-HNU/ESVIO_AA` | arXiv (scan) | not cloned |
| IPC: Incremental Probabilistic Consensus-based Consistent … | available | `EmilioOlivastri/IPC` | arXiv (scan) | not cloned |
| InteRACT: Transformer Models for Human Intent Prediction … | available | `portal-cornell/interact` | arXiv (by hand) | not cloned |
| Learning Emergent Gaits with Decentralized Phase … | available | `mit-biomimetics/ORCAgym` | GitHub search (checked by hand) | not cloned |
| MateRobot: Material Recognition in Wearable Robotics for … | available | `JunweiZheng93/MATERobot` | arXiv (by hand) | not cloned |
| OpenAnnotate3D: Open-Vocabulary Auto-Labeling System for … | available | `Fudan-ProjectTitan/OpenAnnotate3D` | arXiv (scan) | not cloned |
| PCB-RandNet: Rethinking Random Sampling for LiDAR Semantic … | available | `huixiancheng/PCB-RandNet` | arXiv (scan) | not cloned |
| Probabilistic 3D Multi-Object Cooperative Tracking for … | available | `eddyhkchiu/DMSTrack` | arXiv (scan) | not cloned |
| Quadcopter Trajectory Time Minimization and Robust … | available | `Zhefan-Xu/CERLAB-UAV-Autonomy` | GitHub search (checked by hand) | not cloned |
| RB5 Low-Cost Explorer: Implementing Autonomous Long-Term … | available | `adamseew/rb5` | GitHub search (checked by hand) | not cloned |
| RIC: Rotate-Inpaint-Complete for Generalizable Scene … | available | `submagr/RIC` | GitHub search (checked by hand) | not cloned |
| Risk-aware Control for Robots with Non-Gaussian Belief … | available | `mattivahs/pfcbf_ros2` | arXiv (by hand) | not cloned |
| SPOTS: Stable Placement of Objects with Reasoning in … | available | `joonhyung-lee/spots` | GitHub search (checked by hand) | not cloned |
| STARK: A Unified Framework for Strongly Coupled Simulation … | available | `InteractiveComputerGraphics/stark` | GitHub search (checked by hand) | not cloned |
| Scalable Multi-Robot Collaboration with Large Language … | available | `yongchao98/multi-agent-framework` | arXiv (by hand) | not cloned |
| Statler: State-Maintaining Language Models for Embodied … | available | `ripl/statler` | arXiv (scan) | not cloned |
| The New Dexterity Modular, Dexterous, Anthropomorphic, … | available | `newdexterity/Open-Biomanual-Manipulation-System` | GitHub search (checked by hand) | not cloned |
| Tree-based Representation of Locally Shortest Paths for 2D … | available | `ZJUTongYang/raystar` | GitHub search (checked by hand) | not cloned |
| Uncertainty-aware hybrid paradigm of nonlinear MPC and … | available | `FARAZLOTFI/offroad_autonomous_navigation` | arXiv (by hand) | not cloned |
| Waverider: Leveraging Hierarchical, Multi-Resolution Maps … | available | `ethz-asl/waverider` | GitHub search (checked by hand) | not cloned |
| nvblox: GPU-Accelerated Incremental Signed Distance Field … | available | `nvidia-isaac/nvblox` | arXiv (scan) | not cloned |
| APACE: Agile and Perception-aware Trajectory Generation … | promised | `HKUST-Aerial-Robotics/APACE` | GitHub search (checked by hand) | not cloned |
| Air Bumper: A Collision Detection and Reaction Framework … | promised | `ryrobotics/air_bumper` | arXiv (by hand) | not cloned |
| C2FDrone: Coarse-to-Fine Drone-to-Drone Detection using … | promised | `sairamrebbapragada/C2FDrone` | GitHub search (checked by hand) | not cloned |
| CURL-MAP: Continuous Mapping and Positioning with CURL … | promised | `SenseRoboticsLab/CURL-MAP` | GitHub search (checked by hand) | not cloned |
| Camera Relocalization in Shadow-free Neural Radiance Fields | promised | `hnrna/ShadowfreeNeRF-CameraReloc` | arXiv (by hand) | not cloned |
| Chasing Day and Night: Towards Robust and Efficient … | promised | `AndyCao1125/EOLO` | arXiv (by hand) | not cloned |
| FC-Planner: A Skeleton-guided Planning Framework for Fast … | promised | `HKUST-Aerial-Robotics/FC-Planner` | arXiv (scan) | not cloned |
| MMAUD: A Comprehensive Multi-Modal Anti-UAV Dataset for … | promised | `ntuaris/MMAUD` | arXiv (scan) | **not found** |
| Observation Time Difference: an Online Dynamic Objects … | promised | `NEU-REAL/OTD` | GitHub search (checked by hand) | not cloned |
| RCM-Fusion: Radar-Camera Multi-Level Fusion for 3D Object … | promised | `mjseong0414/RCM-Fusion` | GitHub search (checked by hand) | not cloned |
| Real-time Whole-body Motion Planning for Mobile … | promised | `Robotics-STAR-Lab/REMANI-Planner` | GitHub search (checked by hand) | not cloned |
| RoboKeyGen: Robot Pose and Joint Angles Estimation via … | promised | `Nimolty/RoboKeyGen` | arXiv (by hand) | not cloned |
| Robust Collaborative Perception without External … | promised | `MediaBrain-SJTU/FreeAlign` | arXiv (scan) | not cloned |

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
