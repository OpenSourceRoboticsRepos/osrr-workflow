# RAL 2026: papers with available source code

This folder finds the papers of the *IEEE Robotics and Automation Letters (RA-L)*, 2026
volume, whose abstract says that the source code is available. It then locates and clones
each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RAL 2026:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 12 files, one per
issue, 1,986 entries, no duplicate DOIs). About 50 of them are front matter (Table of Contents,
Index, Society information) with no abstract; they never match. `../RAL_2026.csv` holds the
same rows concatenated and is not read by the pipeline.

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

Each step adds columns to `RAL_2026_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
No change was made to them for RAL.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): "plan to"
  now counts as future tense, so NeuroMesh moved from `available` to `promised`.

**RAL abstracts rarely link code.** Only about 1% of RAL abstracts in IEEE Xplore contain a
GitHub URL (13 of 1,735 in 2025), against 15–21% of ICRA/IROS 2024–2026 papers matching at
all. So far fewer papers match than at the conferences, and most matches have no repository URL.
These counts are a lower bound on how many RAL papers release code.

## Hand-reviewed corrections

All 41 keyword matches, all open-source mentions in the other abstracts, and all website
picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 7 papers):** sentences where "implementation" or "software"
  doesn't mean the paper's released code: "the original implementation is cumbersome", ROS
  described as "an open-source software framework", "CPU-based implementations", "practical
  implementation" of a controller, "In most implementations, 3DGS …", "implementation
  simplicity" of a leg design, and one paper whose code is "available upon request".
- **Added (`OPEN_SOURCE_OWN`, 14 sentences):** papers that call their own software
  open-source: Marble, ARCGym, GHOST, RT-HMP, an OSM drift-correction method, POMDAR,
  Kernel-SDF, EllipseLIO (promised), DarkQA, NeuroMesh (promised), a ROS 2 simulation benchmarking
  suite, 3D Cal, OpenCDA-MARL and the UAIBot distance metric. The OSMO tactile glove
  (hardware) and open-source datasets were not added.
- **Website picks (`WEBSITE_FIX`):** the Yale tensegrity page (`tensegrity.yale.edu`) links
  its code only from subpages, so it is redirected to the control-software page, whose
  repository is `ChemStud24/tensegrity` (linked to its `rss25` branch; the clone holds the
  default branch). The simulator is a separate repository
  (`nchen9191/tensegrity_diff_physics_public`) and is not counted. The model-based
  reannotation page links two repositories by the same author; its "Code" button,
  `Learning-to-Drive-Anywhere-via-MBRA`, was kept (the other is linked for the dataset).
- **Repository URLs:** all 12 passed `git ls-remote`; no `URL_FIX` needed.
- **ROS (`ROS_MANUAL`, `ROS_VERSION`):** `Learning-to-Drive-Anywhere-via-MBRA` is `optional`
  (a ROS 1 node is one of two deployment options, the other being the FrodoBots SDK);
  `ChemStud24/tensegrity` is ROS 1 (a catkin package whose README names no version).
- **Links from the papers' PDFs (2026-12-01):** IEEE Xplore removes the URLs from RA-L abstracts,
  so the PDFs of the most-cited papers without a link are downloaded by hand and scanned
  (`pipeline/scan_pdfs.py`; list in `../../inbox/RAL_2023_2026_pdfs.html`). The 3 PDFs of
  `available` papers scanned so far gave 2 repositories, both in the text: the event-camera
  place-recognition benchmark (`theresejoseph/ensemble_event_vpr_bench`) and LiDAR-VGGT
  (`NorwegianSmokedSalmon/LiDAR-VGGT`); SceneComplete releases its code "on our website" with
  no URL. The one `promised` paper scanned (human-like car following) gives no link.
- **Last batches (2026-12-01):** 20 more PDFs of `available` papers gave 14 repositories:
  - in the text (scan's pick): the C-space safe-corridor planner
    (`PathPlanningProject/pp-cs-sc`), OpenCDA-MARL, ARCGym (`bentferrari/IRE_ARCGym`), POMDAR
    (`srl-ethz/pomdar_benchmark`), the UAIBot distance metric
    (`viniciusmgn/gap_diff_distance`), DLODepth, Kernel-SDF, the OpenStreetMap drift
    correction (`Joaquinecc/icp_trajectory_alignment_osm`), RT-HMP and UAV-MapFusion
    (`cchester25/MS-Fusion`);
  - set by hand: GVI (`decargroup/gvi_ws`, "Releasing an open-source PYTHON implementation
    ... at"), iDCOL (`GVSRobotics/iDCOL`, a hyperlink only), and two whose PDF links only a
    project website, which links the repository: 3D Cal (`rohankotanu/py3DCal`) and GHOST
    (`h2r/GHOST`);
  - no URL of the paper's own (6): FAR-AVIO and Marble (code said to be open source, with no
    URL), the equivariant radar-inertial filter and the ground-truth pose refinement (likewise),
    the warm-started collision-free MPC (code "in the supplementary material") and DarkQA (its
    website shows no repository).
  Four `promised` papers' PDFs give their repository: Mimir (`ZebinX/Mimir-Uncertainty-Driving`,
  a hyperlink only) and NeuroMesh (`arplaboratory/neuromesh`, from its website) hold code; CENav
  (`zqx789/CENav`) and SAOG (`TongxingJin/SAOG`) do not yet. Five more `promised` papers give
  no link.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL`):** `LiDAR-VGGT` is `dependency` for Docker
  (an outside `lemon-mapping:fastlio` image runs FAST-LIO on raw bags) and `data` for ROS
  (only the datasets' ROS bags); `OpenCDA-MARL` is `no` for Docker (Docker appears only in its
  acknowledgements; its Dockerfiles in `dependencies/docker/` are not used in the README);
  `gvi_ws` is `data` for ROS (a folder of raw ROS bags); `DLODepth` is `optional` for ROS (a
  separate ROS 2 section beside the plain Python server).

## Results (November 2026; PDF links added 2026-12-01)

### Code availability

| | Papers |
|---|---|
| Entries in the exports | 1,986 |
| Abstract mentions code availability | **48** (2.4%) |
| `available` | 37 |
| `promised` | 11 |
| `data_only` | 0 |

### Repositories for the 37 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 8 |
| Repository found on the project website (4 of the 4 websites checked) | 4 |
| Repository found in the paper's PDF (or the website it names) | 16 |
| No repository URL (no link at all, or a GitHub mention without a URL) | 9 |
| **Cloned** | **28** (2.7 GB) |
| Repository not found / invalid URL | 0 / 0 |

### Docker (28 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **2** (7%): `kernel_sdf` (Docker build scripts for ROS 1 and ROS 2, "recommended for ROS") and `GHOST` (points to its server workspace's Docker setup) |
| `dependency` | 1: `LiDAR-VGGT` needs an outside Docker image |
| `no` | 25 |

`OpenCDA-MARL` has Dockerfiles its README doesn't use. `utiasDSL/clare` bundles forks of LeRobot and PEFT that include
their own Dockerfiles; these belong to the bundled code, so no repository has its own Docker
files.

### ROS (28 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **6** (21%) |
| `optional` | 2 (Learning-to-Drive-Anywhere-via-MBRA, ROS 1; DLODepth, ROS 2) |
| `data` | 2 (LiDAR-VGGT and gvi_ws: ROS bags only) |
| `no` | 18 |

- **Version of the 6:** ROS 1 in tensegrity; ROS 2 in GHOST (Humble, in its server workspace)
  and the OpenStreetMap drift correction; ROS 1 + ROS 2 in MonoSpheres (the default branch is
  ROS 2 Jazzy; the paper's ROS 1 Noetic version is kept under the `ros1` tag), Super-LIO (the
  default branch is ROS 2; ROS 1 is in the `ros1` branch) and Kernel-SDF (Noetic, Humble and
  Jazzy).
- `MS-Fusion` is a ROS package (`package.xml`, launch files) whose one-line README doesn't
  mention ROS.

### pixi

**2 repositories use pixi:** `ensemble_event_vpr_bench` (the first RA-L repository to do so)
and `OpenCDA-MARL` (`pixi install`, `pixi run`, and `pixi run wheel` to build it as a
library) manage their dependencies with Pixi (`pixi.toml`, `pixi.lock`, and instructions in
the README). `utiasDSL/clare` has `pixi.toml` and `pixi.lock` only inside its
bundled LeRobot fork (`lerobot_lsy/`), so it is not counted as a pixi user.

### Repositories of the 11 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too, and since
2026-12-01 their PDFs are scanned as well. They are kept out of the tables above, which cover
`available` papers only. No abstract or website of a `promised` paper gives a repository.

| | Papers |
|---|---|
| Repository URL in the paper's PDF (or the website it names) | 4 |
| **Cloned** | **4** (30 MB) |
| of which hold no code yet (only a README, licence or images) | 2 (`CENav`, `SAOG`) |

- **ROS:** `neuromesh` needs ROS 2 (Humble, colcon); the others use neither ROS nor Docker.
- No repository uses pixi.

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
| `available` papers with a link from a PDF | 20 (arXiv 3, IEEE PDF 17) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 5 / 1 |
| `page_code` papers (code only on the project page) | 2 (2 cloned) |
| `available` papers with a repository link now (all sources) | 33 of 37 |
| … cloned and inspected | 33 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 3 of 33 |
| … that need ROS (README) | 8 of 33 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| 3D Cal: An Open-Source Software Library for Depth … | available | `rohankotanu/py3DCal` | IEEE PDF (by hand) | cloned |
| A Benchmark of Dexterity for Anthropomorphic Robotic Hands | available | `srl-ethz/pomdar_benchmark` | IEEE PDF (scan) | cloned |
| A Differentiable Distance Metric for Robotics Through … | available | `viniciusmgn/gap_diff_distance` | IEEE PDF (scan) | cloned |
| A General Approach to Path Planning Within C-Space Safe … | available | `PathPlanningProject/pp-cs-sc` | IEEE PDF (scan) | cloned |
| ARCGym: Benchmarking Deep Reinforcement Learning in … | available | `bentferrari/IRE_ARCGym` | IEEE PDF (scan) | cloned |
| Benchmarking Full-Stack ROS 2 Simulation Platforms for … | available | `RobotnikAutomation/robotnik_sim_benchmark` | IEEE PDF (scan) | cloned |
| Collision Detection With Analytical Derivatives of Contact … | available | `GVSRobotics/iDCOL` | IEEE PDF (by hand) | cloned |
| Complementarity by Construction: A Lie-Group Approach to … | available | `MarbleSolver/Marble` | GitHub search (checked by hand) | cloned |
| DLODepth: Real-Time Depth Recovery for 3D Reflective … | available | `hhhhhli/DLODepth` | IEEE PDF (scan) | cloned |
| Ensemble-Based Event Camera Place Recognition Under … | available | `theresejoseph/ensemble_event_vpr_bench` | IEEE PDF (scan) | cloned |
| GHOST in the Robots: Real-Time Exocentric Dual-Robot VR … | available | `h2r/GHOST` | IEEE PDF (by hand) | cloned |
| Gaussian Variational Inference With Non-Gaussian Factors … | available | `decargroup/gvi_ws` | IEEE PDF (by hand) | cloned |
| Kernel-SDF: An Open-Source Library for Real-Time Signed … | available | `ExistentialRobotics/kernel_sdf` | IEEE PDF (scan) | cloned |
| LiDAR-VGGT: Cross-Modal Coarse-to-Fine Fusion for Globally … | available | `NorwegianSmokedSalmon/LiDAR-VGGT` | IEEE PDF (scan) | cloned |
| Odometer-Agnostic Drift Correction Using OpenStreetMap … | available | `Joaquinecc/icp_trajectory_alignment_osm` | IEEE PDF (scan) | cloned |
| OpenCDA-MARL: A Unified Benchmarking Framework for … | available | `radar-lab/OpenCDA-MARL` | IEEE PDF (scan) | cloned |
| RT-HMP: A Modular and Extensible Framework for Real-Time … | available | `MichaelVanuzzo/rt-hmp` | IEEE PDF (scan) | cloned |
| Robust Approach for LiDAR-Inertial Odometry Without … | available | `PRBonn/rko_lio` | arXiv (by hand) | cloned |
| SceneComplete: Open-World 3D Scene Completion in Cluttered … | available | `scenecomplete/SceneComplete` | arXiv (by hand) | cloned |
| UAV-MapFusion: RTK-Aligned Uncertainty-Aware … | available | `cchester25/MS-Fusion` | IEEE PDF (scan) | cloned |
| Warm-Starting Collision-Free Model Predictive Control With … | available | `ahaffemayer/diffusion_warmstart_slot` | arXiv (by hand) | cloned |
| Collision-Free Humanoid Traversal in Cluttered Indoor Scenes | page_code | `GalaxyGeneralRobotics/Click-and-Traverse` | project page (checked by hand) | cloned |
| Prompting Robot Teams With Natural Language | page_code | `proroklab/team-prompting` | project page (checked by hand) | cloned |
| CENav: Complexity-Aware Adaptive Navigation for Quadrotors … | promised | `zqx789/CENav` | IEEE PDF (scan) | cloned |
| DOGL-SLAM: Dynamic Object-Level SLAM via Joint … | promised | `NKU-MobFly-Robotics/DOGL-SLAM` | GitHub search (checked by hand) | cloned |
| EllipseLIO: Adaptive LiDAR Inertial Odometry With an … | promised | `v4rl-ucy/ellipselio` | arXiv (scan) | cloned |
| Mimir: Hierarchical Goal-Driven Diffusion With Uncertainty … | promised | `ZebinX/Mimir-Uncertainty-Driving` | IEEE PDF (by hand) | cloned |
| NeuroMesh: A Unified Neural Inference Framework for … | promised | `arplaboratory/neuromesh` | IEEE PDF (by hand) | cloned |
| SAOG: Spatial-Attribute-Aware 3D Object Grounding via … | promised | `TongxingJin/SAOG` | IEEE PDF (scan) | cloned |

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
| Papers added (`fulltext_code`) | 140 |
| … cloned and inspected | 138 |
| … repository not found | 2 |
| … forked into OpenSourceRoboticsRepos | 136 |
| Cloned repositories with Docker in the README | 20 of 138 |
| … that need ROS (README) | 27 of 138 (optional ROS: 11) |
| … with pixi in the README | 3 of 138 |

Every Docker and ROS README match of these repositories was reviewed by hand; the corrections
(in `curation.py`):

| Key | Repository | Value | Why |
|---|---|---|---|
| `DOCKER_MANUAL` | `ut-dragon-lab__aerial_lab` | no | only a .dockerignore in the file tree |
| `ROS_MANUAL` | `utiasSTARS__geodex` | optional | Python library; ROS 2 Nav2 planner and MoveIt 2 plugin as separate packages |
| `ROS_MANUAL` | `jlblancoc__nanoflann` | no | header-only library; ROS only as a distribution channel (vendor package builds) |
| `ROS_MANUAL` | `ut-dragon-lab__aerial_lab` | optional | ROS only to generate the URDF with xacro |
| `ROS_MANUAL` | `LTU-RAI__InLiER` | optional | ROS 2 nodes as one of several front-ends |
| `ROS_MANUAL` | `Kuntz-Lab__bendier` | no | ROS only named as a possible integration |
| `ROS_MANUAL` | `marmotlab__ORION` | optional | ROS 2 deployment in a separate repository |
| `ROS_MANUAL` | `chart-research__g-mapp` | optional | ROS 2 one of several setups in docs/setup.md |
| `ROS_MANUAL` | `aalto-intelligent-robotics__EGG` | data | ROS bags as input data |
| `ROS_MANUAL` | `DominikUrbaniak__obst-avoid-dmp-pi2` | optional | ROS 2 only for the pick-and-drop simulation part |
| `ROS_MANUAL` | `robotics-upo__gaussian-rio-cpp` | optional | README: 'ROS (optional)' |
| `ROS_MANUAL` | `Zolkin1__robot_rl` | optional | README: 'ROS2 is NOT a dependency of this project' (hardware transfer only) |
| `ROS_MANUAL` | `uzh-rpg__learning_on_the_fly` | optional | ROS Noetic in the conda environment only for hardware integration |
| `ROS_MANUAL` | `LTU-RAI__opt-key` | optional | a ROS 2 wrapper |
| `ROS_MANUAL` | `ZhichengSong6__FLORES` | optional | ROS 2 control only for Sim2Real deployment on the robot |
| `ROS_VERSION` | `utiasSTARS__geodex` | ROS2 | 'kinetic' only in 'kinetic-energy metric' |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2026_code_available.csv` | The 190 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `fulltext_code.csv` | Code links found in the arXiv full text, checked by hand (step 1d, 2026-12-13) |
| `repos/<owner>__<repo>/` | Cloned repositories (2.8 GB in all, 4 of them for `promised` papers; not meant to be committed) |
