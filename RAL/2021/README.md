# RAL 2021: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
volume 6 (2021), whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2021:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 4 files,
1,136 entries, no duplicate DOIs; two are "Corrections" notices without an abstract).
`../RAL_2021.csv` holds the same entries in one file and is not read by the pipeline.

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

Each step adds columns to `RAL_2021_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run with the merged rules (November 2026).

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): step 2 now
  reads the DDGC website on a `.fi` domain, which links its own repository
  `aalto-intelligent-robotics/DDGC` (cloned; no Docker, no ROS).
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 6 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** other people's networks "whose pre-trained
  models and code … are publicly available", a survey of "open-source libraries", and
  "Our optimized FPGA and GPU implementations provide … speedup".
- **Added (`OPEN_SOURCE_OWN`, 7 sentences):** papers that call their own software
  open-source: a drone-racing baseline, GLocal, Bench-MR, the ViRa radar simulator, a
  controller library, the Elastica simulator, and a framework that "will be open-sourced"
  (`promised`). Open-source hardware (an ankle-interaction system, a hexarotor design,
  the Bolt biped) was not added.
- **Website picks:** all 7 picks are the paper's own repository. The MAIRL page keeps its
  Code link (`decisionforce/Modular-Decision`) inside an HTML comment, so it is ignored by
  the generic rule; the kPAM 2.0 page has a "[Code]" label with no link.
- **Repository URLs:** every URL passed `git ls-remote`; no correction was needed.
- **Docker and ROS (`ROS_MANUAL`):** see the notes under the results.
- **Wording, not availability:** TGK-Planner and FUEL are `promised` ("we will release",
  "to be released at") although both repositories exist today; `banet` is `data_only`
  because its sentence says "the method and collected dataset are available".

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Entries in the exports | 1,136 |
| Abstract mentions code availability | **74** (6.5%) |
| `available` | 65 |
| `promised` | 6 |
| `data_only` | 3 |

### Repositories for the 65 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 33 |
| Repository found on the project website (7 of the 9 websites checked) | 7 |
| No repository URL (no link at all, or the website has none) | 25 |
| **Cloned** | **40** (3.3 GB) |
| Repository not found | 0 |
| Invalid URL | 0 |

Several of the 25 say "on our GitHub" with a footnote that IEEE Xplore drops.

### Docker (40 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **7** (18%) |
| `no` | 33 |

- **6 of the 7 include their own Dockerfile.** The other one,
  `RAL_Non-Learning_DepthCompletion`, runs in the `tensorflow/tensorflow` image.
- **1 more repo has its own Dockerfile that the README doesn't mention:** `csLinZhang/cncr`.
  Counting it, 8 repos (20%) come with Docker files of some kind. `rlkit_autotune` also has a
  Dockerfile in `environment/docker/`, which doesn't count as its own (not a top-level folder).

### ROS (40 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **14** (35%) |
| `optional` | 1 |
| `data` | 1 |
| `no` | 24 |

- **Version of the 14:** ROS 1 in 11, ROS 2 in 1 (`OPT4SMART/choirbot`), both in 2
  (`patchwork`, whose main branch is now ROS 2 Jazzy, and `ov2slam`, with a ROS 2 branch).
- **Set by hand:** `DiSCO-pytorch` is `optional` ("if you want to integrate it into
  ROS"); `CICT` is `data` (its ROS wrapper only records and reads sensor rosbags);
  `rlkit_autotune` is `no` (`ros` is a git branch name).
- **ROS packages the README doesn't mention:** `AlexS28/SABER` contains one `package.xml`.

### pixi

No repository uses or mentions pixi.

### Repositories of the 6 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **3** (419 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- **ROS in the README (3):** `ZJU-FAST-Lab/TGK-Planner` (ROS 1), `HKUST-Aerial-Robotics/FUEL` (ROS 1), `dcmlr/fingerprint-localization` (ROS 1).
- No repository uses or mentions pixi.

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
| `available` papers with a link from a PDF | 11 (arXiv 9, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 9 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 2 |
| `page_code` papers (code only on the project page) | 5 (5 cloned) |
| `available` papers with a repository link now (all sources) | 60 of 65 |
| … cloned and inspected | 60 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 9 of 60 |
| … that need ROS (README) | 23 of 60 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Real-Time-Capable Closed-Form Multi-Objective Redundancy … | available | `KITrobotics/rll_sdk` | IEEE PDF (scan) | cloned |
| A Unified Approach for Autonomous Volumetric Exploration … | available | `ethz-asl/glocal_exploration` | arXiv (by hand) | cloned |
| Advancing Mixture Models for Least Squares Optimization | available | `TUC-ProAut/libmix4sam` | arXiv (by hand) | cloned |
| An Analytical Solution to the IMU Initialization Problem … | available | `dzunigan/imu_initialization` | arXiv (by hand) | cloned |
| Avoiding Dynamic Small Obstacles With Onboard Sensing and … | available | `hku-mars/dyn_small_obs_avoidance` | arXiv (scan) | cloned |
| Bench-MR: A Motion Planning Benchmark for Wheeled Mobile … | available | `robot-motion/bench-mr` | GitHub search (checked by hand) | cloned |
| EGO-Planner: An ESDF-Free Gradient-Based Local Planner for … | available | `ZJU-FAST-Lab/ego-planner` | GitHub search (checked by hand) | cloned |
| Elastica: A Compliant Mechanics Environment for Soft … | available | `GazzolaLab/PyElastica` | arXiv (scan) | cloned |
| Endo-Depth-and-Motion: Reconstruction and Tracking in … | available | `UZ-SLAMLab/Endo-Depth-and-Motion` | arXiv (by hand) | cloned |
| FAST-LIO: A Fast, Robust LiDAR-Inertial Odometry Package … | available | `hku-mars/FAST_LIO` | IEEE PDF (scan) | cloned |
| Fast-Racing: An Open-Source Strong Baseline for … | available | `ZJU-FAST-Lab/Fast-Racing` | arXiv (scan) | cloned |
| Moving Object Segmentation in 3D LiDAR Data: A … | available | `PRBonn/LiDAR-MOS` | GitHub search (checked by hand) | cloned |
| NEO: A Novel Expeditious Optimisation Algorithm for … | available | `jhavl/neo` | arXiv (by hand) | cloned |
| Pixel-Level Extrinsic Self Calibration of High Resolution … | available | `hku-mars/livox_camera_calib` | arXiv (by hand) | cloned |
| Pose Consistency KKT-Loss for Weakly Supervised Learning … | available | `ctu-vras/pose-consistency-KKT-loss` | GitHub search (checked by hand) | cloned |
| R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual … | available | `hku-mars/r3live` | GitHub search (checked by hand) | cloned |
| ROS-NetSim: A Framework for the Integration of Robotic and … | available | `alelab-upenn/ros-net-sim` | GitHub search (checked by hand) | cloned |
| Revisiting Binary Local Image Description for Resource … | available | `iago-suarez/efficient-descriptors` | GitHub search (checked by hand) | cloned |
| Virtual Radar: Real-Time Millimeter-Wave Radar Sensor … | available | `chstetco/virtualradar` | GitHub search (checked by hand) | cloned |
| kPAM 2.0: Feedback Control for Category-Level Robotic … | available | `weigao95/kPAM` | GitHub search (checked by hand) | cloned |
| Cross-Modal Contrastive Learning of Representations for … | page_code | `huangjuite/radar-navigation` | project page (checked by hand) | cloned |
| Generation of GelSight Tactile Images for Sim2Real Learning | page_code | `danfergo/gelsight_simulation` | project page (checked by hand) | cloned |
| Probabilistic Multi-View Fusion of Active Stereo Depth … | page_code | `junyang224/ROBI_Toolkit` | project page (checked by hand) | cloned |
| Recovery RL: Safe Reinforcement Learning With Learned … | page_code | `abalakrishna123/recovery-rl` | project page (checked by hand) | cloned |
| iCurb: Imitation Learning-Based Detection of Road Curbs … | page_code | `TonyXuQAQ/iCurb` | project page (checked by hand) | cloned |
| MaRS: A Modular and Robust Sensor-Fusion Framework | promised | `aau-cns/mars_lib` | GitHub search (checked by hand) | cloned |
| SuctionNet-1Billion: A Large-Scale Benchmark for Suction … | promised | `graspnet/suctionnet-baseline` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2021_code_available.csv` | The 74 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (3.6 GB in all, 3 of them for `promised` papers; not meant to be committed) |
