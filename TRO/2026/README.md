# TRO 2026: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2026 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2026: the hand-reviewed corrections and the results.

The input is `export_TRO_2026.csv`: the 278 papers with publication year 2026 in the three IEEE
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

Each step adds columns to `TRO_2026_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 1):** a method description ("the same implementation of
  measurement-based factors"; the release is the next sentence).
- **Added (`OPEN_SOURCE_OWN`, 5):** Holistic Fusion, MagRobot, the Reeds–Shepp marching solver, the
  MVIO initialization pipeline, and "codebases" (plural, which the generic code word misses).
- **Links:** two are in abstracts (`pypose/bae`, `KoopmanRobo`) and one on a website (EVSnow). The
  arXiv versions and IEEE PDFs gave nine, among them the MVIO initialization's
  `cyclops-double-blind/cyclops` (an anonymous account from the review, which the README calls the
  paper's supplementary material). The GitHub search gave the POE kinematic identification `DMH`,
  and three were found by hand: MagRobot (`MagRobotics/MagRobot`; the search's pick is a
  third-party Linux guide), the Reeds–Shepp marching solver (`IbrahimSquared/reeds-shepp-marching`,
  in the first author's account, which the 2025 paper links; its README cites this paper) and, for
  the `promised` eAP dataset paper, `NAIL-HNU/eAP_dataset` (linked from the project page the IEEE
  PDF gives). The discrete-time Gaussian process mixtures paper gives no link of its own (its IEEE
  PDF links only `MPlib`, a tool it uses).
- **ROS (`ROS_MANUAL`):** Holistic Fusion `optional` (the core library is ROS-independent; ROS 1
  and ROS 2 wrappers are separate packages) and `cyclops` `optional` (its ROS wrapper is the
  separate repository `cyclops_ros`).

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 278 |
| Abstract mentions code availability | **17** (6.1%) |
| `available` | 15 |
| `promised` | 2 |
| `data_only` | 0 |

### Repositories for the 15 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 2 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| Repository found in the paper's PDF (arXiv or IEEE) | 8 |
| Repository found by the GitHub search (not given by the paper) | 3 |
| No repository URL | 1 |
| **Cloned** | **14** (2.2 GB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (14 cloned repositories of `available` papers)

- **Docker in the README:** 1 (`ACFR-RPG__DynOSAM`). Own Docker files that the README doesn't mention: `leggedrobotics__holistic_fusion`, `pypose__bae`.
- **ROS (`readme_ros`):** `no` 10, `optional` 2, `yes` 2.
- **pixi:** none.

### Repositories of the 2 `promised` papers

Kept out of the tables above, which cover `available` papers only. 2 of them have a repository link, and 2 were cloned (the table below gives the Docker and ROS use).

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| A Fifth-Order POE-Based Method for Kinematic Identification and … | available | `fengyu1993/DMH` | GitHub search | no | no |
| A New Approach to Motion Planning in 3-D for a Dubins Vehicle: … | available | `DeepakPrakashKumar/Motion-planning-on-sphere` | PDF | no | no |
| A Third-Order Gaussian Process Trajectory Representation Framework … | available | `brytsknguyen/gptr` | PDF | no | yes (ROS 1 and 2) |
| Affine EKF: Exploring and Utilizing Sufficient and Necessary … | available | `YangSONG-SLAM/Affine-EKF` | PDF | no | no |
| Bundle Adjustment in the Eager Mode | available | `pypose/bae` | abstract | files | no |
| Diffusion-Based Impedance Learning for Contact-Rich Manipulation Tasks | available | `StrokeAIRobotics/Diffusion-Based-Impedance-Learning_T-RO` | PDF | no | no |
| DynoSAM: Open-Source Smoothing and Mapping Framework for Dynamic SLAM | available | `ACFR-RPG/DynOSAM` | PDF | README | yes (ROS 2) |
| Event-Based Desnowing for Autonomous Driving | available | `uzh-rpg/EVSnow` | project website | no | no |
| Fast and Robust Online Initialization of Monocular Visual-Inertial … | available | `cyclops-double-blind/cyclops` | PDF | no | optional |
| Holistic Fusion: Task- and Setup-Agnostic Robot Localization and … | available | `leggedrobotics/holistic_fusion` | PDF | files | optional (ROS 1 and 2) |
| Kinematically Constrained Marching for Optimal Reeds–Shepp … | available | `IbrahimSquared/reeds-shepp-marching` | GitHub search | no | no |
| Koopman Operators in Robot Learning | available | `sunnyshi0310/KoopmanRobo` | abstract | no | no |
| Learning Robot Safety From Sparse Human Feedback Using Conformal … | available | `StanfordMSL/conformal-safety-learning` | PDF | no | no |
| MagRobot: An Open Simulator for Magnetically Navigated Robots | available | `MagRobotics/MagRobot` | GitHub search | no | no |
| The Unreasonable Effectiveness of Discrete-Time Gaussian Process … | available | — | — |  |  |
| Is Diversity All You Need for Scalable Robotic Manipulation? | promised | `OpenDriveLab/AgiBot-World` | PDF | no | no |
| Toward Deep Representation Learning for Event-Enhanced Visual … | promised | `NAIL-HNU/eAP_dataset` | GitHub search | no | no |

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
| `available` papers with a link from a PDF | 8 (arXiv 7, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 1 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 14 of 15 |
| … cloned and inspected | 14 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 14 |
| … that need ROS (README) | 2 of 14 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Fifth-Order POE-Based Method for Kinematic … | available | `fengyu1993/DMH` | GitHub search (checked by hand) | cloned |
| A New Approach to Motion Planning in 3-D for a Dubins … | available | `DeepakPrakashKumar/Motion-planning-on-sphere` | arXiv (scan) | cloned |
| A Third-Order Gaussian Process Trajectory Representation … | available | `brytsknguyen/gptr` | arXiv (scan) | cloned |
| Affine EKF: Exploring and Utilizing Sufficient and … | available | `YangSONG-SLAM/Affine-EKF` | arXiv (scan) | cloned |
| Diffusion-Based Impedance Learning for Contact-Rich … | available | `StrokeAIRobotics/Diffusion-Based-Impedance-Learning_T-RO` | arXiv (scan) | cloned |
| DynoSAM: Open-Source Smoothing and Mapping Framework for … | available | `ACFR-RPG/DynOSAM` | arXiv (scan) | cloned |
| Fast and Robust Online Initialization of Monocular … | available | `cyclops-double-blind/cyclops` | IEEE PDF (by hand) | cloned |
| Holistic Fusion: Task- and Setup-Agnostic Robot … | available | `leggedrobotics/holistic_fusion` | arXiv (scan) | cloned |
| Kinematically Constrained Marching for Optimal Reeds–Shepp … | available | `IbrahimSquared/reeds-shepp-marching` | GitHub search (checked by hand) | cloned |
| Learning Robot Safety From Sparse Human Feedback Using … | available | `StanfordMSL/conformal-safety-learning` | arXiv (scan) | cloned |
| MagRobot: An Open Simulator for Magnetically Navigated … | available | `MagRobotics/MagRobot` | GitHub search (checked by hand) | cloned |
| Is Diversity All You Need for Scalable Robotic Manipulation? | promised | `OpenDriveLab/AgiBot-World` | arXiv (scan) | cloned |
| Toward Deep Representation Learning for Event-Enhanced … | promised | `NAIL-HNU/eAP_dataset` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2026.csv` | The 2026 papers of the IEEE Xplore exports (input) |
| `TRO_2026_code_available.csv` | The 17 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `websites/` | The fetched project pages, reused on reruns |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (2.2 GB; on `/data`, not meant to be committed) |
