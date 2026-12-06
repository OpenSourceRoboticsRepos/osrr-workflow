# TRO 2023: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2023 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2023: the hand-reviewed corrections and the results.

The input is `export_TRO_2023.csv`: the 317 papers with publication year 2023 in the three IEEE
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

Each step adds columns to `TRO_2023_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 2):** a review ("from both hardware and software aspects") and
  "numerical implementation of both approaches" (a guide inside the paper).
- **Added (`OPEN_SOURCE_OWN`, 4):** gafro ("the publicly available library gafro"), and three
  methods released inside larger projects: Crocoddyl (inverse-dynamics MPC), SAPIEN (the active
  stereo simulation) and Drake (the convex compliant contact model).
- **Links:** four are in the abstracts. The arXiv versions gave NEPTUNE, BALM (`hku-mars/BALM`, set
  by hand: the PDF cites it for its supplementary material), the multilayer mapping code
  (`ganlumomo/MultiLayerMapping`, named after the paper, rather than the segmentation fork linked
  first), the active stereo simulator `angli66/simsense` (the SAPIEN module the paper describes,
  rather than all of SAPIEN), the KU Leuven invariant descriptors (a GitLab subgroup project,
  `robotgenskill/public_code/invariants_mat`) and, for the `promised` RACER, its own
  `Robotics-STAR-Lab/RACER` (the PDF says "To be released at" FUEL, the group's earlier
  explorer). The GitHub search gave gafro, Crocoddyl and Drake (the libraries the abstracts name).
  The sampling-based mobile manipulator control paper gives no link in its IEEE PDF.
- **Shared rule changed:** `repo_root` cut every URL to owner/repo, so the GitLab subgroup project
  failed to clone; it now keeps the project path on GitLab servers (`../../pipeline/README.md`).
- **ROS (`ROS_MANUAL`):** Crocoddyl `optional` (as in ICRA 2020) and gafro `optional` ("standalone
  or within a catkin workspace"). Drake has 14 `package.xml` files but no ROS in its README (`no`,
  as in RA-L 2023).

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 317 |
| Abstract mentions code availability | **14** (4.4%) |
| `available` | 13 |
| `promised` | 1 |
| `data_only` | 0 |
| `page_code` (abstract silent on code, project page links it; counted apart) | 1 |

### Repositories for the 13 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 4 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| Repository found in the paper's PDF (arXiv or IEEE) | 5 |
| Repository found by the GitHub search (not given by the paper) | 3 |
| No repository URL | 1 |
| **Cloned** | **12** (5.3 GB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (12 cloned repositories of `available` papers)

- **Docker in the README:** 0. Own Docker files that the README doesn't mention: `idiap__gafro`.
- **ROS (`readme_ros`):** `no` 6, `yes` 4, `optional` 2.
- **pixi:** none.

### Repositories of the 1 `promised` paper

Kept out of the tables above, which cover `available` papers only. It has a repository link, cloned (the table below gives the Docker and ROS use).

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| An Unconstrained Convex Formulation of Compliant Contact | available | `RobotLocomotion/drake` | GitHub search | no | no |
| Close the Optical Sensing Domain Gap by Physics-Grounded Active … | available | `angli66/simsense` | PDF | no | no |
| Efficient Anytime CLF Reactive Planning System for a Bipedal Robot … | available | `UMich-BipedLab/CLF_reactive_planning_system` | abstract | no | yes (ROS 1) |
| Efficient and Consistent Bundle Adjustment on Lidar Point Clouds | available | `hku-mars/BALM` | PDF | no | yes (ROS 1) |
| Geometric Algebra for Optimal Control With Applications in … | available | `idiap/gafro` | GitHub search | files | optional (ROS 1) |
| Invariant Descriptors of Motion and Force Trajectories for … | available | `https://gitlab.kuleuven.be/robotgenskill/public_code/invariants_mat` | PDF | no | no |
| Inverse-Dynamics MPC via Nullspace Resolution | available | `loco-3d/crocoddyl` | GitHub search | no | optional (ROS 1) |
| Multitask Learning for Scalable and Dense Multilayer Bayesian Map … | available | `ganlumomo/MultiLayerMapping` | PDF | no | yes (ROS 1) |
| NEPTUNE: Nonentangling Trajectory Planning for Multiple Tethered … | available | `caomuqing/neptune` | PDF | no | yes (ROS 1) |
| Optimal and Robust Category-Level Perception: Object Pose and Shape … | available | `MIT-SPARK/PACE` | abstract | no | no |
| Probabilistic Framework for Hand–Eye and Robot–World Calibration $AX … | available | `hjhdog1/probabilisticAXYB` | abstract | no | no |
| Robust Sampling-Based Control of Mobile Manipulators for Interaction … | available | — | — |  |  |
| Uniform Passive Fault-Tolerant Control of a Quadcopter With One, … | available | `RflyBUAA/DegradedControl` | abstract | no | no |
| Learning Stable Models for Prediction and Control | page_code | `MurpheyLab/StableKoopmanOperators` | project page | no | no_readme |
| RACER: Rapid Collaborative Exploration With a Decentralized … | promised | `Robotics-STAR-Lab/RACER` | PDF | no | yes (ROS 1) |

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
| `available` papers with a link from a PDF | 5 (arXiv 5, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 0 |
| `page_code` papers (code only on the project page) | 1 (1 cloned) |
| `available` papers with a repository link now (all sources) | 12 of 13 |
| … cloned and inspected | 12 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 12 |
| … that need ROS (README) | 4 of 12 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| An Unconstrained Convex Formulation of Compliant Contact | available | `RobotLocomotion/drake` | GitHub search (checked by hand) | cloned |
| Close the Optical Sensing Domain Gap by Physics-Grounded … | available | `angli66/simsense` | arXiv (by hand) | cloned |
| Efficient and Consistent Bundle Adjustment on Lidar Point … | available | `hku-mars/BALM` | arXiv (by hand) | cloned |
| Geometric Algebra for Optimal Control With Applications in … | available | `idiap/gafro` | GitHub search (checked by hand) | cloned |
| Invariant Descriptors of Motion and Force Trajectories for … | available | `https://gitlab.kuleuven.be/robotgenskill/public_code/invariants_mat` | arXiv (by hand) | cloned |
| Inverse-Dynamics MPC via Nullspace Resolution | available | `loco-3d/crocoddyl` | GitHub search (checked by hand) | cloned |
| Multitask Learning for Scalable and Dense Multilayer … | available | `ganlumomo/MultiLayerMapping` | arXiv (by hand) | cloned |
| NEPTUNE: Nonentangling Trajectory Planning for Multiple … | available | `caomuqing/neptune` | arXiv (scan) | cloned |
| Learning Stable Models for Prediction and Control | page_code | `MurpheyLab/StableKoopmanOperators` | project page (checked by hand) | cloned |
| RACER: Rapid Collaborative Exploration With a … | promised | `Robotics-STAR-Lab/RACER` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2023.csv` | The 2023 papers of the IEEE Xplore exports (input) |
| `TRO_2023_code_available.csv` | The 15 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `websites/` | The fetched project pages, reused on reruns |
| `page_code.csv` | Papers whose project page links the code (`page_code`) |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (5.3 GB; on `/data`, not meant to be committed) |
