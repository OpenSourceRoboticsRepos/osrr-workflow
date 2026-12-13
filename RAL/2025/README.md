# RAL 2025: papers with available source code

This folder finds the papers of the *IEEE Robotics and Automation Letters (RA-L)*, 2025
volume, whose abstract says that the source code is available. It then locates and clones
each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RAL 2025:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 12 files, one per
issue, 1,735 entries, no duplicate DOIs). About 50 of them are front matter (Table of Contents,
Index, Society information) with no abstract; they never match. `../RAL_2025.csv` holds the
same rows concatenated and is not read by the pipeline.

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

Each step adds columns to `RAL_2025_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
No change was made to them for RAL.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "plan to"
  now counts as future tense, so DynaMoN moved from `available` to `promised`.

**RAL abstracts rarely link code.** Only about 1% of RAL abstracts in IEEE Xplore contain a
GitHub URL (13 of 1,735 in 2025), against 15–21% of ICRA/IROS 2024–2026 papers matching at
all. So far fewer papers match than at the conferences, and most matches have no repository URL.
These counts are a lower bound on how many RAL papers release code.

## Hand-reviewed corrections

All 36 keyword matches, all open-source mentions in the other abstracts, and all website
picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 6 papers):** sentences where "implementation", "software" or
  "code" doesn't mean released code: "implementations based on imitation learning", the
  WireX software (someone else's), "Implementation details … are presented in this letter",
  "Shared Latent Code", "successful implementation and verification" of a controller, and
  OMEGA's "implementation of detachable mechanisms".
- **Added (`OPEN_SOURCE_OWN`, 10 sentences):** papers that call their own software
  open-source: the BIPM extension to g2o, CSF-Planner's ROS package, the Customize-Your-Joy
  hand's files and methods, an analytical-IK C++ toolbox, the mobile-manipulator co-design
  approach, PB-NBV (promised), Spline-FRIDA, OpenAUV's framework, a sampling-based MPC tool
  and LAMM. Open-source datasets and the hardware-only IWD RC car were not added.
- **Website picks:** all 5 were checked (GeNIE's "Code" link is `GENIE-SAMTP`). No fixes needed.
- **Repository URLs:** all 9 passed `git ls-remote`; no `URL_FIX` needed
  (`Hybird-NeuroSLAM` is the repository's real name).
- **Links from the papers' PDFs (2026-12-01):** IEEE Xplore removes the URLs from RA-L abstracts,
  so the PDFs of the most-cited papers without a link were downloaded by hand and scanned
  (`pipeline/scan_pdfs.py`; list in `../../inbox/RAL_2023_2026_pdfs.html`). The 3 PDFs scanned
  so far gave 3 repositories: LAMM (`hku-mars/LAMM`, in the text), and two whose PDF gives a
  project page, which links the repository (set by hand in `pdf_links.csv`): the sampling-based
  MPC tool (`tud-airlab/mppi-isaac`) and SimpleFlight (`thu-uav/SimpleFlight`).
- **More PDFs (2026-12-01, later batch):** 6 more PDFs of `available` papers gave 5 more
  repositories: in the text, the Lie++ library for equivariant IMU preintegration
  (`aau-cns/Lie-plusplus`); corrected or set by hand in `pdf_links.csv`, II-NVM (the scan
  picked `ct-lio`, a baseline; the paper's own `chengwei0427/II-NVM` was another candidate),
  FACT (`ZJU-FAST-Lab/FACT-Coordinate-Initialization`, a hyphen lost at a line break), OpenAUV
  (`schahzy/OpenAUV`) and the analytical-IK decomposition (`OstermD/EAIK`, from its project
  website; the `yaik` repository in the text is a baseline). RGB-Based Category-Level Object
  Pose Estimation gives no link.
  Three `promised` papers' PDFs give their repository (scanned since 2026-12-01): PB-NBV
  (`dspangpang/pb_nbv`), the STEB planner (`heshanchuan/STEB-Planner`) and DynaMoN
  (`HannahHaensen/DynaMoN`, from its project website); FLARE gives none.
- **Third batch (2026-12-01):** 7 more PDFs of `available` papers gave 3 repositories: REACTER
  (`zqx789/REACTER`, in the text), the onboard ranging-based swarm localization
  (`shushuai3/cf_onboard_swarm`, from the project website the PDF links) and the invariant
  filter for visual-inertial-GNSS (`zpf103/InGBVIO`, the only link in the PDF, which does not
  exist: `not_found`). No link of the paper's own in the other four: the mobile-manipulator
  co-design (read then as linking only the group's earlier `mobile-rl` and `CURB-SG`; corrected
  2026-12-07: its project page's Code button links the branch `mobile-rl/tree/moma-codesign`, the
  `CURB-SG` link is in an HTML comment, and the IEEE PDF mistypes the page's address as
  `momacodesign.cs.uni-freiburg.de`, so the link was entered by hand in `pdf_links.csv`), the FMCW
  radar detector ("Our code is available at here", the link lost), Spline-FRIDA and the
  RGB-based pose estimation. Of two more `promised` papers, SLOT-MPC gives
  `HITSZ-NRSL/SLOT-MPC` (which holds no code yet) and Aqua-Splat still promises its code.
- **Last batches (2026-12-01):** 6 more PDFs of `available` papers gave 6 repositories: in the
  text, MR-HBA (`jiangpin-legend/MR-HBA`), the barrier method for factor graphs
  (`snt-arg/bipm_g2o`) and HR²-KILO (`JixinGao/HR2-KILO`); set by hand, MAD-BA
  (`rvp-group/mad-ba`, the only link in the PDF), CSF-Planner (`SKBT-lab/csf-planner`: the
  printed "csfplanner" lost its hyphen; the hyperlink is right) and CAD2SLAM
  (`martin-bayon/CAD2SLAM`, from the project website, which also links a `CAD2SLAM_ROS1`
  variant). The 22-DOF Customize-Your-Joy hand says its files are "open-sourced at GitHub
  repository" with no URL. **`MR-HBA` holds only a README** ("The code will be made publicly
  available after the paper has been accepted"), so the code of that `available` paper is not
  actually released. The `promised` HIF and Semantic-Geometric graph-matching papers give no
  link.
- **Docker and ROS:** every README match was reviewed. `ROS_MANUAL`: `EAIK` is `no` (ROS only
  in links to the URDF format on `wiki.ros.org` and to the IKFast tutorial).

## Results (November 2026; PDF links added 2026-12-01)

### Code availability

| | Papers |
|---|---|
| Entries in the exports | 1,735 |
| Abstract mentions code availability | **40** (2.3%) |
| `available` | 31 |
| `promised` | 9 |
| `data_only` | 0 |

### Repositories for the 31 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 4 |
| Repository found on the project website (5 of the 5 websites checked) | 5 |
| Repository found in the paper's PDF (or the website it names) | 17 |
| No repository URL (no link at all; "available at here", "available at DA-Pose", …) | 5 |
| **Cloned** | **25** (2.0 GB; `MR-HBA` holds only a README) |
| Repository not found / invalid URL | 1 (`zpf103/InGBVIO`, from the PDF) / 0 |

### Docker (25 cloned repositories)

Four READMEs mention Docker: `II-NVM`, with its own Docker Compose setup for ROS 1 Noetic;
`cf_onboard_swarm`, whose Crazyflie firmware is built with Bitcraze's Docker builder image;
`bipm_g2o` ("Quickstart with Docker", `docker/Dockerfile`); and `mad-ba`, which builds its ROS
packages inside its own container.
`jiaming-ai/GENIE-SAMTP` has its own `backend.Dockerfile` that the README doesn't mention.

### ROS (25 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **8** (SVN-ICP: ROS 2 Humble; somaslam, LAMM, FACT, REACTER, HR²-KILO and MAD-BA: ROS 1 Noetic; II-NVM: ROS 1 and ROS 2) |
| `no` | 17 |

`SKBT-lab/csf-planner` (32: its README is a "Stay tuned!" placeholder),
`iRobotVision/Hybird-NeuroSLAM` (6), `thu-uav/SimpleFlight` (1) and `martin-bayon/CAD2SLAM`
(1) contain `package.xml` files without mentioning ROS in their README.

### pixi

No repository uses or mentions pixi.

### Repositories of the 9 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too, and since
2026-12-01 their PDFs are scanned as well. They are kept out of the tables above, which cover
`available` papers only, so that those stay comparable with the other folders. No abstract or
website of a `promised` paper gives a repository.

| | Papers |
|---|---|
| Repository URL in the paper's PDF (or the website it names) | 4 |
| **Cloned** | **4** (375 MB) |
| of which hold no code yet (only a README, licence or images) | 1 (`SLOT-MPC`) |

- **ROS:** `pb_nbv` needs ROS 1 (Noetic, catkin) and `STEB-Planner` ROS 2 (Galactic, colcon);
  `DynaMoN` uses neither.
- No repository uses Docker or pixi.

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
| `available` papers with a link from a PDF | 18 (arXiv 0, IEEE PDF 18) |
| `available` papers with a link from the GitHub search | 0 |
| `promised` papers with a link from a PDF / the GitHub search | 4 / 2 |
| `page_code` papers (code only on the project page) | 3 (3 cloned) |
| `available` papers with a repository link now (all sources) | 27 of 31 |
| … cloned and inspected | 26 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 5 of 26 |
| … that need ROS (README) | 9 of 26 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Portable Autonomous Underwater Vehicle With … | available | `schahzy/OpenAUV` | IEEE PDF (by hand) | cloned |
| A Tightly Coupled and Invariant Filter for … | available | `zpf103/InGBVIO` | IEEE PDF (by hand) | **not found** |
| Automatic Geometric Decomposition for Analytical Inverse … | available | `OstermD/EAIK` | IEEE PDF (by hand) | cloned |
| Barrier Method for Inequality Constrained Factor Graph … | available | `snt-arg/bipm_g2o` | IEEE PDF (scan) | cloned |
| CAD2SLAM: Adaptive Projection Between CAD Blueprints and … | available | `martin-bayon/CAD2SLAM` | IEEE PDF (by hand) | cloned |
| CSF-Planner: A Lightweight Local Trajectory Planner Based … | available | `SKBT-lab/csf-planner` | IEEE PDF (by hand) | cloned |
| Equivariant IMU Preintegration With Biases: A Galilean … | available | `aau-cns/Lie-plusplus` | IEEE PDF (scan) | cloned |
| FACT: Fast and Active Coordinate Initialization for … | available | `ZJU-FAST-Lab/FACT-Coordinate-Initialization` | IEEE PDF (by hand) | cloned |
| HR$^{2}$-KILO: A High-Rate, Robust, … | available | `JixinGao/HR2-KILO` | IEEE PDF (scan) | cloned |
| II-NVM: Enhancing Map Accuracy and Consistency With Normal … | available | `chengwei0427/II-NVM` | IEEE PDF (by hand) | cloned |
| Large-Scale Multi-Session Point-Cloud Map Merging | available | `hku-mars/LAMM` | IEEE PDF (scan) | cloned |
| MAD-BA: 3D LiDAR Bundle Adjustment – From Uncertainty … | available | `rvp-group/mad-ba` | IEEE PDF (by hand) | cloned |
| Onboard Ranging-Based Relative Localization and Stability … | available | `shushuai3/cf_onboard_swarm` | IEEE PDF (by hand) | cloned |
| REACTER: Perception-Informed Adaptive Tracker in Cluttered … | available | `zqx789/REACTER` | IEEE PDF (scan) | cloned |
| Sampling-Based Model Predictive Control Leveraging … | available | `tud-airlab/mppi-isaac` | IEEE PDF (by hand) | cloned |
| Sparse Hierarchical LiDAR Bundle Adjustment for Online … | available | `jiangpin-legend/MR-HBA` | IEEE PDF (scan) | cloned |
| Task-Driven Co-Design of Mobile Manipulators | available | `robot-learning-freiburg/mobile-rl/tree/moma-codesign` | IEEE PDF (scan) | cloned |
| What Matters in Learning a Zero-Shot Sim-to-Real RL Policy … | available | `thu-uav/SimpleFlight` | IEEE PDF (by hand) | cloned |
| Hierarchical Planning for Long-Horizon Multi-Target … | page_code | `yuanjunbin/hp_tracking` | project page (checked by hand) | cloned |
| Select2Plan: Training-Free ICL-Based Planning Through VQA … | page_code | `lambdavi/S2P` | project page (checked by hand) | cloned |
| Single-View 3D-Aware Representations for Reinforcement … | page_code | `syeon-yoo/sincro` | project page (checked by hand) | cloned |
| A Real-Time Spatio-Temporal Trajectory Planner for … | promised | `heshanchuan/STEB-Planner` | IEEE PDF (scan) | cloned |
| Aqua-Splat: Physically-Informed Sonar-Camera Gaussian … | promised | `CLASS-Lab/Aqua-Splat` | GitHub search (checked by hand) | cloned |
| ConsistentGS: Modeling Off-Trajectory Driving Scenes With … | promised | `jixiedy/ConsistentGS` | GitHub search (checked by hand) | cloned |
| DynaMoN: Motion-Aware Fast and Robust Camera Localization … | promised | `HannahHaensen/DynaMoN` | IEEE PDF (by hand) | cloned |
| PB-NBV: Efficient Projection-Based Next-Best-View Planning … | promised | `dspangpang/pb_nbv` | IEEE PDF (scan) | cloned |
| SLOT-MPC: A Hierarchical Whole-Body Model Predictive … | promised | `HITSZ-NRSL/SLOT-MPC` | IEEE PDF (scan) | cloned |

## Code links in the arXiv full text (2026-12-13)

Since 2023 IEEE removes the whole sentence about code from RA-L abstracts, so the abstract filter
misses most papers that release code. The arXiv versions of this year's papers (found by
`pipeline/find_arxiv.py`, kept in `inbox/arxiv_ral/`) were scanned for links with the functions of
`pipeline/scan_pdfs.py`, and every pick was checked by hand. The accepted ones are listed in
`fulltext_code.csv` and added by step 1d (`pipeline/add_fulltext_code.py`) with code status
**`fulltext_code`** and link source `arxiv_fulltext`; papers already in this folder kept their row.
They are counted apart from the papers whose abstract mentions code: the tables above do not include them.

| | Papers |
|---|---|
| Papers added (`fulltext_code`) | 164 |
| … cloned and inspected | 161 |
| … repository not found | 3 |
| … forked into OpenSourceRoboticsRepos | 160 |
| Cloned repositories with Docker in the README | 17 of 161 |
| … that need ROS (README) | 35 of 161 (optional ROS: 6) |
| … with pixi in the README | 1 of 161 |

Every Docker and ROS README match of these repositories was reviewed by hand; the corrections
(in `curation.py`):

| Key | Repository | Value | Why |
|---|---|---|---|
| `DOCKER_MANUAL` | `MichaelWangGo__StereoMamba` | no | only names the CUDA base image used; no Docker instructions |
| `DOCKER_MANUAL` | `Equinoxxxxx__SPN` | no | 'docker' only in a link anchor to Grounded SAM's install-without-docker section |
| `DOCKER_MANUAL` | `Zhefan-Xu__NavRL` | dependency | Docker only for the Isaac Sim container |
| `DOCKER_MANUAL` | `520xyxyzq__3DGS-CD` | dependency | Docker only as nerfstudio's image |
| `DOCKER_MANUAL` | `hubernikus__obstacle_aware_damping` | no | only names a docker_scripts folder for the robot experiments; no Docker instructions |
| `DOCKER_MANUAL` | `TongxingJin__TXTLCD` | dependency | Docker only for the third-party OCR module (AttentionOCR) |
| `ROS_MANUAL` | `fly-pigTH__EquiMus` | no | 'kinetic' only in 'kinetic energy'-like wording; MuJoCo framework |
| `ROS_MANUAL` | `santoshrajkumar__kq-lmpc-quadrotor` | optional | 'PX4/ROS2 ready': deployment option, not required |
| `ROS_MANUAL` | `Woodenonez__DyObAv_MPCnEBM_Warehouse` | optional | ROS 2/Gazebo on a separate branch and repository |
| `ROS_MANUAL` | `resuldagdanov__robot-learning-human-trust` | no | ROS only in a video caption |
| `ROS_MANUAL` | `cvg__FrontierNet` | no | says a separate (e.g. ROS) implementation would be needed |
| `ROS_MANUAL` | `efc-robot__MR-COGraphs` | data | ROS only for rosbag data; the ROS wrapper is a separate repository |
| `ROS_MANUAL` | `andreschreiber__CHUNGUS` | optional | the ROS/Gazebo code can be skipped |
| `ROS_MANUAL` | `edvinmandrejev__Pi-MPPI` | optional | ROS only for a plotting/visualization launch file |
| `ROS_MANUAL` | `UMich-CURLY__LatentBKI` | optional | ROS optional, only to visualize the map in RViz |
| `ROS_MANUAL` | `priban42__temporal_pose` | optional | a ROS package only for qualitative evaluation |
| `ROS_VERSION` | `KirillMouraviev__PRISM-TopoMap` | ROS1 | ROS 2 version only announced |
| `ROS_VERSION` | `Unsigned-Long__iKalibr` | ROS1 | docs build on ROS Noetic |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2025_code_available.csv` | The 207 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `fulltext_code.csv` | Code links found in the arXiv full text, checked by hand (step 1d, 2026-12-13) |
| `repos/<owner>__<repo>/` | Cloned repositories (2.5 GB in all, 4 of them for `promised` papers; not meant to be committed) |
