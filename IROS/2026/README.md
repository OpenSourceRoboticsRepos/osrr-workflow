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
| `available` papers with a link from a PDF | 22 (arXiv 22, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 7 |
| `promised` papers with a link from a PDF / the GitHub search | 7 / 4 |
| `available` papers with a repository link now (all sources) | 182 of 197 |
| … cloned and inspected | 145 |
| … linked, not cloned | 28 |
| … repository not found | 9 |
| Cloned `available` repositories with Docker in the README | 14 of 145 |
| … that need ROS (README) | 13 of 145 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| An Open-Source Robotics Research Platform for Autonomous … | available | `nct-tso-robotics/surgical-robot-testbed` | arXiv (by hand) | not cloned |
| BronchoTop: Bronchoscopy Navigation via RGB-Only … | available | `ropertunizar/bronchotop` | GitHub search (checked by hand) | not cloned |
| Calousel: Extrinsic Calibration of Non-overlapping … | available | `Isornorphism/calousel` | arXiv (scan) | not cloned |
| CoLI: A Reproducible Platform for Continuum Robot Learning … | available | `TangRobot/CoLI` | arXiv (by hand) | not cloned |
| DM3-Nav: Decentralized Multi-Agent Multimodal Multi-Object … | available | `Multi-Agent-Robotics-and-Autonomy-Lab/DM3_Nav` | GitHub search (checked by hand) | not cloned |
| FIRE-LIVWO: Robust LiDAR-Inertial-Visual-Wheel Odometry … | available | `KJ-Falloutlast/FIRE-LIVWO` | arXiv (scan) | not cloned |
| Fast-BEV++: Fast by Algorithm, Deployable by Design | available | `ymlab/advanced-fastbev` | arXiv (scan) | not cloned |
| Function-based Parametric Co-Design Optimization of … | available | `aminmirz/HandCDO` | arXiv (by hand) | not cloned |
| Fusion-Poly: A Polyhedral Framework Based on … | available | `K544-AD/Fusion-Poly` | arXiv (scan) | not cloned |
| GLAM-SLAM: Real-time Gaussian Large-scale Mapping via Flow … | available | `pmermigkas/GLAM-SLAM` | arXiv (scan) | not cloned |
| GS-CPE: Unified 6-Degree-of-Freedom Camera Pose Estimation … | available | `cviss-lab/GS-CPE` | arXiv (scan) | **not found** |
| HJCD-IK: GPU-Accelerated Inverse Kinematics through … | available | `a2r-lab/HJCD-IK` | arXiv (scan) | not cloned |
| HapticVLA: Contact-Rich Manipulation via … | available | `Advanced-Robotic-Manipulation/crab` | GitHub search (checked by hand) | not cloned |
| IMPRINT: Image-Conditioned Query Enrichment for Long-Tail … | available | `JelinR/IMPRINT` | arXiv (scan) | not cloned |
| LOTUSim: Multi-Domain Simulator for Marine Robotics | available | `naval-group/LOTUSim` | arXiv (scan) | not cloned |
| Language-Guided Representation Learning for Robust … | available | `Mashood3624/Language_Tactile` | arXiv (by hand) | not cloned |
| MoRE: Mixture of Residual Experts for Learning Multiple … | available | `TeleHuman/MoRE` | GitHub search (checked by hand) | not cloned |
| NeuroSymLand: Neuro-Symbolic Landing-Site Assessment for … | available | `Janus117/NeuroSymbolicLand` | arXiv (scan) | not cloned |
| No Adaptation Without Observation: … | available | `linlianjiang/noob` | arXiv (by hand) | not cloned |
| PropHand: A Force-Aware Open-Source Dexterous Robot Hand | available | `CMUxilinzhang/prophand` | GitHub search (checked by hand) | not cloned |
| Quality-Adaptive Multi-UAV 3D Reconstruction with Sparse … | available | `Chroma-CITI/QUARTZ` | arXiv (scan) | not cloned |
| RigPI: Dynamic Parameter Identification of Rigid Body via … | available | `Eigenoperator/RigPI` | GitHub search (checked by hand) | not cloned |
| RobotFD: GPU-Accelerated Fréchet Distance for Robot Path … | available | `ZhehuYuan/RobotFD` | GitHub search (checked by hand) | not cloned |
| Robust and Efficient MuJoCo-based Model Predictive Control … | available | `chen-dylan-liang/wasp-differentiated-mujoco` | arXiv (scan) | not cloned |
| SVIn+: Multi-Modal Framework for Robust Underwater State … | available | `cmburgul/SVIn-Plus` | arXiv (by hand) | not cloned |
| Safe Execution of RL Policies via Acceleration-based … | available | `safe-rl-qp/safe-rl-qp-mc-rtc-superbuild` | arXiv (by hand) | not cloned |
| TIDY: Thermal Infrared Image Denoising via Wavelet Domain … | available | `williamrheeth/TIDY` | arXiv (scan) | not cloned |
| TrackDeform3D: Markerless and Autonomous 3D Keypoint … | available | `roahmlab/trackDeform3D-core-tracking` | arXiv (scan) | not cloned |
| Which Reconstruction Model Should a Robot Use? Routing … | available | `scout-model-routing/scout` | arXiv (by hand) | not cloned |
| Boundary-by-Mask: Few-Shot Instance Segmentation with … | promised | `YutakaYoshinaga/BoundaryByMask` | GitHub search (checked by hand) | not cloned |
| LLaDA-VLA: Vision Language Diffusion Action Models | promised | `wenyuqing/LLaDA-VLA` | arXiv (by hand) | not cloned |
| Latent-Centroid Steering: Single-Pass Classifier-Free … | promised | `codingmlinprocess/LCS` | arXiv (scan) | not cloned |
| LooperMuscle: Fast and Stable Learning of Humanoid … | promised | `LooperMuscle/Code` | arXiv (by hand) | not cloned |
| NGPS: GPS-Denied Aerial Geo-Localization and 2.5D … | promised | `snktshrma/ngps_flight` | arXiv (by hand) | not cloned |
| ODeform: Learning Continuous 4D Motion for Shape … | promised | `danivelikova/odeform` | arXiv (scan) | not cloned |
| OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation … | promised | `Robotics-STAR-Lab/OnFly` | arXiv (scan) | not cloned |
| PanoGS-SLAM: Panoramic 3D Gaussian Splatting SLAM | promised | `yongxuqixiang/PanoGS-SLAM` | GitHub search (checked by hand) | not cloned |
| RCG: Safety-Critical Scenario Generation for Robust … | promised | `cmubig/RCG` | GitHub search (checked by hand) | not cloned |
| REAL: Robust Extreme Agility via Spatio-Temporal Policy … | promised | `JIAlonglong/REAL` | arXiv (by hand) | not cloned |
| SemanticFlow: A Self-Supervised Framework for Joint Scene … | promised | `YQChen8/SemanticFlow` | GitHub search (checked by hand) | not cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2026_code_available.csv` | The 240 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (21 GB in all, 15 of them for `promised` papers; not meant to be committed) |
