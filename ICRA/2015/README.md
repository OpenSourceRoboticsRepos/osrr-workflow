# ICRA 2015: papers with available source code

This folder finds the papers of the *2015 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2015:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
940 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2015_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was run with the merged rules (November 2026) and no change to `pipeline/`.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "plan to"
  now counts as future tense, so "Range sensor and silhouette fusion…" moved from
  `available` to `promised`.
- 2026-11-30: one repository link found in the paper's PDF (`../../pipeline/scan_pdfs.py`, step 2b); see the results.

## Hand-reviewed corrections

All matches, and all open-source mentions in the other abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 papers):** sentences where "implementation" or
  "software" doesn't mean released code ("suitable for practical implementations",
  "results from a real-time implementation", "future implementations", …), and Open-EASE,
  a hosted knowledge service whose abstract mentions "software tools" but no release.
- **Added (`OPEN_SOURCE_OWN`, 4 sentences):** an open-source street-map simulator, a
  visual-inertial navigation framework "released as an open-source ROS package", the
  AERobot open-source programming environment, and PX4 ("deeply embedded open source
  systems"). Open-source *hardware* alone (the Tact prosthetic hand, a capsule-robot
  platform) was not added.
- **Website pick:** the one website (GP-GPIS-OPT, `rll.berkeley.edu/icra2015grasping`)
  links `jeffmahler/GPIS`, which was checked with `git ls-remote` and cloned.

## Results (November 2026)

| | Papers |
|---|---|
| Papers in the export | 940 |
| Abstract mentions code availability | **12** (1.3%) |
| `available` | 10 |
| `promised` | 2 (TriggerSync; "Range sensor and silhouette fusion…", "We plan to release our code") |
| `data_only` | 0 |

| Repositories for the 10 `available` papers | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (1 of 1 website) | 1 |
| Repository found in the paper's PDF | 1 |
| No repository URL | 8 |
| **Cloned** | **2** (`jeffmahler/GPIS`, `tedsteiner/PoseGraphSimulation.jl`; 455 MB) |

Abstracts from this period almost never contain links: none of the `available` papers
without a repository has any URL in its abstract (no code.google.com, personal or
university pages either), so repositories are only found through a project website linked
in the abstract. The numbers below are therefore a lower bound on the code actually
released. On 2026-11-30 the PDFs of the 9 papers without a repository were read (`../../pipeline/scan_pdfs.py`, step 2b):
the map-reduction paper's footnote on its "brand-new routing and pose-graph simulator" links
`tedsteiner/PoseGraphSimulation.jl` (the first author's account; its other footnote,
`OpenStreetMap.jl`, is a library it uses), which was cloned. RoboSherlock's PDF only links
`open-ease.org`, and the other 7 PDFs have no repository link.

- **Docker:** neither repository mentions Docker or has container files.
- **ROS:** neither README mentions ROS. GPIS's one `package.xml` belongs to a bundled
  dependency (`deps/tfx`). `PoseGraphSimulation.jl` is a Julia package.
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
| `available` papers with a link from a PDF | 1 (arXiv 0, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 5 of 10 |
| … cloned and inspected | 5 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 5 |
| … that need ROS (README) | 2 of 5 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Introducing SLAMBench, a performance and accuracy … | available | `pamela-project/slambench` | GitHub search (checked by hand) | cloned |
| Location utility-based map reduction | available | `tedsteiner/PoseGraphSimulation.jl` | IEEE PDF (scan) | cloned |
| RoboSherlock: Unstructured information processing for … | available | `RoboSherlock/robosherlock` | GitHub search (checked by hand) | cloned |
| Structural inspection path planning via iterative … | available | `ethz-asl/StructuralInspectionPlanner` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore export (input) |
| `ICRA_2015_code_available.csv` | The 12 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (455 MB; not meant to be committed) |
