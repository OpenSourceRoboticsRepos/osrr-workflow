# TRO 2018: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2018 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2018: the hand-reviewed corrections and the results.

The input is `export_TRO_2018.csv`: the 154 papers with publication year 2018 in the three IEEE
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

Each step adds columns to `TRO_2018_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Corrections in step 1:** none.
- **Links:** VINS-Mono's is in the abstract. Two came from GitHub: the acyclic contact planner's
  `humanoid-path-planner/hpp-rbprm` (found by the search) and the symmetric range flow odometry's
  `MAPIRlab/srf_laser_odometry` (found by hand in the authors' lab account; its description is the
  paper's title). Neither the arXiv nor the IEEE PDF of the latter gives a link.
- **ROS (`ROS_VERSION`):** VINS-Mono is ROS 1 (Kinetic): "rolling shutter" matched the ROS 2
  distribution "rolling", as in ICRA and IROS 2018. `srf_laser_odometry` is a catkin package whose
  README names ROS only through `mrpt_bridge`, so its version was set to ROS 1 by hand.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 154 |
| Abstract mentions code availability | **3** (1.9%) |
| `available` | 3 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 3 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 1 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| Repository found in the paper's PDF (arXiv or IEEE) | 0 |
| Repository found by the GitHub search (not given by the paper) | 2 |
| No repository URL | 0 |
| **Cloned** | **3** (173 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (3 cloned repositories of `available` papers)

- **Docker in the README:** 1 (`HKUST-Aerial-Robotics__VINS-Mono`).
- **ROS (`readme_ros`):** `yes` 2, `no` 1.
- **pixi:** none.

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| An Efficient Acyclic Contact Planner for Multiped Robots | available | `humanoid-path-planner/hpp-rbprm` | GitHub search | no | no |
| Robust Planar Odometry Based on Symmetric Range Flow and Multiscan … | available | `MAPIRlab/srf_laser_odometry` | GitHub search | no | yes (ROS 1) |
| VINS-Mono: A Robust and Versatile Monocular Visual-Inertial State … | available | `HKUST-Aerial-Robotics/VINS-Mono` | abstract | README | yes (ROS 1) |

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
| `available` papers with a link from a PDF | 0 (arXiv 0, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 2 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 3 of 3 |
| … cloned and inspected | 3 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 3 |
| … that need ROS (README) | 2 of 3 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| An Efficient Acyclic Contact Planner for Multiped Robots | available | `humanoid-path-planner/hpp-rbprm` | GitHub search (checked by hand) | cloned |
| Robust Planar Odometry Based on Symmetric Range Flow and … | available | `MAPIRlab/srf_laser_odometry` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2018.csv` | The 2018 papers of the IEEE Xplore exports (input) |
| `TRO_2018_code_available.csv` | The 3 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (173 MB; on `/data`, not meant to be committed) |
