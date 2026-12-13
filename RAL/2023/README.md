# RAL 2023: papers with available source code

This folder finds the papers of *IEEE Robotics and Automation Letters (RA-L)*, volume
8 (2023), whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RAL 2023:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 12 files, one
per issue, 1,133 rows, no duplicate DOIs).

**Completeness:** volume 8 (2023) has 12 monthly issues with continuous page numbers from 1 to
8,587. Within every issue the papers cover 100% of the page range, so the export is complete;
2023 simply had fewer and shorter issues than 2022 (4 issues, 12,910 pages) or 2024 (11,888
pages). 41 rows are front matter (Table of Contents, Index, Society Information) with no
abstract.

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

Each step adds columns to `RAL_2023_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was run with those rules unchanged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "plan to"
  now counts as future tense, so AutoTrans moved from `available` to `promised`, and step 2
  now reads the "Use Your Imagination" page on a `.ca` domain (it returns 404).

**URLs are missing from these abstracts.** From 2023 on, the IEEE Xplore abstracts of RAL
papers have their links removed: sentences such as "release our code open source:" end where the URL used to be.
Only 12 of the 1,133 abstracts still contain a link (62–72 a year in 2021–2022), so most
papers that release code end up with no repository URL, and the counts below are a lower
bound. Getting the URLs would need the full text, which this method does not use.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 6 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source sentences in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 papers):** "easier control implementation" in a soft-robot
  controller paper, and "a prototype implementation of this robotic hand".
- **Added (`OPEN_SOURCE_OWN`, 13 sentences):** papers that call their own system open-source:
  GICI-LIB, HuNavSim, the Drake contact model, Concave-Hull graph-gain exploration, the soft-robot
  design-optimization toolbox, AcroMonk, Orbit, Fields2Cover, the wheelchair-tennis robot,
  InGVIO, Overworld, maplab 2.0 and KISS-ICP. Open-source *datasets*, other people's platforms
  (JetRacer, F1Tenth) and hardware designs alone were not added.
- **Repository URLs:** all 6 passed `git ls-remote`; none needed correcting. One more URL
  (`KleinYuan/IMUDB`) belongs to a `promised` paper; it was cloned on 2026-11-30 (see below). The code of
  "Use Your Imagination" is on a university page (`eecs.uottawa.ca`), which is not a
  repository host; step 2 checks that page, which returns 404.
- **Links from the papers' PDFs (2026-12-01):** IEEE Xplore removes the URLs from RA-L abstracts,
  so the PDFs of the most-cited papers without a link were downloaded by hand and scanned
  (`pipeline/scan_pdfs.py`; list in `../../inbox/RAL_2023_2026_pdfs.html`). 17 PDFs of
  `available` papers gave 15 repositories:
  - in the text (scan's pick): KISS-ICP, Dynablox, Fields2Cover, maplab 2.0, CTopPRM,
    MultiCamSLAM, GICI-LIB, InGVIO, hsmcl (floor-plan localization), PBACalib, TrackDLO;
  - set by hand in `pdf_links.csv`: HuNavSim (`robotics-upo/hunav_sim`, among the other tools
    the PDF cites), and three whose PDF gives only a project website, which links the
    repository: Orbit (`NVIDIA-Omniverse/Orbit`, now renamed `isaac-sim/IsaacLab`: the clone is
    today's Isaac Lab, not the code as published), S-Graphs+ (`snt-arg/s_graphs_docker`; the
    paper releases the software as a Docker image, and `snt-arg/s_graphs` is not public) and
    the wheelchair-tennis robot (`CORE-Robotics-Lab/Wheelchair-Tennis-Robot`);
  - no link in the PDF: Aerial Monocular 3D Object Detection ("we released the dataset and
    related code", with no URL).
  Two `promised` papers' PDFs give their repository too (scanned since 2026-12-01): AutoTrans
  (`SYSU-STAR/AutoTrans`) and ST2 (`LanrenzzzZ/ST2`, set by hand: the only link in the PDF,
  with no code word next to it).
- **More PDFs (2026-12-01, later batch):** 10 more PDFs of `available` papers gave 9 more
  repositories:
  - in the text (scan's pick): AcroMonk, the Concave-Hull graph-gain exploration
    (`IMRL/Graph_Gain_Exploration`) and Hetero-Stereo Matching;
  - set by hand in `pdf_links.csv`: Single-Level Differentiable Contact Simulation
    (`simon-lc/Silico.jl`, "Data is available online at"; the scan picked the standalone solver
    `Mehrotra.jl`, with its URL joined to the next word), the Drake contact model
    (`RobotLocomotion/drake`: "our method is made available in the open-source robotics toolkit
    Drake", with no URL), Overworld (`sarthou/overworld`; the PDF links only the benchmark,
    `gitlab.laas.fr/gsarthou/overworld_benchmark`), the soft-robot design-optimization toolbox
    (`SofaDefrost/SoftRobots.DesignOptimization`, its name split off the URL), the multimodal
    surface mapping (`gira3d/gira3d-reconstruction`) and the Gaussian-process sonar mapping
    (`ignaciotb/UWExploration`, linked only through a hyperlink);
  - no link: none in this batch. Two `promised` papers' PDFs (DRO, Teachers in Concordance)
    give no link, and S²Net's links only a dataset.
- **Last batches (2026-12-01):** 2 more PDFs of `available` papers: JOB (Jump Over Block) links
  only its project page, which links `JoeYao-bit/JumpOverBlock` (set by hand); Use Your
  Imagination gives only its university page (`eecs.uottawa.ca`, 404), as its abstract does.
- **Docker and ROS:** every README match was reviewed. `ROS_MANUAL`: `Fields2Cover` (a
  C++/Python library; ROS 2 only through the separate `opennav_coverage`), `kiss-icp` (ROS is
  a wrapper around the core) and `gici-open` (its README's ROS section is headed "OPTIONAL")
  are `optional`; `gira3d-reconstruction` is `no` (it uses `colcon` only as a build tool for
  non-ROS workspaces). `ROS_VERSION`: `kiss-icp` is ROS 2 (its README says ROS 1 is no longer
  supported), `InGVIO` ROS 1 (ROS 2 only as a plan), `trackdlo` ROS 1 (its README says only
  "ROS"; `docs/RUN.md` and `docker/Dockerfile.noetic` are ROS Noetic).

## Results (November 2026; PDF links added 2026-12-01)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,133 |
| Abstract mentions code availability | **39** (3.4%) |
| `available` | 33 |
| `promised` | 6 |
| `data_only` | 0 |

### Repositories for the 33 `available` papers

Only one abstract links a project website ("Use Your Imagination", `eecs.uottawa.ca`); it
returns 404, so step 2 found no repository.

| | Papers |
|---|---|
| Repository URL in the abstract | 6 |
| Repository found in the paper's PDF (or the website it names) | 25 |
| No repository URL (link removed from the abstract, or none given) | 2 |
| **Cloned** | **31** (3.1 GB) |
| Repository not found | 0 |
| Invalid URL | 0 |

### Docker (31 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **5** (16%) |
| `no` | 26 |

- `action-constrained-RL-benchmark` ships its own Dockerfile; `tbv_slam_public` keeps it in
  `tbv_slam/docker/` (a subfolder, so `own_docker` is False) and its README is a Docker
  tutorial. `dynablox` has its own Dockerfile and points to a Docker Hub image;
  `s_graphs_docker` runs everything from a Docker Hub image; `hunav_sim` points to a separate
  repository of Docker containers.
- `IsaacLab` (`docker/`), `Fields2Cover` (`.devcontainer/`), `maplab` (`deploy/`), `trackdlo`
  (`docker/`), `InGVIO` and `drake` have Docker files their README doesn't mention.

### ROS (31 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **15** (48%) |
| `optional` | 3 |
| `no` | 13 |

- **14 are ROS 1** (SFUISE, tbv_slam_public, mVIL-Fusion, Dynablox, maplab, MultiCamSLAM,
  TrackDLO, S-Graphs+, InGVIO, hsmcl, PBACalib, Graph_Gain_Exploration, UWExploration,
  Overworld: catkin and roslaunch) and **1 is ROS 2** (HuNavSim, Humble).
- **Optional:** `gici-open` (ROS 1 wrapper), `Fields2Cover` (ROS 2 through a separate
  package) and `kiss-icp` (ROS 2 wrapper).
- `Wheelchair-Tennis-Robot` has 9 ROS packages (`software/`) that its README, a list of links
  to the hardware, firmware and software READMEs, doesn't mention; `drake` has 14 (its ROS
  bindings), also not in the README.

### pixi

No repository has pixi files or mentions pixi.

### Repositories of the 6 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 1 |
| Repository URL in the paper's PDF | 2 |
| **Cloned** | **3** (62 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- **Docker in the README (1):** `KleinYuan/IMUDB` (own Dockerfile).
- **ROS:** `SYSU-STAR/AutoTrans` needs ROS 1 (Noetic, catkin); `KleinYuan/IMUDB` is optional.
  `LanrenzzzZ/ST2` uses neither.
- No repository uses or mentions pixi.
- `IMUDB` is set to `optional` for ROS by hand (`ROS_MANUAL`): ROS is only needed to run the Open-VINS baseline and record its rosbags.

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
| `available` papers with a link from a PDF | 26 (arXiv 1, IEEE PDF 25) |
| `available` papers with a link from the GitHub search | 0 |
| `promised` papers with a link from a PDF / the GitHub search | 4 / 0 |
| `page_code` papers (code only on the project page) | 3 (3 cloned) |
| `available` papers with a repository link now (all sources) | 32 of 33 |
| … cloned and inspected | 32 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 5 of 32 |
| … that need ROS (README) | 15 of 32 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Convex Formulation of Frictional Contact Between Rigid … | available | `RobotLocomotion/drake` | IEEE PDF (by hand) | cloned |
| AcroMonk: A Minimalist Underactuated Brachiating Robot | available | `dfki-ric-underactuated-lab/acromonk` | IEEE PDF (scan) | cloned |
| Aerial Monocular 3D Object Detection | available | `PhyllisH/DVDET` | arXiv (scan) | cloned |
| An Open Source Design Optimization Toolbox Evaluated on a … | available | `SofaDefrost/SoftRobots.DesignOptimization` | IEEE PDF (by hand) | cloned |
| Athletic Mobile Manipulator System for Robotic Wheelchair … | available | `CORE-Robotics-Lab/Wheelchair-Tennis-Robot` | IEEE PDF (by hand) | cloned |
| CTopPRM: Clustering Topological PRM for Planning Multiple … | available | `ctu-mrs/CTopPRM` | IEEE PDF (scan) | cloned |
| Concave-Hull Induced Graph-Gain for Fast and Robust … | available | `IMRL/Graph_Gain_Exploration` | IEEE PDF (scan) | cloned |
| Design and Evaluation of a Generic Visual SLAM Framework … | available | `neufieldrobotics/MultiCamSLAM` | IEEE PDF (scan) | cloned |
| Dynablox: Real-Time Detection of Diverse Dynamic Objects … | available | `ethz-asl/dynablox` | IEEE PDF (scan) | cloned |
| Fields2Cover: An Open-Source Coverage Path Planning … | available | `Fields2Cover/Fields2Cover` | IEEE PDF (scan) | cloned |
| GICI-LIB: A GNSS/INS/Camera Integrated Navigation Library | available | `chichengcn/gici-open` | IEEE PDF (scan) | cloned |
| HuNavSim: A ROS 2 Human Navigation Simulator for … | available | `robotics-upo/hunav_sim` | IEEE PDF (by hand) | cloned |
| InGVIO: A Consistent Invariant Filter for Fast and … | available | `ChangwuLiu/InGVIO` | IEEE PDF (scan) | cloned |
| Incremental Multimodal Surface Mapping via Self-Organizing … | available | `gira3d/gira3d-reconstruction` | IEEE PDF (by hand) | cloned |
| Jump Over Block (JOB): An Efficient Line-of-Sight Checker … | available | `JoeYao-bit/JumpOverBlock` | IEEE PDF (by hand) | cloned |
| KISS-ICP: In Defense of Point-to-Point ICP – Simple, … | available | `PRBonn/kiss-icp` | IEEE PDF (scan) | cloned |
| Long-Term Localization Using Semantic Cues in Floor Plan … | available | `PRBonn/hsmcl` | IEEE PDF (scan) | cloned |
| Online Stochastic Variational Gaussian Process Mapping for … | available | `ignaciotb/UWExploration` | IEEE PDF (by hand) | cloned |
| Orbit: A Unified Simulation Framework for Interactive … | available | `isaac-sim/IsaacLab` | IEEE PDF (by hand) | cloned |
| Overworld: Assessing the Geometry of the World for … | available | `sarthou/overworld` | IEEE PDF (by hand) | cloned |
| PBACalib: Targetless Extrinsic Calibration for … | available | `chenfeiyi/PBACalib` | IEEE PDF (scan) | cloned |
| Real-Time Hetero-Stereo Matching for Event and Frame … | available | `Haram-kim/Hetero_Stereo_Matching` | IEEE PDF (scan) | cloned |
| S-Graphs+: Real-Time Localization and Mapping Leveraging … | available | `snt-arg/s_graphs_docker` | IEEE PDF (by hand) | cloned |
| Single-Level Differentiable Contact Simulation | available | `simon-lc/Silico.jl` | IEEE PDF (by hand) | cloned |
| TrackDLO: Tracking Deformable Linear Objects Under … | available | `RMDLO/trackdlo` | IEEE PDF (scan) | cloned |
| maplab 2.0 – A Modular and Multi-Modal Mapping Framework | available | `ethz-asl/maplab` | IEEE PDF (scan) | cloned |
| Catch Me if You Hear Me: Audio-Visual Navigation in … | page_code | `robot-learning-freiburg/Dav-Nav` | project page (checked by hand) | cloned |
| Collective Intelligence for 2D Push Manipulations With … | page_code | `Kuroki1931/CIOM` | project page (checked by hand) | cloned |
| Fed-HANet: Federated Visual Grasping Learning for Human … | page_code | `ARG-NCTU/handover_grasping` | project page (checked by hand) | cloned |
| AutoTrans: A Complete Planning and Control Framework for … | promised | `SYSU-STAR/AutoTrans` | IEEE PDF (scan) | cloned |
| DRO: Deep Recurrent Optimizer for Video to Depth | promised | `aliyun/dro-sfm` | arXiv (by hand) | cloned |
| ST$^{2}$: Spatial-Temporal State Transformer for … | promised | `LanrenzzzZ/ST2` | IEEE PDF (by hand) | cloned |
| Teachers in Concordance for Pseudo-Labeling of 3D … | promised | `ctu-vras/T-Concord3D` | arXiv (scan) | cloned |

## Code links in the arXiv full text (2026-12-13)

Since 2023 IEEE removes the whole sentence about code from RA-L abstracts, so the abstract filter
misses most papers that release code. The arXiv versions of this year's papers (found by
`pipeline/find_arxiv.py`, kept in `inbox/arxiv_ral/`) were scanned for links with the functions of
`pipeline/scan_pdfs.py`, and every pick was checked by hand. The accepted ones are listed in
`fulltext_code.csv` and added by step 1d (`pipeline/add_fulltext_code.py`) with code status
**`fulltext_code`** and link source `arxiv_fulltext`; papers already in this folder kept their row.
They are counted apart from the papers whose abstract mentions code: the tables above do not include them.

| | Papers |
|---|---|
| Papers added (`fulltext_code`) | 90 |
| … cloned and inspected | 85 |
| … repository not found | 5 |
| … forked into OpenSourceRoboticsRepos | 84 |
| Cloned repositories with Docker in the README | 4 of 85 |
| … that need ROS (README) | 16 of 85 (optional ROS: 2) |
| … with pixi in the README | 0 of 85 |

Every Docker and ROS README match of these repositories was reviewed by hand; the corrections
(in `curation.py`):

| Key | Repository | Value | Why |
|---|---|---|---|
| `DOCKER_MANUAL` | `THU-VCLab__Part-Guided-3D-RL-for-Sim2Real-Articulated-Object-Manipulation` | no | only a conda environment file kept in a folder named docker/ |
| `DOCKER_MANUAL` | `XiaoHan-Git__RO-MAP` | no | 'Test system: ubuntu (docker)', no Docker instructions |
| `ROS_MANUAL` | `THU-VCLab__Part-Guided-3D-RL-for-Sim2Real-Articulated-Object-Manipulation` | optional | ROS only for the real-robot experiments (xMate controller) |
| `ROS_MANUAL` | `med-air__SurRoL` | optional | simulator; ROS Noetic only for the dVRK real-robot part |
| `ROS_MANUAL` | `MISTLab__vpr-calibration-and-uncertainty` | data | ROS 2 only to extract training samples from recorded data |
| `ROS_VERSION` | `iit-DLSLab__reactive_landing_controller` | ROS1 | ROS 2 named only to say Locosim does not run on Ubuntu 22 |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input; `../RAL_2023.csv` holds the same rows concatenated and is not used) |
| `RAL_2023_code_available.csv` | The 132 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `fulltext_code.csv` | Code links found in the arXiv full text, checked by hand (step 1d, 2026-12-13) |
| `repos/<owner>__<repo>/` | Cloned repositories (3.2 GB in all, 3 of them for `promised` papers; not meant to be committed) |
