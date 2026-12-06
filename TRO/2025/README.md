# TRO 2025: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2025 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2025: the hand-reviewed corrections and the results.

The input is `export_TRO_2025.csv`: the 372 papers with publication year 2025 in the three IEEE
Xplore exports of T-RO (`../export*.csv`; `../README.md` explains the split). It holds no front
matter and no duplicate DOIs.

## Steps

Run the steps from this folder, in this order (`../../CLAUDE.md` and `../../pipeline/README.md`
explain each one):

```bash
python3 ../../pipeline/filter_code_available.py   # 1.  filter the abstracts
python3 ../../pipeline/add_page_code.py           # 1b. papers whose project page links the code (page_code.csv)
python3 ../../pipeline/find_repos_on_websites.py  # 2.  look for repositories on the project websites
python3 ../../pipeline/add_pdf_links.py           # 2b. links found in the PDFs (pdf_links.csv)
python3 ../../pipeline/add_search_links.py        # 2c. links found by the GitHub search (search_links.csv)
python3 ../../pipeline/list_repos.py              # 3a. write repos/urls.txt
../../pipeline/clone.sh                           # 3b. clone the repositories
python3 ../../pipeline/add_clone_status.py        # 4.  record which repositories were cloned
python3 ../../pipeline/check_docker.py            # 5.  Docker usage
python3 ../../pipeline/check_ros.py               # 6.  ROS usage
python3 ../../pipeline/check_pixi.py              # 7.  pixi usage
python3 ../../pipeline/add_forks.py               # 8.  copies in the GitHub organization
```

Each step adds columns to `TRO_2025_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 3):** "implementation" as use of a method, future work, and a
  related-work sentence on other people's code.
- **Added (`OPEN_SOURCE_OWN`, 9):** SlideSLAM, a soft continuum robot simulation toolbox,
  sqrt-VINS, a differentiable contact model in Drake, TacFlex, ACSim ("will make the simulator
  open-source", `promised`), AQUA-SLAM ("will be made open-source", `promised`), the narrow-tunnel
  flights and the constrained dynamics algorithms in Pinocchio.
- **Links:** one is in an abstract (`steam_icp`) and one on a website (TacFlex). The arXiv versions
  and IEEE PDFs gave 14 for `available` papers and 3 for `promised` ones. Set or corrected by
  hand: `ROAM-Lab-ND/generalized_rbda` and `IbrahimSquared/accelerated-RS-planner` (an underscore
  and a hyphen lost in the PDF text), the narrow-tunnel `FINT`, sqrt-VINS, Primitive-Swarm
  (`ZJU-FAST-Lab/Primitive-Planner`), AQUA-SLAM and CURL-SLAM (footnotes the scan left unpicked).
  `DLR-RM/PK-ROKED`, named after the paper's method, has been **empty** since it was created
  (August 2024), so that `available` paper's code is not actually released. The GitHub search
  gave SlideSLAM (`KumarRobotics/SLIDE_SLAM`; the search's pick was a 1-star copy), BotVIO,
  FAST-LIVO2, ProxDDP's library `aligator`, Pinocchio and Drake (the libraries the abstracts
  name), and for `promised` papers GS-LIVO and ACSim. No link: the soft continuum robot framework
  and the active view planning paper (IEEE PDFs), and the `promised` FIRI, whose PDF links only
  the solvers it compares.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** `optional` for sqrt-VINS (ROS 1, ROS 2 or ROS-free
  builds, as OpenVINS in ICRA 2020), Pinocchio (a library; ROS packages are one install option)
  and `closed-chain-affordance` (its ROS 2 interface is a separate repository); `data` for
  `prob_mesh_mapping` (plain CMake; only its flight datasets are ROS bags); FALCON is ROS 1 only
  (ROS 2 is an unchecked to-do item). SlideSLAM stays ROS 1 and ROS 2: the default branch is ROS 1
  Noetic, and the README documents a ROS 2 port on another branch.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 372 |
| Abstract mentions code availability | **28** (7.5%) |
| `available` | 22 |
| `promised` | 6 |
| `data_only` | 0 |
| `page_code` (abstract silent on code, project page links it; counted apart) | 1 |

### Repositories for the 22 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 1 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| Repository found in the paper's PDF (arXiv or IEEE) | 12 |
| Repository found by the GitHub search (not given by the paper) | 6 |
| No repository URL | 2 |
| **Cloned** | **20** (3.8 GB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (20 cloned repositories of `available` papers)

- **Docker in the README:** 5 (`KumarRobotics__SLIDE_SLAM`, `rpng__sqrtVINS`, `ROAM-Lab-ND__generalized_rbda`, `utiasASRL__steam_icp`, `stack-of-tasks__pinocchio`).
- **ROS (`readme_ros`):** `no` 8, `yes` 7, `optional` 3, `data` 1, `no_readme` 1.
- **pixi:** `Simple-Robotics__aligator`, `stack-of-tasks__pinocchio`.

### Repositories of the 6 `promised` papers

Kept out of the tables above, which cover `available` papers only. 5 of them have a repository link, and 5 were cloned (the table below gives the Docker and ROS use).

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| √VINS: Robust and Ultrafast Square-Root Filter-Based 3D Motion … | available | `rpng/sqrtVINS` | PDF | README | optional (ROS 1 and 2) |
| A Closed-Chain Approach to Generating Affordance Joint Trajectories … | available | `UTNuclearRoboticsPublic/closed-chain-affordance` | PDF | no | optional (ROS 2) |
| A Propagation Perspective on Recursive Forward Dynamics for Systems … | available | `ROAM-Lab-ND/generalized_rbda` | PDF | README | no |
| A Static Modeling and Evaluation Framework for Soft Continuum Robots … | available | — | — |  |  |
| Accelerated Reeds–Shepp and Underspecified Reeds–Shepp Algorithms … | available | `IbrahimSquared/accelerated-RS-planner` | PDF | no | no |
| Autonomous Flights Inside Narrow Tunnels | available | `HKUST-Aerial-Robotics/FINT` | PDF | no | yes (ROS 1) |
| BotVIO: A Lightweight Transformer-Based Visual–Inertial Odometry for … | available | `wenhuiwei-ustc/BotVIO` | GitHub search | no | no |
| Constrained Articulated Body Dynamics Algorithms | available | `stack-of-tasks/pinocchio` | GitHub search | README | optional (ROS 1 and 2) |
| Continuous-Time Radar-Inertial and Lidar-Inertial Odometry Using a … | available | `utiasASRL/steam_icp` | abstract | README | yes (ROS 2) |
| ERPoT: Effective and Reliable Pose Tracking for Mobile Robots Using … | available | `ghm0819/ERPoT` | PDF | no | yes (ROS 1) |
| ESVO2: Direct Visual-Inertial Odometry With Stereo Event Cameras | available | `NAIL-HNU/ESVO2` | PDF | no | yes (ROS 1) |
| FALCON: Fast Autonomous Aerial Exploration Using Coverage Path … | available | `HKUST-Aerial-Robotics/FALCON` | PDF | no | yes (ROS 1) |
| FAST-LIVO2: Fast, Direct LiDAR–Inertial–Visual Odometry | available | `hku-mars/FAST-LIVO2` | GitHub search | no | yes (ROS 1) |
| Help Me Through: Imitation Learning Based Active View Planning to … | available | — | — |  |  |
| Irrotational Contact Fields | available | `RobotLocomotion/drake` | GitHub search | no | no |
| Leveraging Probabilistic Meshes for Robust LiDAR Mapping | available | `grvcPerception/prob_mesh_mapping` | PDF | no | data |
| ProxDDP: Proximal Constrained Trajectory Optimization | available | `Simple-Robotics/aligator` | GitHub search | no | no |
| SDPRLayers: Certifiable Backpropagation Through Polynomial … | available | `utiasASRL/sdprlayer` | PDF | no | no |
| Seeing Through Uncertainty: Robot Pose Estimation Based on Imperfect … | available | `DLR-RM/PK-ROKED` | PDF | no | no_readme |
| SlideSLAM: Sparse, Lightweight, Decentralized Metric-Semantic SLAM … | available | `KumarRobotics/SLIDE_SLAM` | GitHub search | README | yes (ROS 1 and 2) |
| State Estimation for Continuum Multirobot Systems on SE(3) | available | `SvenLilge/Continuum-MultiRobot-Estimation` | PDF | no | no |
| TacFlex: Multimode Tactile Imprints Simulation for Visuotactile … | available | `Zhang-Chaofan/TacFlex` | project website | no | no |
| GCBF+: A Neural Graph Control Barrier Function Framework for … | page_code | `MIT-REALM/gcbfplus` | project page | no | no |
| ACSim: A Novel Acoustic Camera Simulator With Recursive Ray Tracing, … | promised | `sollynoay/ACSim` | GitHub search | no | no |
| AQUA-SLAM: Tightly Coupled Underwater Acoustic-Visual-Inertial SLAM … | promised | `SenseRoboticsLab/AQUA-SLAM` | PDF | README | yes (ROS 1) |
| CURL-SLAM: Continuous and Compact LiDAR Mapping | promised | `SenseRoboticsLab/CURL-SLAM` | PDF | README | yes (ROS 1) |
| Fast Iterative Region Inflation for Computing Large 2-D/3-D Convex … | promised | — | — |  |  |
| GS-LIVO: Real-Time LiDAR, Inertial, and Visual Multisensor Fused … | promised | `HKUST-Aerial-Robotics/GS-LIVO` | GitHub search | no | no |
| Primitive-Swarm: An Ultra-Lightweight and Scalable Planner for … | promised | `ZJU-FAST-Lab/Primitive-Planner` | PDF | no | yes (ROS 1) |

## Repositories found in PDFs, by GitHub search and on project pages (2026-12-06)

T-RO abstracts almost never contain a link (21 of the 2,603 in 2015–2026 name a code host), so for
the papers without one the arXiv versions (downloaded by `pipeline/find_arxiv.py`) and the IEEE PDFs
(downloaded by hand) were scanned (`pipeline/scan_pdfs.py`), and GitHub was searched by title
(`pipeline/find_github.py`). This was done on 2026-12-06, when T-RO was added, so the tables above
include these links. Every pick was checked by hand (`pdf_links.csv`), and every Docker and ROS
match of the clones reviewed (overrides in `curation.py`). Links from the GitHub search
(`search_links.csv`) are **not given by the paper**: the repository gives the paper's title and is
tied to an author, or was found by hand (the note in `search_links.csv` says how); they are counted
apart from the authors' own links. Papers with code status `page_code` say nothing about code in
their abstract but link a project page that links the paper's own repository (`page_code.csv`).

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 12 (arXiv 7, IEEE PDF 5) |
| `available` papers with a link from the GitHub search | 6 |
| `promised` papers with a link from a PDF / the GitHub search | 3 / 2 |
| `page_code` papers (code only on the project page) | 1 (1 cloned) |
| `available` papers with a repository link now (all sources) | 20 of 22 |
| … cloned and inspected | 20 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 5 of 20 |
| … that need ROS (README) | 7 of 20 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| $\sqrt{\mathbf {VINS}}$: Robust and Ultrafast Square-Root … | available | `rpng/sqrtVINS` | arXiv (by hand) | cloned |
| A Closed-Chain Approach to Generating Affordance Joint … | available | `UTNuclearRoboticsPublic/closed-chain-affordance` | IEEE PDF (scan) | cloned |
| A Propagation Perspective on Recursive Forward Dynamics … | available | `ROAM-Lab-ND/generalized_rbda` | arXiv (by hand) | cloned |
| Accelerated Reeds–Shepp and Underspecified Reeds–Shepp … | available | `IbrahimSquared/accelerated-RS-planner` | IEEE PDF (by hand) | cloned |
| Autonomous Flights Inside Narrow Tunnels | available | `HKUST-Aerial-Robotics/FINT` | arXiv (by hand) | cloned |
| BotVIO: A Lightweight Transformer-Based Visual–Inertial … | available | `wenhuiwei-ustc/BotVIO` | GitHub search (checked by hand) | cloned |
| Constrained Articulated Body Dynamics Algorithms | available | `stack-of-tasks/pinocchio` | GitHub search (checked by hand) | cloned |
| ERPoT: Effective and Reliable Pose Tracking for Mobile … | available | `ghm0819/ERPoT` | arXiv (scan) | cloned |
| ESVO2: Direct Visual-Inertial Odometry With Stereo Event … | available | `NAIL-HNU/ESVO2` | arXiv (scan) | cloned |
| FALCON: Fast Autonomous Aerial Exploration Using Coverage … | available | `HKUST-Aerial-Robotics/FALCON` | arXiv (scan) | cloned |
| FAST-LIVO2: Fast, Direct LiDAR–Inertial–Visual Odometry | available | `hku-mars/FAST-LIVO2` | GitHub search (checked by hand) | cloned |
| Irrotational Contact Fields | available | `RobotLocomotion/drake` | GitHub search (checked by hand) | cloned |
| Leveraging Probabilistic Meshes for Robust LiDAR Mapping | available | `grvcPerception/prob_mesh_mapping` | IEEE PDF (by hand) | cloned |
| ProxDDP: Proximal Constrained Trajectory Optimization | available | `Simple-Robotics/aligator` | GitHub search (checked by hand) | cloned |
| SDPRLayers: Certifiable Backpropagation Through Polynomial … | available | `utiasASRL/sdprlayer` | arXiv (scan) | cloned |
| Seeing Through Uncertainty: Robot Pose Estimation Based on … | available | `DLR-RM/PK-ROKED` | IEEE PDF (by hand) | cloned |
| SlideSLAM: Sparse, Lightweight, Decentralized … | available | `KumarRobotics/SLIDE_SLAM` | GitHub search (checked by hand) | cloned |
| State Estimation for Continuum Multirobot Systems on SE(3) | available | `SvenLilge/Continuum-MultiRobot-Estimation` | IEEE PDF (scan) | cloned |
| GCBF+: A Neural Graph Control Barrier Function Framework … | page_code | `MIT-REALM/gcbfplus` | project page (checked by hand) | cloned |
| ACSim: A Novel Acoustic Camera Simulator With Recursive … | promised | `sollynoay/ACSim` | GitHub search (checked by hand) | cloned |
| AQUA-SLAM: Tightly Coupled Underwater … | promised | `SenseRoboticsLab/AQUA-SLAM` | arXiv (by hand) | cloned |
| CURL-SLAM: Continuous and Compact LiDAR Mapping | promised | `SenseRoboticsLab/CURL-SLAM` | arXiv (by hand) | cloned |
| GS-LIVO: Real-Time LiDAR, Inertial, and Visual Multisensor … | promised | `HKUST-Aerial-Robotics/GS-LIVO` | GitHub search (checked by hand) | cloned |
| Primitive-Swarm: An Ultra-Lightweight and Scalable Planner … | promised | `ZJU-FAST-Lab/Primitive-Planner` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2025.csv` | The 2025 papers of the IEEE Xplore exports (input) |
| `TRO_2025_code_available.csv` | The 29 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `websites/` | The fetched project pages, reused on reruns |
| `page_code.csv` | Papers whose project page links the code (`page_code`) |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (3.8 GB; on `/data`, not meant to be committed) |
