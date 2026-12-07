# ICRA 2020: papers with available source code

This folder finds the papers of the *2020 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2020:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 2 files,
1,074 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2020_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): `.fi` and
  `.ca` website URLs are no longer cut short, so RoNIN's website now gives
  `Sachini/ronin` (cloned), and `own_docker` now counts rail_semantic_grasping's
  `ros_kinetic_docker/` folder.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 7 `promised` papers" below. The
  tables for `available` papers did not change.
- 2026-11-30: one repository link found in the paper's PDF (`../../pipeline/scan_pdfs.py`, step 2b): the AprilTag
  localization-accuracy paper's "ROS package demonstrating the developed postprocessing
  techniques", `UniBwTAS/apriltags_tas` (the PDF also links four AprilTag libraries the
  authors used or compared; those were not picked).

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** "integrated in the robot autonomy software",
  "Open-source software is used to estimate" (someone else's software) and "presents the
  implementation of a Walking Posture Control system" (an implementation on a robot, not a
  release).
- **Added (`OPEN_SOURCE_OWN`, 8 sentences):** papers that call their own system
  open-source: the SubT-Tunnel evaluation tools, the point-cloud labeling tool, Kimera,
  Crocoddyl, the soft-body simulation framework, the checkerboard post-processing
  techniques, Assistive Gym, and "We will open our source code and dataset" (`promised`).
  The pretrained networks of one paper and a hardware valve design were not added.
- **Website picks:** all 5 were checked and are the papers' own repositories.
- **Repository URLs (`URL_FIX` in `curation.py`):** every URL was checked with
  `git ls-remote` before cloning. Three were corrected: `RAVEN` →
  `RAVEN_Neural_Network_Estimator` (the name was split by spaces), `railsemanticgrasping` →
  `rail_semantic_grasping`, and `http://` → `https://` for `camera_miscalib_detection`.
  `icsl-Jeon/traj_gen_vis` doesn't exist, and the owner has no repository that is clearly
  the same work.
- **Code on hosts the pipeline doesn't accept, or no link:** Beyond Top-Grasps
  (`irobotics.aalto.fi`, HTTP 404), the place-recognition Matlab code
  (`tu-chemnitz.de`, a zip file), and DF-VO, whose abstract says "available at here: DF-VO"
  with the link lost.
- **Docker and ROS (`ROS_MANUAL` in `curation.py`):** see the notes under the results.
- **IEEE PDF links (2026-12-07, `URL_FIX`):** the SubT-Tunnel paper links `bitbucket.org/jgrogers/subt`, which no longer exists; it points to `jgrogers/subt_reference_datasets` (same owner, the dataset and code repository).

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,074 |
| Abstract mentions code availability | **47** (4.4%) |
| `available` | 38 |
| `promised` | 7 |
| `data_only` | 2 |

### Repositories for the 38 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 11 |
| Repository found on the project website (5 of the 8 websites checked) | 5 |
| Repository found in the paper's PDF | 1 |
| No repository URL (no link at all, or the website has none) | 21 |
| **Cloned** | **16** (2.3 GB) |
| Repository not found | 1 (`icsl-Jeon/traj_gen_vis`) |
| Invalid URL | 0 |

The 3 websites without a repository link: Motion2Vec, the TU Chemnitz page (a zip file) and
Beyond Top-Grasps (HTTP 404).

### Docker (16 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **1** (FADNet, an image on Docker Hub; no Dockerfile in the repository) |
| `no` | 15 |

- **1 more repo has its own Docker file that the README doesn't mention:**
  rail_semantic_grasping (`ros_kinetic_docker/Dockerfile`). Counting it, 2 repos come with
  Docker support.

### ROS (16 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **3** (rail_semantic_grasping, icra20-hand-object-pose, apriltags_tas) |
| `no` | 13 |

- **Version:** all three are ROS 1. `apriltags_tas` is set to ROS 1 by hand (`ROS_VERSION`):
  its README also names ROS 2, which is only on another branch (`rosx`).
- **Set to `no` by hand:** 6-PACK, whose README only suggests how ROS users could wrap
  `inference.py`.
- **ROS packages the README doesn't mention:** RAVEN_Neural_Network_Estimator contains a
  `package.xml`.

### pixi

No repository uses or mentions pixi.

### Repositories of the 7 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **2** (205 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |
| Repository not found | 1 (`PS06/AnchorNet`) |

- None uses Docker or ROS.
- No repository uses or mentions pixi.
- `bayes-od-rc` is set to `planned` for Docker by hand (`DOCKER_MANUAL`): "In the future, I might provide a Docker container".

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
| `available` papers with a link from a PDF | 12 (arXiv 10, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 2 / 0 |
| `page_code` papers (code only on the project page) | 7 (7 cloned) |
| `available` papers with a repository link now (all sources) | 31 of 38 |
| … cloned and inspected | 30 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 3 of 30 |
| … that need ROS (README) | 6 of 30 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Assistive Gym: A Physics Simulation Framework for … | available | `Healthcare-Robotics/assistive-gym` | arXiv (scan) | cloned |
| Automatic tool for Gazebo world construction: from a … | available | `Forrest-Z/LIRS-WCT` | GitHub search (checked by hand) | cloned |
| BatVision: Learning to See 3D Spatial Layout with Two Ears | available | `SaschaHornauer/Batvision` | arXiv (scan) | cloned |
| Camera-to-Robot Pose Estimation from a Single Image | available | `NVlabs/DREAM` | arXiv (by hand) | cloned |
| Crocoddyl: An Efficient and Versatile Framework for … | available | `loco-3d/crocoddyl` | arXiv (by hand) | cloned |
| Determining and Improving the Localization Accuracy of … | available | `UniBwTAS/apriltags_tas` | IEEE PDF (scan) | cloned |
| Efficient Uncertainty-aware Decision-making for Automated … | available | `HKUST-Aerial-Robotics/eudm_planner` | arXiv (by hand) | cloned |
| Human-like Planning for Reaching in Cluttered Environments | available | `m-hasan-n/hlp` | arXiv (scan) | cloned |
| Inverse Kinematics for Serial Kinematic Chains via Sum of … | available | `utiasSTARS/sos-ik` | arXiv (scan) | cloned |
| Kimera: an Open-Source Library for Real-Time … | available | `MIT-SPARK/Kimera` | arXiv (scan) | cloned |
| Loam livox: A fast, robust, high-precision LiDAR odometry … | available | `hku-mars/loam_livox` | GitHub search (checked by hand) | cloned |
| OpenVINS: A Research Platform for Visual-Inertial Estimation | available | `rpng/open_vins` | GitHub search (checked by hand) | cloned |
| Test Your SLAM! The SubT-Tunnel dataset and metric for … | available | `https://bitbucket.org/jgrogers/subt_reference_datasets` | IEEE PDF (scan) | cloned |
| Visual Odometry Revisited: What Should Be Learnt? | available | `Huangying-Zhan/DF-VO` | arXiv (by hand) | cloned |
| Visual Servoing-based Navigation for Monitoring Row-Crop … | available | `PRBonn/visual-crop-row-navigation` | arXiv (scan) | cloned |
| 360SD-Net: 360° Stereo Depth Estimation with Learnable … | page_code | `albert100121/360SD-Net` | project page (checked by hand) | cloned |
| Are We Ready for Service Robots? The OpenLORIS-Scene … | page_code | `lifelong-robotic-vision/OpenLORIS-Scene` | project page (checked by hand) | cloned |
| Dex-Net AR: Distributed Deep Grasp Planning Using a … | page_code | `harryzhangOG/dexnet-ar` | project page (checked by hand) | cloned |
| Learning Continuous 3D Reconstructions for Geometrically … | page_code | `mvandermerwe/PointSDF` | project page (checked by hand) | cloned |
| Learning Rope Manipulation Policies Using Dense Object … | page_code | `priyasundaresan/rope-rendering` | project page (checked by hand) | cloned |
| MulRan: Multimodal Range Dataset for Urban Place Recognition | page_code | `irapkaist/file_player_mulran` | project page (checked by hand) | cloned |
| OpenLORIS-Object: A Robotic Vision Dataset and Benchmark … | page_code | `lifelong-robotic-vision/OpenLORIS-Object` | project page (checked by hand) | cloned |
| Natural Scene Facial Expression Recognition with Dimension … | promised | `hsh41/Dimension-Reduction-Network` | IEEE PDF (scan) | cloned |
| Robust Real-time UAV Replanning Using Guided … | promised | `HKUST-Aerial-Robotics/Fast-Planner` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2020_code_available.csv` | The 47 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (2.5 GB in all, 2 of them for `promised` papers; not meant to be committed) |
