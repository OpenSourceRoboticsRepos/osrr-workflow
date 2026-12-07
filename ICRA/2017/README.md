# ICRA 2017: papers with available source code

This folder finds the papers of the *2017 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2017:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
803 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2017_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was run with the merged rules (November 2026) and no change to `pipeline/`.

## Hand-reviewed corrections

All matches, and all open-source mentions in the other abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** "the implementation of transparent systems",
  "we will discuss the implementation of the resulting MPC" and TOMM's "we present the
  hardware, software and middleware components": none releases code.
- **Added (`OPEN_SOURCE_OWN`, 2 sentences):** the microMVP platform ("affordable, portable,
  and open source") and Duckietown ("All materials are available as open source"). The
  hydraulic simulation integrated into the open-source SOFA framework was not added.
- **Wrongly `promised`:** Duckietown's sentence goes on "…and the hope is that others in
  the community *will* adopt the platform", and the future-tense rule fires on "will". It
  has no repository URL, so nothing else changes.
- **ROS (`ROS_MANUAL`):** `gps_superball_public` was set to `no`: its README only matches
  ROS through a file path (`agent/ros/agent_superball.py`) and gives no ROS instructions,
  although the robot agent itself uses ROS.
- All 3 URLs were checked with `git ls-remote` before cloning.

## Results (November 2026)

| | Papers |
|---|---|
| Papers in the export | 803 |
| Abstract mentions code availability | **13** (1.6%) |
| `available` | 12 |
| `promised` | 1 (Duckietown, see above) |
| `data_only` | 0 |

| Repositories for the 12 `available` papers | Papers |
|---|---|
| Repository URL in the abstract | 1 (`utiasSTARS/sun-bcnn-vo`) |
| Repository found on the project website (2 of 2 websites) | 2 (`young-geng/gps_superball_public`, `andyzeng/apc-vision-toolbox`) |
| No repository URL | 9 |
| **Cloned** | **3** (333 MB) |

Abstracts from this period almost never contain links: none of the `available` papers
without a repository has any URL in its abstract (no code.google.com, personal or
university pages either), so repositories are only found through a project website linked
in the abstract. The numbers below are therefore a lower bound on the code actually
released.

- **Docker:** not mentioned; no container files.
- **ROS:** 1 of 3 READMEs requires ROS: `apc-vision-toolbox` (ROS 1: catkin packages,
  `roscore`), which has 3 `package.xml` files.
- **pixi:** none.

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
| `available` papers with a link from a PDF | 3 (arXiv 1, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 9 of 12 |
| … cloned and inspected | 9 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 9 |
| … that need ROS (README) | 4 of 9 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Driving in the Matrix: Can virtual worlds replace … | available | `umautobots/driving-in-the-matrix` | arXiv (scan) | cloned |
| Fast odometry and scene flow from RGB-D cameras based on … | available | `MarianoJT88/Joint-VO-SF` | GitHub search (checked by hand) | cloned |
| Gesture-based robot control: Design challenges and … | available | `EmaroLab/HMPy` | IEEE PDF (scan) | cloned |
| Real-time monocular dense mapping on aerial robots using … | available | `dvorak0/VI-MEAN` | GitHub search (checked by hand) | cloned |
| SegMatch: Segment based place recognition in 3D point clouds | available | `ethz-asl/segmap` | GitHub search (checked by hand) | cloned |
| Towards real-time 3D sound sources mapping with linear … | available | `daobilige-su/SSM_LinearArray` | IEEE PDF (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore export (input) |
| `ICRA_2017_code_available.csv` | The 13 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (333 MB; not meant to be committed) |
