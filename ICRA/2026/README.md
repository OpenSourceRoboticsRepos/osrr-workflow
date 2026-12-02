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
| `available` papers with a link from a PDF | 26 (arXiv 25, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 13 |
| `promised` papers with a link from a PDF / the GitHub search | 6 / 2 |
| `available` papers with a repository link now (all sources) | 289 of 315 |
| … cloned and inspected | 243 |
| … linked, not cloned | 37 |
| … repository not found | 8 |
| Cloned `available` repositories with Docker in the README | 20 of 243 |
| … that need ROS (README) | 18 of 243 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Comprehensive Analysis of the Effects of Network Quality … | available | `UVA-DSA/telesurgery-qos-analysis` | IEEE PDF (scan) | cloned |
| Beyond Collision Cones: Dynamic Obstacle Avoidance for … | available | `tkkim-robot/safe_control` | arXiv (scan) | not cloned |
| Beyond Domain Randomization: Event-Inspired Perception for … | available | `VittorioGiammarino/Eb-LAIfO` | arXiv (scan) | not cloned |
| CDF-Glove: A Cable-Driven Force Feedback Glove for … | available | `CDF-Glove/CDF-Glove` | GitHub search (checked by hand) | not cloned |
| CFEAR-Teach-and-Repeat: Fast and Accurate Radar-only … | available | `TUM-PercInS/CFEAR-TR` | GitHub search (checked by hand) | not cloned |
| COMPAct: Computational Optimization and Automated Modular … | available | `singhaman1750/COMPAct` | arXiv (scan) | not cloned |
| CU-Multi: A Dataset for Multi-Robot Collaborative Perception | available | `arpg/CU-Multi` | arXiv (scan) | not cloned |
| ClustViT: Clustering-based Token Merging for Semantic … | available | `DTU-PAS/clustvit` | arXiv (scan) | not cloned |
| CoPlanner: An Interactive Motion Planner with … | available | `ruiguoz/Contingency-Diffusion-Planner` | GitHub search (checked by hand) | not cloned |
| Fast Motion Planning for Non-Holonomic Mobile Robots via a … | available | `alexglzg/corridor_navigation` | arXiv (scan) | not cloned |
| FineCycle: Towards a Full-Cycle Management Paradigm for … | available | `FINS-Fines/FineCycle` | GitHub search (checked by hand) | not cloned |
| FineNav: A Versatile Framework Enhancing Ground Robot … | available | `FINS-Fines/FineNav` | GitHub search (checked by hand) | not cloned |
| GATO: GPU-Accelerated and Batched Trajectory Optimization … | available | `a2r-lab/GATO` | arXiv (scan) | not cloned |
| GaussianCaR: Gaussian Splatting for Efficient Camera-Radar … | available | `santimontiel/gaussiancar` | arXiv (scan) | not cloned |
| Human Motion Intent Inferencing in Teleoperation Through a … | available | `namwob44/Psychic` | arXiv (scan) | not cloned |
| I-FailSense: Towards General Robotic Failure Detection … | available | `clemgris/I-FailSense` | arXiv (by hand) | not cloned |
| LEAR: Learning Edge-Aware Representations for … | available | `EasonChen99/LEAR` | arXiv (scan) | not cloned |
| Octree Diffusion for Semantic Scene Generation and … | available | `XUJIAZHANG2002/Octree-Latent-Diffusion-for-Semantic-3D-Scene-Generation-and-Completion` | arXiv (scan) | not cloned |
| Onion-LO++: An Adaptive and Degradation-Resistant … | available | `huashu996/Onion-LO-Plus` | GitHub search (checked by hand) | not cloned |
| PersONAL: Towards a Comprehensive Benchmark for … | available | `ZiliottoFilippoDev/PersONAL` | arXiv (scan) | not cloned |
| PinPoint3D: Fine-Grained 3D Part Segmentation from a Few … | available | `Quit123/PinPoint3D` | GitHub search (checked by hand) | not cloned |
| PokeNet: Learning Kinematic Models of Articulated Objects … | available | `gupta-anmol99/Object-Kinematic-Modeling` | arXiv (by hand) | not cloned |
| ROOM: A Physics-Based Continuum Robot Simulator for … | available | `iamsalvatore/room` | arXiv (by hand) | **not found** |
| SE(3)-LIO: Smooth IMU Propagation With Jointly Distributed … | available | `url-kaist/se3-lio` | GitHub search (checked by hand) | not cloned |
| Safe Model Predictive Diffusion with Shielding | available | `cps-atlas/safe-mpd` | arXiv (scan) | not cloned |
| SeFA-Policy: Fast and Accurate Visuomotor Policy Learning … | available | `RongXueZoe/SeFA` | arXiv (scan) | not cloned |
| Semi-SMD: Semi-Supervised Metric Depth Estimation via … | available | `xieyuser/Semi-SMD` | arXiv (scan) | not cloned |
| Simple Models, Real Swimming: Digital Twins for … | available | `srl-ethz/fishsim` | arXiv (by hand) | not cloned |
| Sparse Variable Projection in Robotic Perception: … | available | `UMich-RobotExploration/variable-projection` | arXiv (scan) | not cloned |
| Stream-to-Act: ROS 2 Native Token Streaming for Continuous … | available | `aveeslab/stream-to-act` | GitHub search (checked by hand) | not cloned |
| TADPO: Reinforcement Learning Goes Off-road | available | `tadpo-algorithm/tadpo` | arXiv (scan) | not cloned |
| Towards Adaptable Humanoid Control via Adaptive Motion … | available | `InternRobotics/AdaMimic` | arXiv (scan) | not cloned |
| Towards Versatile Opti-Acoustic Sensor Fusion and … | available | `ivanacollg/stereosonar_camera_mapping` | GitHub search (checked by hand) | not cloned |
| Twist2 : Scalable, Portable, and Holistic Humanoid Data … | available | `amazon-far/TWIST2` | GitHub search (checked by hand) | not cloned |
| UCA-SLAM: Tightly Coupled Visual-LiDAR SLAM with DoF-wise … | available | `NKU16y/UCA_SLAM_open` | GitHub search (checked by hand) | not cloned |
| Validation of Space Robotics in Underwater Environments … | available | `DISCOWER/space_validation` | arXiv (by hand) | not cloned |
| Y-MAP-Net: Learning from Foundation Models for Real-Time, … | available | `FORTH-ICS-CVRL-HCCV/Y-MAP-Net` | GitHub search (checked by hand) | not cloned |
| You Only Pose Once: A Minimalist’s Detection Transformer … | available | `pitin-ev/YOPO` | arXiv (by hand) | not cloned |
| pRRTC: GPU-Parallel RRT-Connect for Fast, Consistent, and … | available | `CoMMALab/pRRTC` | arXiv (scan) | not cloned |
| CMoE: Contrastive Mixture of Experts for Motion Control … | promised | `Hoshi-No-Ai/CMoE` | arXiv (by hand) | not cloned |
| Enhancing Vision-Based Policies with Omni-View and … | promised | `xiaowei1015/robot-kd` | arXiv (scan) | not cloned |
| Learning Visuomotor Policy for Multi-Robot Laser Tag Game | promised | `woodyhaki/laser-tag` | arXiv (scan) | not cloned |
| MotionTrans: Human VR Data Enable Motion-Level Learning … | promised | `michaelyuancb/motiontrans` | arXiv (by hand) | not cloned |
| Multi-Robot Trajectory Planning via Constrained Bayesian … | promised | `AiRLab-UNO/STLcBoT-KCBS` | arXiv (by hand) | not cloned |
| Relative Position Matters: Trajectory Prediction and … | promised | `LogosIntelligenceLab/Polaris` | GitHub search (checked by hand) | not cloned |
| Rethinking the Practicality of Vision-language-action … | promised | `OpenHelix-Team/LLaVA-VLA` | arXiv (scan) | not cloned |
| SRCF-UAV: Sparse Radar-Camera Fusion for 3D UAV Detection | promised | `zhaoyiming/SRCF-UAV` | GitHub search (checked by hand) | not cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2026_code_available.csv` | The 358 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (19 GB in all, 20 of them for `promised` papers; not meant to be committed) |
