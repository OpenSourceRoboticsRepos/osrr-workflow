# ICRA 2018: papers with available source code

This folder finds the papers of the *2018 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2018:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
824 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2018_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`):
  `git-amd.tuebingen.mpg.de` is now a repository host, so "On Time Optimization of
  Centroidal Momentum Dynamics" has a repository URL; the clone fails (server certificate
  verification failed), so it counts as not found.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 papers):** sentences where "software" doesn't mean
  released code: Ctrl-MORE ("the high coupling between the different software modules")
  and the BCI–ROS paper ("foster the development of software for BCI").
- **Added (`OPEN_SOURCE_OWN`, 1 sentence):** ProSLAM ("a lightweight open-source stereo
  visual SLAM system").
- **Website picks:** all 4 were checked. Time-Contrastive Networks links
  `tensorflow/models` as its code; the TCN code (`research/tcn`) has since been deleted from
  that repository, so the clone doesn't contain it. Dex-Net 3.0 links `gqcnn` (picked) and
  `dex-net`; `gqcnn` is the network the paper trains.
- **Repository URLs:** the 9 GitHub URLs passed `git ls-remote`; none needed a correction.
  "On Time Optimization of Centroidal Momentum Dynamics" gives
  `https://git-amd.tuebingen.mpg.de/bponton/timeoptimization`, an institutional GitLab
  whose server certificate fails verification, so it can't be cloned.
- **No repository URL:** of the 11 papers, one points to a university page with no code
  link (`arc.cs.princeton.edu`) and the rest give no link in the abstract (SqueezeSeg,
  NanoMap, ProSLAM, …).
- **Docker and ROS (`ROS_MANUAL` and `ROS_VERSION` in `curation.py`):** see the notes under
  the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 824 |
| Abstract mentions code availability | **21** (2.5%) |
| `available` | 21 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 21 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 6 |
| Repository found on the project website (4 of the 5 websites checked) | 4 |
| No repository URL (no link at all, or the website has none) | 11 |
| **Cloned** | **9** (654 MB) |
| Repository not found | 1 (`git-amd.tuebingen.mpg.de`, certificate failure) |
| Invalid URL | 0 |

The website without a repository link is `arc.cs.princeton.edu` (no code link).

### Docker (9 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **2** (VINS-Mono, DynSLAM) |
| `no` | 7 |

- Both include their own Dockerfile. DynSLAM's README says the image builds the code but
  can't run its OpenGL GUI.
- **2 more repos have their own Docker files that the README doesn't mention:** gcg and
  gqcnn. Counting these, 4 repos come with Docker files. The Dockerfiles in
  `tensorflow/models` belong to other projects in that repository.

### ROS (9 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **3** (VINS-Mono, dslam_open, debridement-code) |
| `optional` | 1 (affordance-net) |
| `no` | 5 |

- **Version:** all 3 are ROS 1.
- **`optional` (set by hand):** affordance-net lists ROS Indigo and rospy, but only for the
  live depth-camera demo.
- **Version corrected by hand:** VINS-Mono is ROS 1 (Kinetic); "rolling shutter" matched the
  ROS 2 distro name `rolling`. affordance-net names ROS Indigo, which the pattern doesn't
  list.
- **ROS packages the README doesn't mention:** gqcnn contains a `package.xml`.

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
| `available` papers with a link from a PDF | 6 (arXiv 6, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 3 (3 cloned) |
| `available` papers with a repository link now (all sources) | 21 of 21 |
| … cloned and inspected | 20 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 2 of 20 |
| … that need ROS (README) | 9 of 20 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A General Framework for Flexible Multi-Cue Photometric … | available | `https://gitlab.com/srrg-software/srrg_mpr` | arXiv (scan) | cloned |
| Correlation Flow: Robust Optical Flow Using Kernel … | available | `wang-chen/correlation_flow` | arXiv (scan) | cloned |
| Cost Functions to Specify Full-Body Motion and Multi-Goal … | available | `TAMS-Group/bio_ik` | GitHub search (checked by hand) | cloned |
| Fast Image-Based Geometric Change Detection Given a 3D Model | available | `PRBonn/fast_change_detection` | GitHub search (checked by hand) | cloned |
| NanoMap: Fast, Uncertainty-Aware Proximity Queries with … | available | `peteflorence/nanomap` | arXiv (scan) | cloned |
| Online Safe Trajectory Generation for Quadrotors Using … | available | `HKUST-Aerial-Robotics/Btraj` | GitHub search (checked by hand) | cloned |
| ProSLAM: Graph SLAM from a Programmer's Perspective | available | `https://gitlab.com/srrg-software/srrg_proslam` | arXiv (by hand) | cloned |
| RoboTSP – A Fast Solution to the Robotic Task Sequencing … | available | `crigroup/robotsp` | arXiv (scan) | cloned |
| Robotic Pick-and-Place of Novel Objects in Clutter with … | available | `andyzeng/arc-robot-vision` | GitHub search (checked by hand) | cloned |
| SLAMBench2: Multi-Objective Head-to-Head Benchmarking for … | available | `pamela-project/slambench2` | arXiv (scan) | cloned |
| SqueezeSeg: Convolutional Neural Nets with Recurrent CRF … | available | `BichenWuUCB/SqueezeSeg` | GitHub search (checked by hand) | cloned |
| Beyond Pixels: Leveraging Geometry and Shape Cues for … | page_code | `JunaidCS032/MOTBeyondPixels` | project page (checked by hand) | cloned |
| Label Fusion: A Pipeline for Generating Ground Truth … | page_code | `RobotLocomotion/LabelFusion` | project page (checked by hand) | cloned |
| Neural Network Dynamics for Model-Based Deep Reinforcement … | page_code | `nagaban2/nn_dynamics` | project page (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2018_code_available.csv` | The 21 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (654 MB; not meant to be committed) |
