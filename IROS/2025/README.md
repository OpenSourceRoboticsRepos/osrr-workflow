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
| `available` papers with a link from a PDF | 21 (arXiv 21, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 14 |
| `promised` papers with a link from a PDF / the GitHub search | 8 / 6 |
| `available` papers with a repository link now (all sources) | 286 of 314 |
| … cloned and inspected | 247 |
| … linked, not cloned | 35 |
| … repository not found | 4 |
| Cloned `available` repositories with Docker in the README | 19 of 247 |
| … that need ROS (README) | 31 of 247 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Convex Formulation of Material Points and Rigid Bodies … | available | `g1n0st/drake` | arXiv (by hand) | not cloned |
| An Online Motion Planning Framework for Navigating … | available | `9woods123/online_motion_planner` | GitHub search (checked by hand) | not cloned |
| An Open-Source Snake Hole-Digging Inspired Safety-Critical … | available | `bentferrari/Online-Planning-CR` | GitHub search (checked by hand) | not cloned |
| CLEA: Closed-Loop Embodied Agent for Enhancing Task … | available | `SP4595/CLEA-Closed-Loop-Embodied-Agent` | GitHub search (checked by hand) | not cloned |
| CM-LIUW-Odometry: Robust and High-Precision … | available | `KJ-Falloutlast/CM-LIUW-Odometry` | arXiv (scan) | not cloned |
| Code-as-Symbolic-Planner: Foundation Model-Based Robot … | available | `yongchao98/Code-as-Symbolic-Planner` | arXiv (by hand) | not cloned |
| Collective Behavior Clone with Visual Attention via Neural … | available | `WindyLab/CBC` | arXiv (scan) | not cloned |
| DPGLA: Bridging the Gap between Synthetic and Real Data … | available | `lichonger2/DPGLA` | arXiv (scan) | not cloned |
| Design of Q8bot: A Miniature, Low-Cost, Dynamic Quadruped … | available | `EricYufengWu/q8bot` | arXiv (scan) | not cloned |
| FlowNav: Combining Flow Matching and Depth Priors for … | available | `utn-air/flownav` | arXiv (by hand) | not cloned |
| GLIC-Calib: Targetless and One-Shot Spatial-Temporal … | available | `zhh2005757/GLIC-Calib` | GitHub search (checked by hand) | not cloned |
| Hyla-SLAM: Toward Maximally Scalable 3D LiDAR-Based SLAM … | available | `swanbeck/hyla_slam` | GitHub search (checked by hand) | not cloned |
| IGDrivSim: A Benchmark for the Imitation Gap in Autonomous … | available | `clemgris/IGDrivSim` | arXiv (scan) | not cloned |
| Interactive Navigation for Legged Manipulators with … | available | `Zhihaibi/Interactive-Navigation-for-legged-manipulator` | arXiv (by hand) | not cloned |
| KISS-SLAM: A Simple, Robust, and Accurate 3D LiDAR SLAM … | available | `PRBonn/kiss-slam` | arXiv (scan) | not cloned |
| Learning Force Distribution Estimation for the GelSight … | available | `feats-ai/feats` | GitHub search (checked by hand) | not cloned |
| LensDFF: Language-enhanced Sparse Feature Distillation for … | available | `david-s-martinez/LensDFF` | GitHub search (checked by hand) | not cloned |
| LiDAR-Inertial Odometry in Dynamic Driving Scenarios using … | available | `ZikangYuan/dynamic_lio` | arXiv (by hand) | not cloned |
| Mamba Policy: Towards Efficient 3D Diffusion Policy with … | available | `AndyCao1125/Mamba-Policy` | arXiv (by hand) | not cloned |
| Opti-Acoustic Scene Reconstruction in Highly Turbid … | available | `ivanacollg/sonar_camera_reconstruction` | arXiv (by hand) | not cloned |
| PEACE: Prompt Engineering Automation for CLIPSeg … | available | `MISTLab/PEACE` | GitHub search (checked by hand) | not cloned |
| Perception-aware Planning for Quadrotor Flight in Unknown … | available | `Robotics-STAR-Lab/LA-Planner` | GitHub search (checked by hand) | not cloned |
| Point Cloud-Based Control Barrier Functions for Model … | available | `Faduo-Liang/PCCBF-MPC` | arXiv (scan) | not cloned |
| QLIO: Quantized LiDAR-Inertial Odometry | available | `luobodan/QLIO` | arXiv (scan) | not cloned |
| REGRACE: A Robust and Efficient Graph-based … | available | `ethz-mrl/regrace` | arXiv (scan) | not cloned |
| RoboCAP: Robotic Classification and Precision Pouring of … | available | `RCHI-Lab/cap-liquid-sensing` | arXiv (by hand) | not cloned |
| Robust and Efficient Embedded Convex Optimization through … | available | `A2R-Lab/FoAC` | arXiv (scan) | not cloned |
| SORT3D: Spatial Object-centric Reasoning Toolbox for … | available | `nzantout/SORT3D` | arXiv (scan) | not cloned |
| Safe Navigation in Uncertain Crowded Environments Using … | available | `Lawliet9666/Adaptive-CVaR-Barrier-Function` | arXiv (scan) | not cloned |
| TAR: Teacher-Aligned Representations via Contrastive … | available | `ammousa/TARLoco` | GitHub search (checked by hand) | not cloned |
| TacCap: A Wearable FBG-Based Tactile Sensor for Efficient … | available | `200010231118/Fiber-Optic-Tactile-Sensing-FOTS-for-Robot-Perception` | GitHub search (checked by hand) | not cloned |
| Task-driven SLAM Benchmarking for Robot Navigation | available | `ivalab/task_driven_slam_benchmarking` | arXiv (scan) | not cloned |
| The Duke Humanoid: Design and Control for Energy-Efficient … | available | `generalroboticslab/DukeHumanoidv1` | GitHub search (checked by hand) | not cloned |
| Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive … | available | `SJTU-ViSYS/Ground-Fusion` | GitHub search (checked by hand) | not cloned |
| Transformer-Based Spatio-Temporal Association of Apple … | available | `Kantor-Lab/fruit_associator` | GitHub search (checked by hand) | not cloned |
| 3D-MoRe: Unified Modal-Contextual Reasoning for Embodied … | promised | `gaohan-cmd/3D-MoRe` | arXiv (by hand) | not cloned |
| AutoMisty: A Multi-Agent LLM Framework for Automated Code … | promised | `WangXiaoShawn/AutoMisty` | GitHub search (checked by hand) | not cloned |
| CushionCatch: A Compliant Catching Mechanism for Mobile … | promised | `bingjiechen-THU/CushionCatch` | arXiv (scan) | not cloned |
| DPGP: A Hybrid 2D-3D Dual Path Potential Ghost Probe Zone … | promised | `ziyue-YING/DPGP` | arXiv (scan) | not cloned |
| EAROL: Environmental Augmented Perception-Aware Planning … | promised | `FLAG-BIT/EAROL` | arXiv (scan) | not cloned |
| HEATS: A Hierarchical Framework for Efficient Autonomous … | promised | `Andy168byte/HEATS` | arXiv (scan) | not cloned |
| LHMM: A Tightly-Coupled LiDAR-Inertial Hybrid-Map Matching … | promised | `ljy-zju/lhmm` | GitHub search (checked by hand) | not cloned |
| Neural MP: A Neural Motion Planner | promised | `mihdalal/neuralmotionplanner` | GitHub search (checked by hand) | not cloned |
| OptiGrasp: Optimized Grasp Pose Detection Using RGB Images … | promised | `au-rmr/optigrasp` | GitHub search (checked by hand) | not cloned |
| REACT: Real-time Efficient Attribute Clustering and … | promised | `aalto-intelligent-robotics/REACT` | arXiv (scan) | not cloned |
| SILM: A Subjective Intent Based Low-Latency Framework for … | promised | `ziyue-YING/SILM` | GitHub search (checked by hand) | not cloned |
| STORM: Spatial-Temporal Iterative Optimization for … | promised | `HITSZ-MAS/STORM` | arXiv (by hand) | not cloned |
| TCNet: A Temporally Consistent Network for Self-supervised … | promised | `Kimsure/TCNet` | GitHub search (checked by hand) | not cloned |
| UAV Video Deblurring via Motion-Aware Diffusion: A Path to … | promised | `ZHIQIANGHU2021/Motion-Aware-Diffusion` | arXiv (scan) | not cloned |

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
