# RAL 2024: papers with available source code

This folder finds the papers of *IEEE Robotics and Automation Letters (RA-L)*, volume
9 (2024), whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RAL 2024:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 12 files, one
per issue, 1,548 rows, no duplicate DOIs).

49 rows are front matter (Table of Contents, Index, Society Information) with no abstract.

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

Each step adds columns to `RAL_2024_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was run with those rules unchanged.

**URLs are missing from these abstracts.** From 2023 on, the IEEE Xplore abstracts of RAL
papers have their links removed: sentences such as "The code is available at TM2B." end where the URL used to be.
Only 7 of the 1,548 abstracts still contain a link (62–72 a year in 2021–2022), so most
papers that release code end up with no repository URL, and the counts below are a lower
bound. Getting the URLs would need the full text, which this method does not use.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 8 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source sentences in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`):** none needed.
- **Added (`OPEN_SOURCE_OWN`, 14 sentences):** papers that call their own system open-source,
  such as KRRF, the ROS/ROS2 voxel-to-occupancy conversion, the Portable Planner, OmniDrones,
  CodeBotler, SHENRON, RAMP, Swarm-SLAM and GMPC's simulation platform. Two of them are
  in the future tense (KRRF, Star-Searcher) and count as `promised`. Open-source *datasets*,
  hardware designs alone (SPONGE, AllSight, the drone-racing platform) and other people's
  software (Betaflight, the Open-Source Leg) were not added.
- **Website picks:** both pages (cloth sim-to-real benchmark, PapillArray slip detection)
  link the paper's own repository.
- **Repository URLs:** all 5 passed `git ls-remote`; none needed correcting. One more URL
  (`ariarobotics/clipperp`) belongs to a `promised` paper; it was cloned on 2026-11-30 (see below).
- **Links from the papers' PDFs (2026-12-01):** IEEE Xplore removes the URLs from RA-L abstracts,
  so the PDFs of the most-cited papers without a link were downloaded by hand and scanned
  (`pipeline/scan_pdfs.py`; list in `../../inbox/RAL_2023_2026_pdfs.html`). 18 PDFs of
  `available` papers gave 14 repositories:
  - in the text (scan's pick): Swarm-SLAM, LIV-GaussMap, the onboard dynamic-object detector,
    CodeBotler's robot skills (`ut-amrl/codebotler_amrl_impl`), IPC, Learning to Fly in
    Seconds, Leg-KILO, PE-RRT*, SR-LIVO, and two whose URL the PDF text garbles, corrected
    by hand after `git ls-remote` failed: `Garyandtang/GMPC-Tracking-Control` (split across
    columns as "GMPC-Tracking-") and `alaamaalouf/FollowAnything` (joined to the next word,
    "FollowAnythingproject");
  - set by hand in `pdf_links.csv`: VoxelMap++ (`uestc-icsp/VoxelMapPlus_Public`, broken
    across a line), 9DTact (its project website links `linchangyi1/9DTact`) and OmniDrones
    (its documentation site links `btx0424/OmniDrones`);
  - no link of the paper's own: Learning Keypoints for Cloth Manipulation and Safety-Aware
    Causal Representation (code "available here" / "on the", with the link lost), and the
    dVRK haptic-teleoperation paper (only the `cisst` library it uses).
  Two `promised` papers' PDFs give their repository too (scanned since 2026-12-01): RoDyn-SLAM
  (`fudan-zvg/Rodyn-SLAM`) and Star-Searcher (`SYSU-STAR/STAR-Searcher`). A third,
  the LiDAR-camera fused odometry paper, still says "we will share the code".
- **More PDFs (2026-12-01, later batch):** 14 more PDFs of `available` papers gave 10 more
  repositories:
  - in the text (scan's pick): visibility-based marching (`IbrahimSquared`), KVN, the
    HD-sEMG prosthesis myocontrol (`DarioDiDomenico/Incr_HDsEMG`), `ctu-mrs/pmm_uav_planner`,
    SensorX2Vehicle (`OpenCalib/SensorX2car`) and UnPOSed;
  - corrected by hand in `pdf_links.csv`: the SLAM-aware exploration and the Portable Planner,
    where the scan picked someone else's code the paper uses (`navigation_2d`, an A1 MPC
    controller) and the paper's own repository was another candidate
    (`bairuofei/Graph-Based_SLAM-Aware_Exploration`, `YinghaoJia98/pplanner_released`); the
    voxel-to-occupancy map conversion (`LTU-RAI/Map-Conversion-3D-Voxel-Map-to-2D-Occupancy-Map`)
    and the SLAM-aware exploration, whose URLs lost a hyphen at a line break; and the Cherry CO
    dataset, whose project website links `LuisCossioUOH/evaluation_Cherry_CO`;
  - no link of the paper's own: Depth-Based Efficient PnP (no URL), Model Optimization in Deep
    Learning Based Robot Control (its page links two JdeRobot tools, neither clearly the
    paper's code) and RAMP (part designs and instructions on a Google Site).
  One more `promised` paper's PDF gives its repository: DV-VIO (`oranfire/DV-VIO`).
- **Third batch (2026-12-01):** 4 more PDFs of `available` papers gave 4 repositories, all
  picked from the text: UniLace (bimanual shoe lacing, `ImperialCollegeLondon/UniLace`), the
  DVI mapping system (`charleshamesse/dvi-mapping-system`), minimal-sensing exploration
  (`pariaspe/minimal_sensing_exploration`) and TM2B. The `promised` KRRF gives
  `ctu-mrs/krrf` (it holds code); the `promised` SafetyDetect dataset paper ("Don't Forget to
  Put the Milk Back!") still promises its code.
- **Last batches (2026-12-01):** 2 more PDFs of `available` papers gave 2 repositories, set by
  hand: the behavior-cloning statistical evaluation ("Letter Repository:
  https://github.com/TRI-ML/stochastic_verification"; it stores its experiment data, 9.3 GB) and
  SHENRON (the scan picked RadarSimPy, the existing simulator the paper compares with; the
  paper's website `wcsng.ucsd.edu/shenron` links `Kshitizbansal/shenron-radar-simulator`).
- **Docker and ROS:** every README match was reviewed. `9DTact` stays `yes`: shape
  reconstruction runs without ROS, but collecting the force data needs the BOTA sensor's ROS
  driver. `ROS_MANUAL`: `GMPC-Tracking-Control` is `optional` ("Python-based and ROS-free";
  ROS Melodic only on the physical robot). `ROS_VERSION`: `dvi-mapping-system` is ROS 1
  (tested with Noetic; ROS 2 only as a plan).

## Results (November 2026; PDF links added 2026-12-01)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,548 |
| Abstract mentions code availability | **49** (3.2%) |
| `available` | 41 |
| `promised` | 8 |
| `data_only` | 0 |

### Repositories for the 41 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 3 |
| Repository found on the project website (2 of the 2 websites checked) | 2 |
| Repository found in the paper's PDF (or the website it names) | 30 |
| No repository URL (link removed from the abstract, or none given) | 6 |
| **Cloned** | **35** (13.2 GB, 9.3 GB of it `stochastic_verification`) |
| Repository not found | 0 |
| Invalid URL | 0 |

### Docker (35 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **4** (11%) |
| `no` | 31 |

- `benchmarking_cloth` builds from its own `sofapy3_Dockerfile`, `bcm_sp3_Dockerfile` and
  `flex_Dockerfile`. `docker_files` is empty because the shared pattern doesn't match
  `<name>_Dockerfile` (reported as a generic problem; not changed here).
- `ig_lio` points to a Docker environment in a sister repository (`ig_lio_workspace`).
- `learning-to-fly` has its own Dockerfile and a pre-built Docker Hub image with a web
  interface; `UniLace` has its own Dockerfile and a Docker Hub image for its ROS workspace.

### ROS (35 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **16** (46%) |
| `optional` | 1 |
| `no` | 18 |

- **12 are ROS 1** (`ig_lio`, `LIV-GaussMap`, `9DTact`, `onboard_detector`, `sr_livo`,
  `codebotler_amrl_impl`, `VoxelMapPlus_Public`, `IPC`, `pplanner_released`,
  `Graph-Based_SLAM-Aware_Exploration`, `UniLace`, `dvi-mapping-system`: catkin and
  roslaunch), **3 are ROS 2** (`Swarm-SLAM`, whose packages are in companion repositories,
  the voxel-to-occupancy map conversion, and `minimal_sensing_exploration`: Humble)
  and **1 supports both** (`Leg-KILO`: Melodic, Noetic and Foxy).
- **Optional:** `GMPC-Tracking-Control` (ROS 1 only on the physical robot).
- `SensorX2car` has 2 ROS packages its README doesn't mention.

### pixi

No repository has pixi files or mentions pixi.

### Repositories of the 8 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 1 |
| Repository URL in the paper's PDF | 4 |
| **Cloned** | **5** (470 MB) |
| of which hold no code yet (only a README, licence or images) | 0 |

- **ROS:** `SYSU-STAR/STAR-Searcher` needs ROS 1 (Noetic or Melodic, catkin); `RoDyn-SLAM`
  `ariarobotics/clipperp` and `ctu-mrs/krrf` use neither ROS nor Docker. `oranfire/DV-VIO` has no README, but its `src/` holds
  the code (35 C++ files, 6 ROS packages), so the promise was kept.
- No repository uses or mentions pixi.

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
| Papers added (`fulltext_code`) | 147 |
| … cloned and inspected | 143 |
| … repository not found | 4 |
| … forked into OpenSourceRoboticsRepos | 142 |
| Cloned repositories with Docker in the README | 15 of 143 |
| … that need ROS (README) | 34 of 143 (optional ROS: 3) |
| … with pixi in the README | 0 of 143 |

Every Docker and ROS README match of these repositories was reviewed by hand; the corrections
(in `curation.py`):

| Key | Repository | Value | Why |
|---|---|---|---|
| `DOCKER_MANUAL` | `EPVelasco__VisualServoing_NMPC` | dependency | the NMPC runs inside another repository's Docker image (acados/casadi) |
| `ROS_MANUAL` | `QVPR__aarapsiproject` | no | the ROS pipeline is in other repositories |
| `ROS_MANUAL` | `rvp-group__mad-icp` | no | ROS listed under 'What is missing?' |
| `ROS_MANUAL` | `tub-rip__visual_stabilization` | data | output dataset in rosbag format |
| `ROS_MANUAL` | `MIT-SPARK__Clio` | optional | README gives instructions with and without ROS |
| `ROS_MANUAL` | `uwgraphics__MotionComparator` | no | ROS 2 bags only a to-do item |
| `ROS_MANUAL` | `sparolab__solid` | optional | C++/Python library (PyPI); ROS 1 and ROS 2 integration packages |
| `ROS_MANUAL` | `marmotlab__large-scale-DRL-exploration` | no | the ROS planner is a separate repository |
| `ROS_MANUAL` | `IMRCLab__col-trans` | optional | a ROS 2 package alongside the main code |
| `ROS_MANUAL` | `tii-racing__drone-racing-dataset` | data | ROS 2 bags of the dataset |
| `ROS_VERSION` | `ethz-asl__terrain-navigation` | ROS1 | ROS 2 support is in a separate repository |
| `ROS_VERSION` | `fatemeh-rastgar__PRIEST` | ROS1 | ROS 2 only as a wished-for contribution |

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
| `available` papers with a link from a PDF | 31 (arXiv 1, IEEE PDF 30) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 4 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 37 of 41 |
| … cloned and inspected | 37 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 5 of 37 |
| … that need ROS (README) | 17 of 37 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| 9DTact: A Compact Vision-Based Tactile Sensor for Accurate … | available | `linchangyi1/9DTact` | IEEE PDF (by hand) | cloned |
| Benchmarking and Simulating Bimanual Robot Shoe Lacing | available | `ImperialCollegeLondon/UniLace` | IEEE PDF (scan) | cloned |
| Cherry CO Dataset: A Dataset for Cherry Detection, … | available | `LuisCossioUOH/evaluation_Cherry_CO` | IEEE PDF (by hand) | cloned |
| Deploying and Evaluating LLMs to Program Service Mobile … | available | `ut-amrl/codebotler_amrl_impl` | IEEE PDF (scan) | cloned |
| Depth-Visual-Inertial (DVI) Mapping System for Robust … | available | `charleshamesse/dvi-mapping-system` | IEEE PDF (scan) | cloned |
| Exact Wavefront Propagation for Globally Optimal … | available | `IbrahimSquared/visibility-based-marching` | IEEE PDF (scan) | cloned |
| Exploring Unstructured Environments Using Minimal Sensing … | available | `pariaspe/minimal_sensing_exploration` | IEEE PDF (scan) | cloned |
| Follow Anything: Open-Set Detection, Tracking, and … | available | `alaamaalouf/FollowAnything` | IEEE PDF (by hand) | cloned |
| GMPC: Geometric Model Predictive Control for Wheeled … | available | `Garyandtang/GMPC-Tracking-Control` | IEEE PDF (by hand) | cloned |
| Graph-Based SLAM-Aware Exploration With Prior Topo-Metric … | available | `bairuofei/Graph-Based_SLAM-Aware_Exploration` | IEEE PDF (by hand) | cloned |
| How Generalizable is My Behavior Cloning Policy? A … | available | `TRI-ML/stochastic_verification` | IEEE PDF (by hand) | cloned |
| Integrated Planning and Control for Quadrotor Navigation … | available | `hku-mars/IPC` | IEEE PDF (scan) | cloned |
| KVN: Keypoints Voting Network With Differentiable RANSAC … | available | `ivano-donadi/KVN` | IEEE PDF (scan) | cloned |
| LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-Time … | available | `sheng00125/LIV-GaussMap` | IEEE PDF (scan) | cloned |
| Learning Keypoints for Robotic Cloth Manipulation Using … | available | `tlpss/synthetic-cloth-data` | arXiv (scan) | cloned |
| Learning to Fly in Seconds | available | `arplaboratory/learning-to-fly` | IEEE PDF (scan) | cloned |
| Leg-KILO: Robust Kinematic-Inertial-Lidar Odometry for … | available | `ouguangjun/Leg-KILO` | IEEE PDF (scan) | cloned |
| Long-Term Upper-Limb Prosthesis Myocontrol via … | available | `DarioDiDomenico/Incr_HDsEMG` | IEEE PDF (scan) | cloned |
| OmniDrones: An Efficient and Flexible Platform for … | available | `btx0424/OmniDrones` | IEEE PDF (by hand) | cloned |
| Onboard Dynamic-Object Detection and Tracking for … | available | `Zhefan-Xu/onboard_detector` | IEEE PDF (scan) | cloned |
| Path Generation for Wheeled Robots Autonomous Navigation … | available | `jianzhuozhuTHU/PE-RRTstar` | IEEE PDF (scan) | cloned |
| Portable Planner for Enhancing Ground Robots Exploration … | available | `YinghaoJia98/pplanner_released` | IEEE PDF (by hand) | cloned |
| RAMP: A Benchmark for Evaluating Robotic Assembly … | available | `applied-ai-lab/ramp` | GitHub search (checked by hand) | cloned |
| Real-Time Planning of Minimum-Time Trajectories for Agile … | available | `ctu-mrs/pmm_uav_planner` | IEEE PDF (scan) | cloned |
| SHENRON - Scalable, High Fidelity and EfficieNt Radar … | available | `Kshitizbansal/shenron-radar-simulator` | IEEE PDF (by hand) | cloned |
| SR-LIVO: LiDAR-Inertial-Visual Odometry and Mapping With … | available | `ZikangYuan/sr_livo` | IEEE PDF (scan) | cloned |
| SensorX2Vehicle: Online Sensors-to-Vehicle Rotation … | available | `OpenCalib/SensorX2car` | IEEE PDF (scan) | cloned |
| Swarm-SLAM: Sparse Decentralized Collaborative … | available | `MISTLab/Swarm-SLAM` | IEEE PDF (scan) | cloned |
| TM2B: Transformer-Based Motion-to-Box Network for 3D … | available | `haooozi/TM2B` | IEEE PDF (scan) | cloned |
| Toward Reliable Human Pose Forecasting With Uncertainty | available | `vita-epfl/UnPOSed` | IEEE PDF (scan) | cloned |
| Voxel Map to Occupancy Map Conversion Using Free Space … | available | `LTU-RAI/Map-Conversion-3D-Voxel-Map-to-2D-Occupancy-Map` | IEEE PDF (by hand) | cloned |
| VoxelMap++: Mergeable Voxel Mapping Method for Online … | available | `uestc-icsp/VoxelMapPlus_Public` | IEEE PDF (by hand) | cloned |
| KRRF: Kinodynamic Rapidly-Exploring Random Forest … | promised | `ctu-mrs/krrf` | IEEE PDF (scan) | cloned |
| RoDyn-SLAM: Robust Dynamic Dense RGB-D SLAM With Neural … | promised | `fudan-zvg/Rodyn-SLAM` | IEEE PDF (scan) | cloned |
| Robust Neural Visual Inertial Odometry With Deep Velocity … | promised | `oranfire/DV-VIO` | IEEE PDF (scan) | cloned |
| Star-Searcher: A Complete and Efficient Aerial System for … | promised | `SYSU-STAR/STAR-Searcher` | IEEE PDF (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input; `../RAL_2024.csv` holds the same rows concatenated and is not used) |
| `RAL_2024_code_available.csv` | The 196 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `fulltext_code.csv` | Code links found in the arXiv full text, checked by hand (step 1d, 2026-12-13) |
| `repos/<owner>__<repo>/` | Cloned repositories (14 GB in all, 5 of them for `promised` papers; not meant to be committed) |
