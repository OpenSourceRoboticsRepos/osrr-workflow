# IROS 2022: papers with available source code

This folder finds the papers of the *2022 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2022: the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
1,220 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2022_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): the new
  website rules pick the right repository for Cloudfolding, HPD and Transporters with Visual
  Foresight and read `evops.netlify.app` in full, so three `URL_FIX` entries and one
  `WEBSITE_FIX` entry were removed; the tilt-rotor VTOL paper no longer has a repository URL.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 7 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 6 substrings):** other people's software ("off-the-shelf
  simulator software", "carefully-selected open-source ROS implementations") and four
  descriptions of an implementation that is not a release.
- **Added (`OPEN_SOURCE_OWN`, 11 sentences):** papers that call their own software
  open-source or available: a ROS motion-planning framework, a reproducible testing system,
  a configuration tool, "available as Open-Source material", a release with well-defined
  interfaces, HoloOcean, Gazebo Fluids, an open-source package, a simulation environment
  and benchmark tools made available, and "Our method will be made open source"
  (`promised`).
- **Websites (`WEBSITE_FIX`):** `githuh.com` (a typo in the abstract) and a Google Sites
  URL broken by a space (`cloudfolding`).
- **Website picks:** 17 of the 20 websites gave a repository, and every pick is the
  paper's own. Step 2 now picks right by itself where the first link was wrong:
  - Cloudfolding: the first link is Google's PyReach library; the pick is the "Project
    Fork Code", `ryanhoque/cloudfolding`.
  - HPD: the page lists 4 repositories without labels; the pick is this paper's,
    `adubredu/gtpmip.jl` (its name is in the website URL).
  - Transporters with Visual Foresight: the pick is the "Code" link,
    `ChirikjianLab/ravens_visual_foresight`; `ChirikjianLab/tvf` is the website's own
    repository.

  The other 3 websites have no repository link (EVOPS; the tilt-rotor VTOL UAV, whose only
  link was the website theme's credit, now ignored, so the paper has no repository URL) or
  could not be read (bimanual manipulation: SSL error).
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote`. Three were
  garbled by PDF extraction: `www.github.com/hku-mars/LiDAR` → `LiDAR_IMU_Init` (spaces in
  the footnote), `dso1` → `dso` (a footnote digit glued on), and `unbiasedaic` →
  `unbiased_aic`. Three don't exist: `MAPS-Lab/OdomBeyondVision`,
  `PKU-MARL/Model-Based-MARL` and `yangyu-cuhk/PGV-CL`.
- **Docker and ROS (`ROS_MANUAL`):** see the notes under the results.
- **IEEE PDF links (2026-12-07, `ROS_MANUAL`):** `semroco/giskardpy` set to `optional` for ROS: its ROS interfaces are in the separate `giskardpy_ros` repositories.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,220 |
| Abstract mentions code availability | **129** (10.6%) |
| `available` | 117 |
| `promised` | 7 |
| `data_only` | 5 |

### Repositories for the 117 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 73 |
| Repository found on the project website (17 of the 20 websites checked) | 17 |
| No repository URL (no link at all, or the website has none) | 27 |
| **Cloned** | **87** (9.5 GB) |
| Repository not found | 3 |

`AcinoSet`, `STAR-no-prior` and `tentabot` (large repositories) needed a second attempt to
clone.

### Docker (87 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **6** (7%) |
| `no` | 80 |
| `no_readme` | 1 |

- **5 of the 6 include their own Dockerfile** (NavDreams, Stubborn, LiDAR_IMU_Init,
  SoftSlidingGym, drl_grasping). `tigris` uses an image on Docker Hub.
- **4 more repos have their own Docker files that the README doesn't mention:**
  `AcinoSet`, `LF-VIO`, `tentabot` and `ProgressLabeller`. `cloudfolding` and `RRS` contain
  Docker files of bundled code only. Counting the 4, 10 repos (11%) come with Docker
  support.

### ROS (87 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **16** (18%) |
| `optional` | 1 |
| `data` | 1 |
| `no` | 68 |
| `no_readme` | 1 |

- **Version of the 16:** ROS 1 in 15, ROS 2 in 1 (`drl_grasping`, ROS 2 Galactic).
- **`optional`:** `patchwork-plusplus`, a C++/Python library whose ROS 2 (and older ROS 1)
  wrapper is one of three example front ends.
- **`data`:** `Taxim` (an optional ROS usb-cam driver only to collect tactile images).
- **Set to `no` by hand:** `versatran01/dso` ("to use DSO interactively without ROS").
- **ROS packages the README doesn't mention:** `SkillCPD` has 42 `package.xml` files.

### pixi

No repository uses or mentions pixi.

### Repositories of the 7 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **2** (3 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |
| Repository not found | 1 (`kkelchte/tgbg`) |

- None uses Docker or ROS.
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
| `available` papers with a link from a PDF | 11 (arXiv 4, IEEE PDF 7) |
| `available` papers with a link from the GitHub search | 6 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 2 |
| `page_code` papers (code only on the project page) | 10 (10 cloned) |
| `available` papers with a repository link now (all sources) | 107 of 117 |
| … cloned and inspected | 104 |
| … linked, not cloned | 0 |
| … repository not found | 3 |
| Cloned `available` repositories with Docker in the README | 9 of 104 |
| … that need ROS (README) | 22 of 104 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Accurate Vision-based Flight with Fixed-Wing Drones | available | `lis-epfl/lis-vision-flight` | GitHub search (checked by hand) | cloned |
| Active SLAM in 3D deformable environments | available | `MengyaXu/activeSLAM-in-deformable-environments` | IEEE PDF (scan) | cloned |
| An open-source motion planning framework for mobile … | available | `semroco/giskardpy` | IEEE PDF (scan) | cloned |
| Containerization and Orchestration of Software for … | available | `FrancescoL96/k3s` | IEEE PDF (scan) | cloned |
| DGBench: An Open-Source, Reproducible Benchmark for … | available | `BenBurgessLimerick/DGBench` | arXiv (scan) | cloned |
| DeltaZ: An Accessible Compliant Delta Robot Manipulator … | available | `ZoomLabCMU/DeltaZ` | arXiv (scan) | cloned |
| EVOPS Benchmark: Evaluation of Plane Segmentation from … | available | `MobileRoboticsSkoltech/3D-plane-segmentation` | arXiv (scan) | cloned |
| Elevation State-Space: Surfel-Based Navigation in Uneven … | available | `NMBURobotics/vox_nav` | GitHub search (checked by hand) | cloned |
| FSM: Correspondenceless scan-matching of panoramic 2D … | available | `fourier-scan-matcher/fsm-lidar-odometry` | GitHub search (checked by hand) | cloned |
| Gazebo Fluids: SPH-based simulation of fluid interaction … | available | `https://bitbucket.org/hbpneurorobotics/splishsplash` | IEEE PDF (scan) | cloned |
| Geometric Savitzky-Golay Filtering of Noisy Rotations on … | available | `elegracer/savitzky-golay-filtering-on-so3` | GitHub search (checked by hand) | cloned |
| Gravity-constrained point cloud registration | available | `ethz-asl/libpointmatcher` | IEEE PDF (scan) | cloned |
| MD-SLAM: Multi-cue Direct SLAM | available | `rvp-group/mdslam` | GitHub search (checked by hand) | cloned |
| NDD: A 3D Point Cloud Descriptor Based on Normal … | available | `zhouruihao1001/NDD` | arXiv (scan) | cloned |
| Newton-PnP: Real-time Visual Navigation for Autonomous … | available | `rbdlabhaifa/Newton-PnP` | GitHub search (checked by hand) | cloned |
| Towards High-Definition Maps: a Framework Leveraging … | available | `https://gitlab.com/fgi_nls/public/hd-map` | IEEE PDF (scan) | cloned |
| UWRange: An Open ROS Framework for Simulating Acoustic … | available | `HippoCampusRobotics/UWRange_acoustic_simulator` | IEEE PDF (scan) | cloned |
| A Deep-Learning-based System for Indoor Active Cleaning | page_code | `gaussianopensource/dl_active_cleaning` | project page (checked by hand) | cloned |
| Active Exploration for Robotic Manipulation | page_code | `TimSchneider42/aerm` | project page (checked by hand) | cloned |
| Controlling the Cascade: Kinematic Planning for N-ball … | page_code | `kploeger/controlling_the_cascade_iros2022_presentation` | project page (checked by hand) | cloned |
| FedDrive: Generalizing Federated Learning to Semantic … | page_code | `Erosinho13/FedDrive` | project page (checked by hand) | cloned |
| Planning to Practice: Efficient Online Fine-Tuning by … | page_code | `patrickhaoy/ptp` | project page (checked by hand) | cloned |
| RCare World: A Human-centric Simulation World for … | page_code | `empriselab/RCareWorld` | project page (checked by hand) | cloned |
| Reshaping Robot Trajectories Using Natural Language … | page_code | `arthurfenderbucker/NL_trajectory_reshaper` | project page (checked by hand) | cloned |
| Sparse PointPillars: Maintaining and Exploiting Input … | page_code | `kylevedder/SparsePointPillars` | project page (checked by hand) | cloned |
| Towards Defensive Autonomous Driving: Collecting and … | page_code | `jeongeun980906/R3-Driving-Dataset-Abnormal-Experiments` | project page (checked by hand) | cloned |
| Vision-Guided Quadrupedal Locomotion in the Wild with … | page_code | `Mehooz/vision4leg` | project page (checked by hand) | cloned |
| Fast 3D Sparse Topological Skeleton Graph Generation for … | promised | `xuhao1/TaichiSLAM` | GitHub search (checked by hand) | cloned |
| PUA-MOS: End-to-End Point-wise Uncertainty Weighted … | promised | `chengchi-qy/PUA-MOS` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2022_code_available.csv` | The 129 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (9.5 GB in all, 2 of them for `promised` papers; not meant to be committed) |
