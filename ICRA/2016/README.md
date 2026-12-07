# ICRA 2016: papers with available source code

This folder finds the papers of the *2016 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2016:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
695 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2016_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was run with the merged rules (November 2026) and no change to `pipeline/`.

## Hand-reviewed corrections

All matches, and all open-source mentions in the other abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 papers):** "implementation" or "software" not meaning
  released code ("3D design software such as AutoCAD", "suitable for real-time
  implementation", "a computationally efficient implementation is derived", …), and
  RoboBench, whose matched sentence is about other groups' software in the simulations.
- **Added (`OPEN_SOURCE_OWN`, 1 sentence):** the Atlas behaviour-synthesis paper,
  "implemented and open-sourced as a collection of ROS packages". The open-source handheld
  robot (a hardware design) and the kalibr extension (built on someone else's toolbox)
  were not added.
- **Website pick (`URL_FIX`):** the Dex-Net 1.0 page lists `BerkeleyAutomation/gqcnn`
  first, which is Dex-Net 2.0's grasp network; the page also links
  `BerkeleyAutomation/dex-net`, which is used instead. The `dex-net` repository now holds
  a later version (0.2.0) of the code, not the 2016 release.
- Both URLs were checked with `git ls-remote` before cloning.

## Results (November 2026)

| | Papers |
|---|---|
| Papers in the export | 695 |
| Abstract mentions code availability | **12** (1.7%) |
| `available` | 12 |
| `promised` | 0 |
| `data_only` | 0 |

| Repositories for the 12 `available` papers | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (2 of 2 websites) | 2 |
| No repository URL | 10 |
| **Cloned** | **2** (`BerkeleyAutomation/dex-net`, `BerkeleyAutomation/tsc-dl`; 59 MB) |

Abstracts from this period almost never contain links: none of the `available` papers
without a repository has any URL in its abstract (no code.google.com, personal or
university pages either), so repositories are only found through a project website linked
in the abstract. The numbers below are therefore a lower bound on the code actually
released.

- **Docker:** not mentioned; no container files.
- **ROS:** neither README mentions ROS. `dex-net` has a root `package.xml` (a catkin
  package wrapper) that the README doesn't mention.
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
| `available` papers with a link from a PDF | 2 (arXiv 0, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 1 (1 cloned) |
| `available` papers with a repository link now (all sources) | 9 of 12 |
| … cloned and inspected | 8 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 0 of 8 |
| … that need ROS (README) | 4 of 8 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Aggressive quadrotor flight using dense visual-inertial … | available | `ygling2008/dense_new` | IEEE PDF (scan) | **not found** |
| An information gain formulation for active volumetric 3D … | available | `uzh-rpg/rpg_ig_active_reconstruction` | GitHub search (checked by hand) | cloned |
| Fast image mosaicing using incremental bags of binary words | available | `emiliofidalgo/bimos` | GitHub search (checked by hand) | cloned |
| Learning convolutional action primitives for fine-grained … | available | `colincsl/LCTM` | IEEE PDF (scan) | cloned |
| Planar odometry from a radial laser scanner. A range … | available | `MAPIRlab/rf2o_laser_odometry` | GitHub search (checked by hand) | cloned |
| Reactive high-level behavior synthesis for an Atlas … | available | `team-vigir/flexbe_behavior_engine` | GitHub search (checked by hand) | cloned |
| Room segmentation: Survey, implementation, and analysis | available | `ipa320/ipa_coverage_planning` | GitHub search (checked by hand) | cloned |
| Automating multi-throw multilateral surgical suturing with … | page_code | `BerkeleyAutomation/amts` | project page (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore export (input) |
| `ICRA_2016_code_available.csv` | The 12 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (59 MB; not meant to be committed) |
