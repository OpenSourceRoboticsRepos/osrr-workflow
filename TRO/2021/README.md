# TRO 2021: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2021 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2021: the hand-reviewed corrections and the results.

The input is `export_TRO_2021.csv`: the 180 papers with publication year 2021 in the three IEEE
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

Each step adds columns to `TRO_2021_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 1):** "An implementation of the proposed approach on quadrotor
  vehicles simulated" (simulation results).
- **Links:** three are in the abstract (`calirad` on Bitbucket, PoseRBPF, Empty Cities). The arXiv
  versions gave TEASER++, ESVO, `cycleBasedPGO` (Bitbucket) and, for RAPTOR, `Fast-Planner`
  ("To be released at"; RAPTOR's code is in that repository). The GitHub search gave ORB-SLAM3. The
  formation control paper gives no link in either PDF; the only repository found
  (`TriOmniwheel-Formation-Control`) is someone else's implementation citing it, so it was not taken.
- **ROS (`ROS_MANUAL`):** PoseRBPF is `optional` (it runs on datasets without ROS; a ROS Kinetic
  node only for the real-world demo), ORB-SLAM3 `optional` ("ROS (optional)") and TEASER++
  `optional` (a library; ROS is one of the listed ways to use it).

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 180 |
| Abstract mentions code availability | **9** (5.0%) |
| `available` | 9 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 9 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 3 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| Repository found in the paper's PDF (arXiv or IEEE) | 4 |
| Repository found by the GitHub search (not given by the paper) | 1 |
| No repository URL | 1 |
| **Cloned** | **8** (2.2 GB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (8 cloned repositories of `available` papers)

- **Docker in the README:** 1 (`FangBai__cycleBasedPGO`).
- **ROS (`readme_ros`):** `optional` 3, `yes` 3, `no` 2.
- **pixi:** none.

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| Empty Cities: A Dynamic-Object-Invariant Space for Visual SLAM | available | `bertabescos/EmptyCities_SLAM` | abstract | no | no |
| Event-Based Stereo Visual Odometry | available | `HKUST-Aerial-Robotics/ESVO` | PDF | no | yes (ROS 1) |
| ORB-SLAM3: An Accurate Open-Source Library for Visual, … | available | `UZ-SLAMLab/ORB_SLAM3` | GitHub search | no | optional (ROS 1) |
| PoseRBPF: A Rao–Blackwellized Particle Filter for 6-D Object Pose … | available | `NVlabs/PoseRBPF` | abstract | no | optional (ROS 1) |
| RAPTOR: Robust and Perception-Aware Trajectory Replanning for … | available | `HKUST-Aerial-Robotics/Fast-Planner` | PDF | no | yes (ROS 1) |
| Robust Distributed Planar Formation Control for Higher Order … | available | — | — |  |  |
| Sparse Pose Graph Optimization in Cycle Space | available | `https://bitbucket.org/FangBai/cycleBasedPGO` | PDF | README | no |
| Spatiotemporal Multisensor Calibration via Gaussian Processes Moving … | available | `https://bitbucket.org/unizg-fer-lamor/calirad` | abstract | no | yes (ROS 1) |
| TEASER: Fast and Certifiable Point Cloud Registration | available | `MIT-SPARK/TEASER-plusplus` | PDF | no | optional |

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
| `available` papers with a link from a PDF | 4 (arXiv 4, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 8 of 9 |
| … cloned and inspected | 8 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 8 |
| … that need ROS (README) | 3 of 8 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Event-Based Stereo Visual Odometry | available | `HKUST-Aerial-Robotics/ESVO` | arXiv (scan) | cloned |
| ORB-SLAM3: An Accurate Open-Source Library for Visual, … | available | `UZ-SLAMLab/ORB_SLAM3` | GitHub search (checked by hand) | cloned |
| RAPTOR: Robust and Perception-Aware Trajectory Replanning … | available | `HKUST-Aerial-Robotics/Fast-Planner` | arXiv (scan) | cloned |
| Sparse Pose Graph Optimization in Cycle Space | available | `https://bitbucket.org/FangBai/cycleBasedPGO` | arXiv (scan) | cloned |
| TEASER: Fast and Certifiable Point Cloud Registration | available | `MIT-SPARK/TEASER-plusplus` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2021.csv` | The 2021 papers of the IEEE Xplore exports (input) |
| `TRO_2021_code_available.csv` | The 9 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (2.2 GB; on `/data`, not meant to be committed) |
