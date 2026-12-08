# RAL 2017: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
2017 volume, whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2017:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
322 entries, no duplicate DOIs). `../RAL_2017.csv` holds the same exports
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

Each step adds columns to `RAL_2017_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
They were applied unchanged.

## Hand-reviewed corrections

All matches, all open-source and "publicly available" mentions in unmatched abstracts, and
all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 papers):** "The performance of CODE is tested" (CODE is the
  name of a descriptor) and Shakey 2016, which "leverages mostly open-source software"
  written by others.
- **Added (`OPEN_SOURCE_OWN`, 2 sentences):** the ADA micro underwater vehicle ("open-source
  hardware and firmware") and ARK, augmented reality for Kilobots ("an open-source tool").
  The ROUGHIE glider, "an open-source … vehicle", was already matched and kept.
- **Website picks:** the only website, `sites.google.com/site/3dhopd` (3DHoPD), is a
  classic Google Site that now redirects to a Google sign-in page, so no repository was
  found.
- **Repository URLs:** the one URL (`bitbucket.org/jesusbriales/cartan-sync`) was checked
  with `git ls-remote`.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 322 |
| Abstract mentions code availability | **7** (2.2%) |
| `available` | 7 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 7 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 1 |
| Repository found on the project website (0 of the 1 websites checked) | 0 |
| No repository URL (no link at all, or the website has none) | 6 |
| **Cloned** | **1** (65 MB) |
| Repository not found | 0 |
| Invalid URL | 0 |

The 6 papers without a repository say the code is released (MATLAB implementation, "open-source
code of our method", ADA, ARK, ROUGHIE) but give no link, or (3DHoPD) a dead page.

### Docker (1 cloned)

`jesusbriales/cartan-sync` (Bitbucket) mentions neither Docker, ROS nor pixi and has none of
their files.

### ROS (1 cloned)

No cloned repository uses or mentions ROS, and none contains a `package.xml`.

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
| `available` papers with a link from a PDF | 1 (arXiv 0, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 6 of 7 |
| … cloned and inspected | 6 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 6 |
| … that need ROS (README) | 1 of 6 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| 3DHoPD: A Fast Low-Dimensional 3-D Descriptor | available | `saimanoj18/3DHoPD` | GitHub search (checked by hand) | cloned |
| ARK: Augmented Reality for Kilobots | available | `DiODeProject/KilobotArena` | GitHub search (checked by hand) | cloned |
| An Analytic Approach to Converting POE Parameters Into D–H … | available | `star2dust/Robotics-Toolbox` | GitHub search (checked by hand) | cloned |
| Design and Adaptive Depth Control of a Micro Diving Agent | available | `JohannLange/ADA_AFFL` | IEEE PDF (scan) | cloned |

## Code known from an earlier study (2026-12-08)

*Try to Start It! The Challenge of Reusing Code in Robotics Research* (E. Cervera, IEEE RA-L 4(1),
2019) studied the code of ICRA 2017 papers, including five RA-L 2017 papers presented there. Four
say nothing about code in their abstract and are now added by step 1c (`pipeline/add_paper_code.py`,
list in `paper_code.csv`) with code status `paper_code` and link source `earlier_study`, counted apart
from the papers whose abstract mentions code. The fifth, *Probabilistic Articulated Real-Time
Tracking*, was already `available` without a link and now has the study's link. The repositories
were cloned by the private Replication project and are forked in the organization. Hand correction:
`KumarRobotics/jps3d` builds with plain CMake and uses catkin only as an alternative (ROS optional).

| Paper | Code | Repository | Ref. | README Docker | README ROS |
|---|---|---|---|---|---|
| Convergence and Consistency Analysis for a 3-D Invaria … | paper_code | `RomaTeng/EKF-SLAM-on-Manifold` | [4] | no | no |
| Direct Visual Odometry in Low Light Using Binary Descr … | paper_code | `halismai/bpvo` | [9] | no | no |
| Planning Dynamically Feasible Trajectories for Quadrot … | paper_code | `KumarRobotics/jps3d` | [17] | no | optional (ROS1) |
| Probabilistic Air Flow Modelling Using Turbulent and L … | paper_code | `OrebroUniversity/LT-Algorithm` | [5] | no | no |
| Probabilistic Articulated Real-Time Tracking for Robot … | available | `bayesian-object-tracking/getting_started` | [29] | no | yes (ROS1) |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2017_code_available.csv` | The 7 papers whose abstract mentions code and the 4 `paper_code` papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `paper_code.csv` | Papers whose code link is known from *Try to Start It!* (step 1c) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (307 MB; not meant to be committed) |
