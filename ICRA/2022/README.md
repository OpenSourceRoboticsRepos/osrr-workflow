# ICRA 2022: papers with available source code

This folder finds the papers of the *2022 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2022:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
944 papers, no duplicate DOIs; 6 have no abstract).

**Coverage.** 944 papers is fewer than ICRA 2021 (1,392) or 2023 (1,347), although about
1,500 papers were presented in 2022; many of the rest were RA-L papers, which are in the
RA-L volume and not in the proceedings. The page numbers of the export run to 11,554 and
leave gaps worth about 700 papers, but the gaps are small and spread evenly through the
volume (none longer than 120 pages), the same pattern as in ICRA 2019–2021 and 2024.
There is no missing block such as a dropped session, so the export appears to be everything
IEEE Xplore holds for this year. The percentages below are relative to the 944.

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

Each step adds columns to `ICRA_2022_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): the
  website pick now chooses the CogniFly and eye-gaze repositories by itself, so their
  `URL_FIX` entries were removed, and `own_docker` now counts `temporal_latticenet`'s
  `seq_docker/` folder.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 6 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 substrings):** a challenge description ("teams were
  tasked to develop software systems"), a user study of other people's tools, prior work
  ("shared skill implementations"), and implementations that are not releases (hardware
  experiments, real-world DMPC).
- **Added (`OPEN_SOURCE_OWN`, 7 sentences):** papers that call their own software
  open-source: HoloOcean, GRiD, HandoverSim ("Code is open sourced at https://handover-sim…",
  a project-page link), ComOpT, a LiDAR lifelong-mapping system, the Autonomous Exploration
  Development Environment, and a lightweight simulation pipeline.
- **Website picks:** 10 of the 14 websites gave a repository, all the papers' own. The
  CogniFly page's first link is a dependency (`libedgetpu-rpi0`); the pick is the project's
  code, `thecognifly/cognifly-python`. The eye-gaze paper links an Imperial College
  software page that lists many repositories; the pick is the paper's own,
  `HaziqRazali/Using-Eye-Gaze-to-Forecast-Human-Pose-in-Everyday-Pick-and-Place-Actions`.
  The other 4 websites have no repository link (Implicit Kinematic Policies, Real2Sim2Real,
  SAC-GMM) or are gone (IIDA: 404).
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote`. Five were
  garbled by PDF extraction: `ur5_async_r1` → `ur5_async_rl` and `r31ive` → `r3live`
  ('l' read as '1'), `MultiAgentVariationalOcclusionInferenc` (last letter cut),
  `luyh20IFGC-GraspNet` → `luyh20/FGC-GraspNet` ('/' read as 'I'), and `ASU-APG` (a space
  after the organization). `lppllpp1920/SAGE-SLAM` and
  `ethz-asl/uncertainty_with_multiple_tasks` don't exist.
- **Docker and ROS:** every README match was reviewed by hand; the keyword result was
  right in every case.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 944 |
| Abstract mentions code availability | **82** (8.7%) |
| `available` | 73 |
| `promised` | 6 |
| `data_only` | 3 |

### Repositories for the 73 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 45 |
| Repository found on the project website (10 of the 14 websites checked) | 10 |
| No repository URL (no link at all, or the website has none) | 18 |
| **Cloned** | **53** (3.0 GB) |
| Repository not found | 2 (`lppllpp1920/SAGE-SLAM`, `ethz-asl/uncertainty_with_multiple_tasks`) |
| Invalid URL | 0 |

`spider-tronix/RepAr-Net` needed a second attempt to clone; it has no README.

### Docker (53 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **3** (6%) |
| `no` | 49 |
| `no_readme` | 1 |

- **The 3:** `ipc-graspsim` (own Dockerfile in `docker/`), `temporal_latticenet` (own
  Dockerfile in `seq_docker/`) and `catgrasp` (an image on Docker Hub plus a run script, no
  Dockerfile).
- **1 more repo has its own Docker file that the README doesn't mention:** `quatro`.
  `Learn-to-Calibrate` contains Docker files of bundled code only.

### ROS (53 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **7** (13%), all ROS 1 |
| `no` | 45 |
| `no_readme` | 1 |

- **ROS packages the README doesn't mention:** `Imperial-KinoJGM` has 5 `package.xml`
  files.

### pixi

No repository uses or mentions pixi.

### Repositories of the 6 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 3 |
| **Cloned** | **3** (80 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- **Docker in the README (1):** `ZJU-FAST-Lab/Swarm-Formation` (own Dockerfile).
- **Own Docker files the README doesn't mention:** `WATonomous/DRG`.
- **ROS in the README (1):** `ZJU-FAST-Lab/Swarm-Formation` (ROS 1).
- **ROS packages the README doesn't mention:** `WATonomous/DRG` (6).
- No repository uses or mentions pixi.
- `visualDet3D` is set to `no` for ROS by hand (`ROS_MANUAL`): its README only links to an external cookbook for using it in ROS. The same repository is also linked by a `promised` ICRA 2021 paper.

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
| `available` papers with a link from a PDF | 11 (arXiv 10, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 1 |
| `page_code` papers (code only on the project page) | 11 (10 cloned) |
| `available` papers with a repository link now (all sources) | 67 of 73 |
| … cloned and inspected | 65 |
| … linked, not cloned | 0 |
| … repository not found | 2 |
| Cloned `available` repositories with Docker in the README | 4 of 65 |
| … that need ROS (README) | 12 of 65 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| AstroLoc: An Efficient and Robust Localizer for a … | available | `nasa/astrobee` | IEEE PDF (scan) | cloned |
| Autonomous Exploration Development Environment and the … | available | `HongbiaoZ/autonomous_exploration_development_environment` | arXiv (by hand) | cloned |
| CT-ICP: Real-time Elastic LiDAR Odometry with Loop Closure | available | `jedeschaud/ct_icp` | arXiv (scan) | cloned |
| ComOpT: Combination and Optimization for Testing … | available | `safeautonomy/ComOpT` | arXiv (scan) | cloned |
| Concurrent Policy Blending and System Identification for … | available | `lukebhan/assistive-gym` | arXiv (by hand) | cloned |
| Context is Everything: Implicit Identification for … | available | `bennevans/iida` | arXiv (by hand) | cloned |
| Cyclops: Open Platform for Scale Truck Platooning | available | `hyeongyu-lee/scale_truck_control` | arXiv (scan) | cloned |
| Distributed Timed Elastic Band (DTEB) Planner: Trajectory … | available | `chungym/distributed_teb_multi_robot` | arXiv (scan) | cloned |
| GRiD: GPU-Accelerated Rigid Body Dynamics with Analytical … | available | `robot-acceleration/grid` | arXiv (scan) | cloned |
| LT-mapper: A Modular Framework for LiDAR-based Lifelong … | available | `gisbi-kim/lt-mapper` | arXiv (scan) | cloned |
| Real-Time Trajectory Planning for Autonomous Driving with … | available | `jchengai/gpir` | GitHub search (checked by hand) | cloned |
| Self-supervised Monocular Multi-robot Relative … | available | `shushuai3/deepMulti-robot` | arXiv (scan) | cloned |
| Domain Generalization for Vision-based Driving Trajectory … | page_code | `IamWangYunKai/DG-TrajGen` | project page (checked by hand) | cloned |
| Learning Design and Construction with Varying-Sized … | page_code | `IrisLi17/bridge_construction` | project page (checked by hand) | cloned |
| Meta-path Analysis on Spatio-Temporal Graphs for … | page_code | `https://gitlab.engr.illinois.edu/hubris/mesrnn` | project page (checked by hand) | **not found** |
| MyoSim: Fast and physiologically realistic MuJoCo models … | page_code | `MyoHub/myosuite` | project page (checked by hand) | cloned |
| Neural Descriptor Fields: SE(3)-Equivariant Object … | page_code | `anthonysimeonov/ndf_robot` | project page (checked by hand) | cloned |
| OSCAR: Data-Driven Operational Space Control for Adaptive … | page_code | `nvlabs/oscar` | project page (checked by hand) | cloned |
| Probabilistic Inference of Simulation Parameters via … | page_code | `google-research/tiny-differentiable-simulator` | project page (checked by hand) | cloned |
| Put the Bear on the Chair! Intelligent Robot Interaction … | page_code | `ChirikjianLab/putbearonchair` | project page (checked by hand) | cloned |
| Self-Supervised Camera Self-Calibration from Video | page_code | `TRI-ML/vidar` | project page (checked by hand) | cloned |
| Self-supervised Transparent Liquid Segmentation for … | page_code | `gauthamnarayan/transparent-liquid-segmentation` | project page (checked by hand) | cloned |
| Stein Variational Probabilistic Roadmaps | page_code | `sashalambert/stein_lib` | project page (checked by hand) | cloned |
| Exploration with Global Consistency Using Real-Time … | promised | `yzhangec/Exploration-with-Global-Consistency` | GitHub search (checked by hand) | cloned |
| OPV2V: An Open Benchmark Dataset and Fusion Pipeline for … | promised | `DerrickXuNu/OpenCOOD` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore export (input) |
| `ICRA_2022_code_available.csv` | The 82 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (3.0 GB in all, 3 of them for `promised` papers; not meant to be committed) |
