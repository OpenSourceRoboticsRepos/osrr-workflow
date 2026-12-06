# TRO 2024: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2024 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2024: the hand-reviewed corrections and the results.

The input is `export_TRO_2024.csv`: the 275 papers with publication year 2024 in the three IEEE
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

Each step adds columns to `TRO_2024_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 5):** "implementation" as deployment of an assistive robot,
  code generation and "software" as topics, a method description, and a SLAM survey's "list of
  open-source SLAM implementations" (other people's code).
- **Added (`OPEN_SOURCE_OWN`, 1):** the Sim2Real protocol ("will be open-sourced", so `promised`).
- **Links:** no abstract gives one. The arXiv versions gave five: the fast path planning package,
  Contactbench, the MERL estimator (`merlresearch/LIP4RobotInverseDynamics`, whose README cites
  this paper), CMax-SLAM and CineMPC. The last two lost an underscore in the PDF text
  (`cmax slam`, `CineMPC ros`), so they were set by hand to `tub-rip/cmax_slam` and
  `ppueyor/CineMPC_ros`. The GitHub search gave NR-SLAM, the RTK visual-inertial navigation and,
  for the `promised` Sim2Real protocol, the ManiSkill-ViTac 2024 challenge repository, whose
  README cites the paper. The Kubernetes orchestration paper gives no link in its IEEE PDF.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** CMax-SLAM's README only links its `docs/`, but it is a
  catkin package run with `roslaunch`: set to `yes`, ROS 1.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 275 |
| Abstract mentions code availability | **9** (3.3%) |
| `available` | 8 |
| `promised` | 1 |
| `data_only` | 0 |

### Repositories for the 8 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| Repository found in the paper's PDF (arXiv or IEEE) | 5 |
| Repository found by the GitHub search (not given by the paper) | 2 |
| No repository URL | 1 |
| **Cloned** | **7** (117 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (7 cloned repositories of `available` papers)

- **Docker in the README:** 0.
- **ROS (`readme_ros`):** `no` 4, `yes` 3.
- **pixi:** none.

### Repositories of the 1 `promised` paper

Kept out of the tables above, which cover `available` papers only. It has a repository link, cloned (the table below gives the Docker and ROS use).

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| A Black-Box Physics-Informed Estimator Based on Gaussian Process … | available | `merlresearch/LIP4RobotInverseDynamics` | PDF | no | no |
| A Sliding Window Filter With GNSS-State Constraint for … | available | `xiaohong-huang/RTK-Visual-Inertial-Navigation` | GitHub search | no | yes (ROS 1) |
| CMax-SLAM: Event-Based Rotational-Motion Bundle Adjustment and SLAM … | available | `tub-rip/cmax_slam` | PDF | no | yes (ROS 1) |
| CineMPC: A Fully Autonomous Drone Cinematography System … | available | `ppueyor/CineMPC_ros` | PDF | no | yes (ROS 1) |
| Contact Models in Robotics: A Comparative Analysis | available | `Simple-Robotics/contactbench` | PDF | no | no |
| Enabling Kubernetes Orchestration of Mixed-Criticality Software for … | available | — | — |  |  |
| Fast Path Planning Through Large Collections of Safe Boxes | available | `cvxgrp/fastpathplanning` | PDF | no | no |
| NR-SLAM: Nonrigid Monocular SLAM | available | `endomapper/NR-SLAM` | GitHub search | no | no |
| General-Purpose Sim2Real Protocol for Learning Contact-Rich … | promised | `callmeray/ManiSkill-ViTac2024` | GitHub search | no | no |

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
| `available` papers with a link from the GitHub search | 2 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 1 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 7 of 8 |
| … cloned and inspected | 7 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 7 |
| … that need ROS (README) | 3 of 7 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Black-Box Physics-Informed Estimator Based on Gaussian … | available | `merlresearch/LIP4RobotInverseDynamics` | arXiv (by hand) | cloned |
| A Sliding Window Filter With GNSS-State Constraint for … | available | `xiaohong-huang/RTK-Visual-Inertial-Navigation` | GitHub search (checked by hand) | cloned |
| CMax-SLAM: Event-Based Rotational-Motion Bundle Adjustment … | available | `tub-rip/cmax_slam` | arXiv (by hand) | cloned |
| CineMPC: A Fully Autonomous Drone Cinematography System … | available | `ppueyor/CineMPC_ros` | arXiv (by hand) | cloned |
| Contact Models in Robotics: A Comparative Analysis | available | `Simple-Robotics/contactbench` | arXiv (scan) | cloned |
| Fast Path Planning Through Large Collections of Safe Boxes | available | `cvxgrp/fastpathplanning` | arXiv (scan) | cloned |
| NR-SLAM: Nonrigid Monocular SLAM | available | `endomapper/NR-SLAM` | GitHub search (checked by hand) | cloned |
| General-Purpose Sim2Real Protocol for Learning … | promised | `callmeray/ManiSkill-ViTac2024` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2024.csv` | The 2024 papers of the IEEE Xplore exports (input) |
| `TRO_2024_code_available.csv` | The 9 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (117 MB; on `/data`, not meant to be committed) |
