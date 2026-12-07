# IROS 2017: papers with available source code

This folder finds the papers of the *2017 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2017: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
886 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2017_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run on 2026-11-27, with the merged rules.

Abstracts from these years almost never contain repository URLs. Where the code was
released, the abstract says so in words ("open-source package", "the source code is publicly
available") and the repository is not linked, so the pipeline, which only follows links in the
abstract and on the linked project website, finds no repository for most of these papers.
They are counted as "no repository URL"; no repository was searched for by name.

## Hand-reviewed corrections

All matches, and every sentence mentioning open source, public availability or downloads in
the unmatched abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 10 sentences):** "implementation" in a control sense (four
  papers), a hardware exoskeleton "software-controlled", commercial planning software, details
  of the hardware and software used, machine-ethics tools "for implementation", someone else's
  Unscented MSCKF implementation, FROST ("provide a unified software environment", with no
  release statement), and the UAV built on HARK (an existing open-source library by the same
  group, not this paper's release).
- **Added (`OPEN_SOURCE_OWN`, 6 sentences):** an open-source multi-robot SLAM system,
  voxblox, an open-source classifier tool, MTF, a method released in the open-source
  Paparazzi autopilot, and the RGB-D camera-network tracker ("we released our work as
  open-source"). Open datasets,
  the Yale Open Hand designs (someone else's) and a Gazebo plugin with no release statement
  were not added.
- **Website (`WEBSITE_FIX` in `curation.py`):** the ARPL abstract says "Code, data, and
  additional experimental results are available at: stanfordvl.github.io/ARPL". That page is
  the GitHub Pages site of `StanfordVL/ARPL`, which holds the code but is not linked from the
  page, so the website is redirected to the repository. (The generic rule ignores `*.github.io`
  website repositories; this one is the code repository itself.)
- **Repository URLs:** the one URL was checked with `git ls-remote` before cloning.
- **Docker and ROS:** the one README was reviewed; nothing to correct.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 886 |
| Abstract mentions code availability | **15** (1.7%) |
| `available` | 15 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 15 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (1 of the 1 website checked; via `WEBSITE_FIX`) | 1 |
| No repository URL | 14 |
| **Cloned** | **1** (20 MB) |

The 14 papers without a repository URL include well-known released projects such as
voxblox, MTF, Pi-puck and RGBDTAM; their abstracts don't link the code.

### Docker, ROS and pixi (1 cloned repository)

`StanfordVL/ARPL` (TRPO with adversarial perturbations, built on rllab and gym) has no
Docker files, its README doesn't mention Docker, ROS or pixi, and it has no `package.xml`.
The repository also has a `jiren_experiments` branch; the clone holds the default branch.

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
| `available` papers with a repository link now (all sources) | 7 of 15 |
| … cloned and inspected | 7 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 7 |
| … that need ROS (README) | 5 of 7 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| An online multi-robot SLAM system for 3D LiDARs | available | `ethz-asl/segmatch` | IEEE PDF (scan) | cloned |
| RGBD-based robot localization in sewer networks | available | `robotics-upo/siar_packages` | GitHub search (checked by hand) | cloned |
| RGBDTAM: A cost-effective and accurate RGB-D tracking and … | available | `alejocb/rgbdtam` | arXiv (scan) | cloned |
| Robust initialization of monocular visual-inertial … | available | `HKUST-Aerial-Robotics/VINS-Mobile` | GitHub search (checked by hand) | cloned |
| Robust multiple object tracking in RGB-D camera networks | available | `OpenPTrack/open_ptrack` | IEEE PDF (scan) | cloned |
| Voxblox: Incremental 3D Euclidean Signed Distance Fields … | available | `ethz-asl/voxblox` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2017_code_available.csv` | The 15 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (20 MB; not meant to be committed) |
