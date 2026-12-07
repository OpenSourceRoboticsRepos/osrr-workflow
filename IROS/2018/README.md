# IROS 2018: papers with available source code

This folder finds the papers of the *2018 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2018: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 2 files,
1,100 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2018_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): OPPT
  ("downloadable from http://...") is now a match, and `gestom/stroll_bearnav` is now
  `available` and cloned, since "we provide the navigation system" no longer counts as
  `data_only`.

## Hand-reviewed corrections

All 30 matches of the first run and the open-source mentions in the other abstracts were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 6 sentences):** someone else's software (HARK, ROS 2,
  XBotCore, "other available implementations") and "implementation" used for an algorithm
  or an experiment ("We provide an implementation on a bimanual robot", "a highly
  efficient implementation").
- **Added (`OPEN_SOURCE_OWN`, 8 sentences):** papers that call their own system
  open-source: Move Base Flex, ROS Reality, OpenSeqSLAM2.0, UNDERWORLDS, the Weed World
  simulator, the IRIS testbed, the HTC Vive tracking algorithm, and an avatar package
  "avaible in github public respository".
- **Website:** three websites are checked. Only one gives a repository (Visual Pushing
  and Grasping → `andyzeng/visual-pushing-grasping`); the `.ca` personal page is gone
  (HTTP 410) and the OPPT page redirects to the school home page. Two `goo.gl` short
  links can't be followed (the step 2 URL pattern doesn't accept them).
- **Docker (`DOCKER_MANUAL`):** SenseAct set to `no`; its "Create-Docker" is a docking
  task for the iRobot Create.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,100 |
| Abstract mentions code availability | **33** (3.0%) |
| `available` | 33 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 33 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 7 |
| Repository found on the project website (1 of 3 websites checked) | 1 |
| No repository URL (no link at all, or a link the pipeline can't follow) | 25 |
| **Cloned** | **8** (323 MB) |
| Repository not found | 0 |

Most 2018 abstracts say the code is available without giving a link, or point to a
library (ViSP, VINS-Mono) or a lab page.

### Docker and ROS (8 cloned repositories)

- **Docker:** no README gives Docker instructions and no repository has Docker files.
- **ROS:** 2 repositories need ROS 1 (`HKUST-Aerial-Robotics/open_quadtree_mapping`,
  `gestom/stroll_bearnav`).

### pixi

No repository uses or mentions pixi.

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
| `available` papers with a link from a PDF | 11 (arXiv 3, IEEE PDF 8) |
| `available` papers with a link from the GitHub search | 10 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 29 of 33 |
| … cloned and inspected | 28 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 3 of 28 |
| … that need ROS (README) | 9 of 28 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Tutorial on Quantitative Trajectory Evaluation for … | available | `uzh-rpg/rpg_trajectory_evaluation` | GitHub search (checked by hand) | cloned |
| A modular framework for model-based visual tracking using … | available | `lagadic/visp` | GitHub search (checked by hand) | cloned |
| Adaptive Baseline Monocular Dense Mapping with Inter-Frame … | available | `HKUST-Aerial-Robotics/Pinhole-Fisheye-Mapping` | GitHub search (checked by hand) | cloned |
| CROC: Convex Resolution of Centroidal Dynamics … | available | `humanoid-path-planner/hpp-bezier-com-traj` | GitHub search (checked by hand) | cloned |
| Cost Adaptation for Robust Decentralized Swarm Behaviour | available | `Breakend/SocraticSwarm` | GitHub search (checked by hand) | cloned |
| HTC Vive: Analysis and Accuracy Improvement | available | `asymingt/deepdive` | IEEE PDF (scan) | cloned |
| Hands and Faces, Fast: Mono-Camera User Detection Robust … | available | `AutonomyLab/autonomy_hri` | IEEE PDF (scan) | cloned |
| Intelligent Robotic IoT System (IRIS)Testbed | available | `ANRGUSC/iris-testbed` | GitHub search (checked by hand) | cloned |
| Interaction System Based on an Avatar Projected on a … | available | `DLMdevelopments/Hologram-pyramid` | IEEE PDF (scan) | cloned |
| LIMO: Lidar-Monocular Visual Odometry | available | `johannesgraeter/limo` | arXiv (scan) | **not found** |
| Minimax Iterative Dynamic Game: Application to Nonlinear … | available | `lakehanne/youbot` | arXiv (scan) | cloned |
| Modular Sensor Fusion for Semantic Segmentation | available | `ethz-asl/modular_semantic_segmentation` | arXiv (scan) | cloned |
| Move Base Flex A Highly Flexible Navigation Framework for … | available | `magazino/move_base_flex` | IEEE PDF (scan) | cloned |
| Online Temporal Calibration for Monocular Visual-Inertial … | available | `HKUST-Aerial-Robotics/VINS-Mono` | GitHub search (checked by hand) | cloned |
| OpenSeqSLAM2.0: An Open Source Toolbox for Visual Place … | available | `qcr/openseqslam2` | GitHub search (checked by hand) | cloned |
| Optimal Time Allocation for Quadrotor Trajectory Generation | available | `HKUST-Aerial-Robotics/TimeOptimizer` | GitHub search (checked by hand) | cloned |
| ROS Reality: A Virtual Reality Framework Using … | available | `h2r/ros_reality` | IEEE PDF (scan) | cloned |
| Real-Time Segmentation with Appearance, Motion and Geometry | available | `MSiam/RTMotSeg_Geom` | IEEE PDF (scan) | cloned |
| The HRC Model Set for Human-Robot Collaboration Research | available | `scazlab/human_robot_collaboration` | IEEE PDF (scan) | cloned |
| Towards Automatic 3D Shape Instantiation for Deployed … | available | `SuzyZhou27/Equally-weighted-Focal-U-Net` | GitHub search (checked by hand) | cloned |
| UNDERWORLDS: Cascading Situation Assessment for Robots | available | `underworlds-robot/underworlds` | IEEE PDF (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2018_code_available.csv` | The 33 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (323 MB; not meant to be committed) |
