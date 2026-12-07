# RAL 2020: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
volume 5 (2020), whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2020:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
913 entries, no duplicate DOIs). `../RAL_2020.csv` holds the same entries in one file and
is not read by the pipeline.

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

Each step adds columns to `RAL_2020_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): the
  "Please refer to ... for the dataset and code" sentence of the pedestrian-intent paper now
  counts as available, and `rgit.acin.tuwien.ac.at` is now a repository host, so the
  Sim2Real paper gets its URL from the abstract (the server is gone, so it is not found).
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 2 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 papers):** sentences where "software" or "implementation"
  doesn't mean released code: COMSOL simulations, "standard factor graph software", a
  related-work sentence, benchmarking protocols with example data sets and test designs,
  and EMPPI, whose page has "additional implementation details" but no code.
- **Added (`OPEN_SOURCE_OWN`, 3 sentences):** an open-source framework for optimal leg
  designs, an open-source camera–laser calibration framework, and a loop-closure system
  "made open source on GitHub". Open-source hardware (the DIGIT sensor design, a
  torque-controlled legged robot) and datasets were not added.
- **Website picks:** the Panoptic 3D Mapping abstract has a space inside its URL
  (`sites.google.com/view/ panoptic-mope`); `WEBSITE_FIX` restores it, and the page links
  `hoangcuongbk80/Object-RPE`. Two `tinyurl.com` links were followed to their repositories.
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote` before
  cloning. Two were corrected: `semantic-foregroundinpainting` →
  `semantic-foreground-inpainting` (hyphen lost at a line break) and
  `SelfDeblurhttps` → `SelfDeblur` (the URL was printed twice without a space).
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Entries in the exports | 913 |
| Abstract mentions code availability | **43** (4.7%) |
| `available` | 40 |
| `promised` | 2 |
| `data_only` | 1 |

### Repositories for the 40 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 18 |
| Repository found on the project website (10 of the 11 websites checked) | 10 |
| No repository URL | 12 |
| **Cloned** | **27** (2.0 GB) |
| Repository not found | 1 |
| Invalid URL | 0 |

The 12 papers without a repository URL give no link, cite a reference ("available at
[1]"), or say the code is "released with this letter". The website of the
pedestrian-intent paper (`stip.stanford.edu`) fails with an SSL error. The one not found is
`rgit.acin.tuwien.ac.at/jb.weibel/cad2real_object_clf` (Sim2Real object classification):
the server no longer exists.

### Docker (27 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **1** (4%) |
| `no` | 26 |

- The one is `MRLoghmani/relative-rotation`, which has its own Dockerfile.
- Set to `no` by hand: `dougsm/egad`, whose README offers a Singularity container
  ("similar to Docker").
- No other repository has its own Docker file. `DOOR-SLAM` has one for its TX2 setup
  (`tx2-setup/docker/`), and `Object-RPE` has those of the bundled DenseFusion and Mask_RCNN.

### ROS (27 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **2** (7%) |
| `optional` | 1 |
| `no` | 24 |

- **Version of the 2:** ROS 1 in both (`hoangcuongbk80/Object-RPE`, `ethz-asl/voxgraph`).
- **`optional` (set by hand):** `jhu-lcsr/good_robot`, which uses ROS only for image
  collection on the real UR5; its simulation runs on CoppeliaSim.

### pixi

No repository uses or mentions pixi.

### Repositories of the 2 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 1 |
| **Cloned** | **1** (2 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- **Docker in the README (1):** `KleinYuan/RGGNet` (own Dockerfile).
- No repository uses or mentions pixi.
- `RGGNet` is set to `no` for ROS by hand (`ROS_MANUAL`): "You can easily extend this to some web server or ROS node. Do it on your own."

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
| `available` papers with a link from a PDF | 5 (arXiv 4, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 7 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 0 |
| `page_code` papers (code only on the project page) | 3 (3 cloned) |
| `available` papers with a repository link now (all sources) | 40 of 40 |
| … cloned and inspected | 39 |
| … linked, not cloned | 0 |
| … repository not found | 1 |
| Cloned `available` repositories with Docker in the README | 2 of 39 |
| … that need ROS (README) | 6 of 39 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Alternating Minimization Based Trajectory Generation for … | available | `ZJU-FAST-Lab/am_traj` | arXiv (scan) | cloned |
| Benchmark for Human-to-Robot Handovers of Unseen … | available | `CORSMAL/Benchmark` | GitHub search (checked by hand) | cloned |
| Benchmarking In-Hand Manipulation | available | `balakumar-s/bih_dataset` | arXiv (by hand) | cloned |
| Deep Reinforcement Learning for Tactile Robotics: Learning … | available | `ac-93/braille_RL` | arXiv (scan) | cloned |
| Efficient Spatial-Temporal Normalization of SAE … | available | `eleboss/chain` | IEEE PDF (scan) | cloned |
| Invariant Transform Experience Replay: Data Augmentation … | available | `huangjiancong1/gym_baxter` | arXiv (scan) | cloned |
| LiPMatch: LiDAR Point Cloud Plane Based Loop-Closure | available | `ahandsomeperson/LiPMatch` | GitHub search (checked by hand) | cloned |
| Localization of Ionizing Radiation Sources by Cooperating … | available | `rospix/rospix3` | GitHub search (checked by hand) | cloned |
| Perceptive Model Predictive Control for Continuous Mobile … | available | `leggedrobotics/perceptive_mpc` | GitHub search (checked by hand) | cloned |
| Spatiotemporal Calibration of Camera and 3D Laser Scanner | available | `LRMPUT/CameraLidarCalibrator` | GitHub search (checked by hand) | cloned |
| Spatiotemporal Relationship Reasoning for Pedestrian … | available | `StanfordVL/STR-PIP` | GitHub search (checked by hand) | cloned |
| Vitruvio: An Open-Source Leg Design Optimization Toolbox … | available | `leggedrobotics/vitruvio` | GitHub search (checked by hand) | cloned |
| GN-Net: The Gauss-Newton Loss for Multi-Weather … | page_code | `Artisense-ai/GN-Net-Benchmark` | project page (checked by hand) | cloned |
| Interactive Gibson Benchmark: A Benchmark for Interactive … | page_code | `StanfordVL/GibsonEnvV2` | project page (checked by hand) | cloned |
| SuPer: A Surgical Perception Framework for Endoscopic … | page_code | `ucsdarclab/Python-SuPer` | project page (checked by hand) | cloned |
| Segmenting the Future | promised | `eddyhkchiu/segmenting_the_future` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2020_code_available.csv` | The 43 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (2.0 GB in all, 1 of them for `promised` papers; not meant to be committed) |
