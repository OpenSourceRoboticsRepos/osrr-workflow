# RAL 2018: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
2018 volume, whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2018:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
590 entries, no duplicate DOIs). `../RAL_2018.csv` holds the same exports
concatenated and is not read by the pipeline.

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

Each step adds columns to `RAL_2018_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
They were applied unchanged.

## Hand-reviewed corrections

All matches, all open-source and "publicly available" mentions in unmatched abstracts, and
all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 papers):** "software-created telemetry delays",
  "implementations examples for a long-reach tendon-driven manipulator", "particular
  implementations of our approach", "Implementation and experimentation on a custom-made
  … manipulator", and a paper that uses "the open source da Vinci research kit" (someone
  else's software).
- **Added (`OPEN_SOURCE_OWN`, 2 sentences):** HBST ("a compact open-source C++ header-only
  library") and "Quadcopter Tracks Quadcopter" ("We provide full open source to our
  algorithm"). An open-source gripper *hardware* design was not added.
- **Website picks:** no matched abstract links a project website.
- **Repository URLs:** all 3 URLs were checked with `git ls-remote`.
- **Docker (`DOCKER_MANUAL`):** `unsupervisedDeepHomographyRAL2018` set to `no`; "docker"
  appears only in folder names (`docker_folder/…`).

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 590 |
| Abstract mentions code availability | **15** (2.5%) |
| `available` | 15 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 15 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 3 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| No repository URL (no link at all, or the website has none) | 12 |
| **Cloned** | **3** (3 MB) |
| Repository not found | 0 |
| Invalid URL | 0 |

The 12 papers without a repository URL include well-known released code that the abstract
names but doesn't link: maplab, TOWR, DroNet, WaterGAN, QuEst and VI-RPE.

### Docker (3 cloned)

No repository gives Docker instructions or has Docker files.

### ROS (3 cloned)

| `readme_ros` | Repos |
|---|---|
| `yes` | **2** (`ethz-asl/segmatch`, `KumarRobotics/msckf_vio`), both ROS 1 (catkin, Kinetic) |
| `no` | 1 |

Both ROS repositories are catkin workspaces with `package.xml` files (4 and 1). SegMap's C++
library can also be used without ROS, but the README's build instructions use catkin.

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
| `available` papers with a link from a PDF | 4 (arXiv 2, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 1 (1 cloned) |
| `available` papers with a repository link now (all sources) | 12 of 15 |
| … cloned and inspected | 12 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 12 |
| … that need ROS (README) | 5 of 12 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| DroNet: Learning to Fly by Driving | available | `uzh-rpg/rpg_public_dronet` | GitHub search (checked by hand) | cloned |
| Gait and Trajectory Optimization for Legged Systems … | available | `ethz-adrl/towr` | GitHub search (checked by hand) | cloned |
| HBST: A Hamming Distance Embedding Binary Search Tree for … | available | `https://gitlab.com/srrg-software/srrg_hbst` | IEEE PDF (scan) | cloned |
| Maplab: An Open Framework for Research in Visual-Inertial … | available | `ethz-asl/maplab` | arXiv (scan) | cloned |
| Nonlinear State Estimation for Humanoid Robot Walking | available | `mrsp/serow` | IEEE PDF (scan) | cloned |
| QuEst: A Quaternion-Based Approach for Camera Motion … | available | `KavehFathian/QuEst` | GitHub search (checked by hand) | cloned |
| Real-Time 3-D Shape Instantiation From Single Fluoroscopy … | available | `SuzyZhou27/Stent-Graft-3D-Instantiation` | GitHub search (checked by hand) | cloned |
| VI-RPE: Visual-Inertial Relative Pose Estimation for … | available | `v4rl-ucy/vi_rpe` | GitHub search (checked by hand) | cloned |
| WaterGAN: Unsupervised Generative Network to Enable … | available | `kskin/WaterGAN` | arXiv (scan) | cloned |
| Ultimate SLAM? Combining Events, Images, and IMU for … | page_code | `uzh-rpg/rpg_ultimate_slam_open` | project page (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2018_code_available.csv` | The 15 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (3 MB; not meant to be committed) |
