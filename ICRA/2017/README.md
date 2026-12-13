# ICRA 2017: papers with available source code

This folder finds the papers of the *2017 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2017:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
803 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2017_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was run with the merged rules (November 2026) and no change to `pipeline/`.

## Hand-reviewed corrections

All matches, and all open-source mentions in the other abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** "the implementation of transparent systems",
  "we will discuss the implementation of the resulting MPC" and TOMM's "we present the
  hardware, software and middleware components": none releases code.
- **Added (`OPEN_SOURCE_OWN`, 2 sentences):** the microMVP platform ("affordable, portable,
  and open source") and Duckietown ("All materials are available as open source"). The
  hydraulic simulation integrated into the open-source SOFA framework was not added.
- **Wrongly `promised`:** Duckietown's sentence goes on "…and the hope is that others in
  the community *will* adopt the platform", and the future-tense rule fires on "will". It
  has no repository URL, so nothing else changes.
- **ROS (`ROS_MANUAL`):** `gps_superball_public` was set to `no`: its README only matches
  ROS through a file path (`agent/ros/agent_superball.py`) and gives no ROS instructions,
  although the robot agent itself uses ROS.
- All 3 URLs were checked with `git ls-remote` before cloning.

## Results (November 2026)

| | Papers |
|---|---|
| Papers in the export | 803 |
| Abstract mentions code availability | **13** (1.6%) |
| `available` | 12 |
| `promised` | 1 (Duckietown, see above) |
| `data_only` | 0 |

| Repositories for the 12 `available` papers | Papers |
|---|---|
| Repository URL in the abstract | 1 (`utiasSTARS/sun-bcnn-vo`) |
| Repository found on the project website (2 of 2 websites) | 2 (`young-geng/gps_superball_public`, `andyzeng/apc-vision-toolbox`) |
| No repository URL | 9 |
| **Cloned** | **3** (333 MB) |

Abstracts from this period almost never contain links: none of the `available` papers
without a repository has any URL in its abstract (no code.google.com, personal or
university pages either), so repositories are only found through a project website linked
in the abstract. The numbers below are therefore a lower bound on the code actually
released.

- **Docker:** not mentioned; no container files.
- **ROS:** 1 of 3 READMEs requires ROS: `apc-vision-toolbox` (ROS 1: catkin packages,
  `roscore`), which has 3 `package.xml` files.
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
| `available` papers with a link from a PDF | 3 (arXiv 1, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 3 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 9 of 12 |
| … cloned and inspected | 9 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 9 |
| … that need ROS (README) | 4 of 9 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Driving in the Matrix: Can virtual worlds replace … | available | `umautobots/driving-in-the-matrix` | arXiv (scan) | cloned |
| Fast odometry and scene flow from RGB-D cameras based on … | available | `MarianoJT88/Joint-VO-SF` | GitHub search (checked by hand) | cloned |
| Gesture-based robot control: Design challenges and … | available | `EmaroLab/smartwatches_apps` | IEEE PDF (scan) | cloned |
| Real-time monocular dense mapping on aerial robots using … | available | `dvorak0/VI-MEAN` | GitHub search (checked by hand) | cloned |
| SegMatch: Segment based place recognition in 3D point clouds | available | `ethz-asl/segmap` | GitHub search (checked by hand) | cloned |
| Towards real-time 3D sound sources mapping with linear … | available | `daobilige-su/SSM_LinearArray` | IEEE PDF (scan) | cloned |

## Code known from an earlier study (2026-12-08)

*Try to Start It! The Challenge of Reusing Code in Robotics Research* (E. Cervera, IEEE RA-L 4(1),
2019) studied the code of ICRA 2017 papers. 19 of the ICRA papers it lists say nothing about code in
their abstract, so step 1 never selected them. They are now added by step 1c
(`pipeline/add_paper_code.py`, list in `paper_code.csv`) with code status `paper_code` and link source
`earlier_study`, and are counted apart from the 13 papers whose abstract mentions code, like
`page_code` papers. Their repositories were cloned by the private Replication project, which queued
them for Docker replication, and are forked in the organization. Hand corrections: `m4nh/skimap_ros`
uses ROS optionally (a header-only library "easily used elsewhere"), and `USC-ACTLab/crazyswarm`
is ROS 1 (its README names no version). The Docker match of `ScazLab/human_robot_collaboration` is
its Docker Hub build badge; the repository has its own Dockerfile.

For the paper *Gesture-based robot control* (`available`), whose PDF names three repositories, the
link was changed from `EmaroLab/HMPy` to `EmaroLab/smartwatches_apps`, the one the study used
(`pdf_links.csv`, ref. [30]).

| Paper | Code | Repository | Ref. | README Docker | README ROS |
|---|---|---|---|---|---|
| A grasping approach based on superquadric models | paper_code | `jontromanab/superquadric-grasping` | [25] | no | no |
| Active target tracking with self-triggered communicati … | paper_code | `raaslab/Self-triggered-mechanism` | [1] | no | no |
| AtomMap: A probabilistic amorphous 3D map representati … | paper_code | `caomw/atom_mapping` | [20] | no | yes (ROS1) |
| CoSTAR: Instructing collaborative robots with behavior … | paper_code | `cpaxton/costar_stack` | [26] | no | yes (ROS1) |
| Crazyswarm: A large nano-quadcopter swarm | paper_code | `USC-ACTLab/crazyswarm` | [16] | no | yes (ROS1) |
| Fast-SeqSLAM: A fast appearance based place recognitio … | paper_code | `siam1251/Fast-SeqSLAM` | [3] | no | no |
| Improving the reliability of service robots in the pre … | paper_code | `alex-mitrevski/delta-execution-models` | [8] | no | no |
| Incremental contour-based topological segmentation for … | paper_code | `lfermin77/Incremental_DuDe_ROS` | [24] | no | yes (ROS1) |
| Initialization of 3D pose graph optimization using Lag … | paper_code | `jbriales/PGO-LagInit` | [2] | no | no |
| MSGD: Scalable back-end for indoor magnetic field-base … | paper_code | `chaogao-cam/MSGD` | [14] | no | no |
| RRD-SLAM: Radial-distorted rolling-shutter direct SLAM | paper_code | `jaehak/rrd_slam` | [13] | no | no |
| Real-time stochastic kinodynamic motion planning via m … | paper_code | `StanfordASL/PUMP` | [12] | no | no |
| Reset-free guided policy search: Efficient deep reinfo … | paper_code | `cbfinn/gps` | [22] | no | no |
| Robust sensor fusion for finding HRI partners in a cro … | paper_code | `AutonomyLab/autonomy_hri` | [18] | no_readme | no_readme |
| Semantic web-mining and deep vision for lifelong objec … | paper_code | `jayyoung/lwAnn` | [6] | no | no |
| SkiMap: An efficient mapping framework for robot navig … | paper_code | `m4nh/skimap_ros` | [19] | no | optional (ROS1) |
| The ACRV picking benchmark: A robotic shelf picking be … | paper_code | `warehouse-picking-automation-challenges/team_acrv_2016` | [23] | no | yes (ROS1) |
| Transparent role assignment and task allocation in hum … | paper_code | `ScazLab/human_robot_collaboration` | [27] | yes | yes (ROS1) |
| What does the person feel? Learning to infer applied f … | paper_code | `gt-rad/learning-forces` | [11] | no | no |

## Code links in the full text (2026-12-13)

An IEEE Xplore advanced search for "github" in "Full Text & Metadata", limited to ICRA 2017, returned
48 papers (export and the hand-checked list in `../../inbox/ieee_fulltext/`). 25 were already in this
folder (7 `available`, 18 `paper_code`); 7 papers of this folder were not returned, because their link
is on a project page, came from the GitHub search or the earlier study, or they give none. Of the 23
new papers, 8 have an arXiv version (`pipeline/find_arxiv.py`); the other 15 IEEE PDFs were downloaded
by hand (`pdfs/`). Every link was read in context. The papers whose full text links their own code are
listed in `fulltext_code.csv` and added by step 1d (`pipeline/add_fulltext_code.py`) with code status
**`fulltext_code`** and link source `ieee_fulltext` (`arxiv_fulltext` for the one read in the arXiv
version). Like the `page_code` and `paper_code` papers, they are not counted in the tables above.

| | Papers |
|---|---|
| Returned by the full-text search | 48 |
| … already in this folder | 25 |
| … new | 23 |
| … added (`fulltext_code`): own code linked in the full text | 8 |
| … … cloned and inspected | 7 (Docker 0; ROS 1, `RobustFieldAutonomyLab/la3dm`, ROS 1; pixi 0) |
| … … repository gone (`bitbucket.org/planc509/optical-distance`, HTTP 410) | 1 |
| … … copied into OpenSourceRoboticsRepos | 6 (5 forks, mirror of `castacks/kite_optimizer`, BSD) |
| … not added | 15 |

Not copied: `sanjiban/matlab_learning_info_gain` (Bitbucket; Microsoft Research licence, non-commercial).
Not added: others' code or libraries the paper uses (ORB-SLAM2 twice, libpointmatcher, OKVIS, OpenNI,
OctoMap, GTSAM, ElasticFusion, the edge detector of P. Dollár, GPMP2 twice), a dataset
(`kskin/UWbundle`), hardware design files only (`robotarium/GRITSBot_hardware_design`), an empty
repository (`aspek1/JointCurvatureOptimisation`) and one arXiv version with no link.

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore export (input) |
| `ICRA_2017_code_available.csv` | The 13 papers whose abstract mentions code, the 19 `paper_code` papers and the 8 `fulltext_code` papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `paper_code.csv` | Papers whose code link is known from *Try to Start It!* (step 1c) |
| `fulltext_code.csv` | Papers whose full text links their code (step 1d; source column: `ieee_fulltext` or `arxiv_fulltext`) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (3.1 GB; not meant to be committed) |
