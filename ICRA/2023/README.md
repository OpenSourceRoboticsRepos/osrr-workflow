# ICRA 2023: papers with available source code

This folder finds the papers of the *2023 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2023:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 5 files,
1,347 papers, no duplicate DOIs; 6 have no abstract).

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

Each step adds columns to `ICRA_2023_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): sentences
  like "Videos and code at http://…" and "Link to code: https://…" now match (ViNL, cloned
  from its website; the Rutgers global-dynamics paper, whose short link has no repository),
  StereoVoxelNet's `lhy.xyz` website is now read (repository cloned), and the website pick
  chooses the Drake-TAMP repository by itself, so its `URL_FIX` entry was removed.
- Rerun on 2026-11-30: the repositories of `promised` papers are now cloned and checked
  too (`data_only` ones are not); see "Repositories of the 20 `promised` papers" below. The
  tables for `available` papers did not change.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 7 substrings):** prior work ("many open-source hardware and
  software frameworks for wheeled robots"; the CRS paper's own sentence still matches),
  "latent code", "code" only in a dataset URL path (`data-sets-code`), and sentences about
  control software or algorithm implementations rather than a release.
- **Added (`OPEN_SOURCE_OWN`, 6 sentences):** PRL4AirSim ("a github repo and videos"), a
  reconstruction pipeline "released to the public as an open-source project", WorldGen,
  a large-scale navigation benchmark, a benchmark suite, and a LiDAR-camera calibration
  toolbox.
- **Websites (`WEBSITE_FIX`):** `sites.google.com/berkeley.edulsystematiccomparison` ('/'
  read as 'l') was corrected; the page has no repository link.
- **Website picks:** 36 of the 40 websites gave a repository. The Drake-TAMP page lists
  two papers; the pick is this paper's repository,
  `rvl-lab-utoronto/policy-guided-lazy-tamp`. Code as Policies links into
  `google-research/google-research`, a collection of hundreds of projects in one
  repository (see below). The other 4 websites have no repository link (US2QNet, the
  AlphaGarden comparison, the `go.rutgers.edu` short link) or are gone (LFMC: 404).
- **Repository URLs (`URL_FIX`):** every URL was checked with `git ls-remote`.
  `kev-in-ta/12e` → `l2e` ('l' read as '1'), and `http://` → `https://` for
  `jiffy-compression`. Four don't exist: `bitbucket.org/gmmregistration/gmm_registration`
  (asks for a login), `valerijah/grasping_siamese_mask_rcnn`, `stnoah1/PORT` and
  `TB5z035/URAD-LA`.
- **Docker and ROS (`DOCKER_MANUAL`, `ROS_MANUAL`):** see the notes under the results.
- **Chronos and CRS (`gitlab.ethz.ch/ics/crs`, from the arXiv PDF):** the repository exists (checked with `git ls-remote` on
  2026-12-01), but ETH's GitLab later answered every automated request with HTTP 429 behind a
  bot check, so step 3b logs it as failed and it shows as `not_found`.
- **IEEE PDF links (2026-12-07, `ROS_MANUAL`):** `ZJUTongYang/seftpp` set to `no` for ROS: its README says the code "will be re-written … into a ROS package" later.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,347 |
| Abstract mentions code availability | **199** (14.8%) |
| `available` | 173 |
| `promised` | 20 |
| `data_only` | 6 |

### Repositories for the 173 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 110 |
| Repository found on the project website (36 of the 40 websites checked) | 36 |
| No repository URL (no link at all, or the website has none) | 27 |
| **Cloned** | **142** (14 GB) |
| Repository not found | 4 |
| Invalid URL | 0 |

- **Clone retries:** 13 repositories failed on the first run with dropped connections or
  were never reached because the run was interrupted; all were cloned on a second attempt.
- **`google-research/google-research` is a partial clone:** only the top-level files and
  the `code_as_policies/` folder, without files over 1 MB
  (`git clone --depth 1 --filter=blob:limit=1m --sparse`, then
  `git sparse-checkout set code_as_policies`). The Docker, ROS and pixi checks read the
  top-level README, which is Google's general one; `code_as_policies/` uses none of the
  three.

### Docker (142 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **13** (9%) |
| `dependency` | 1 |
| `no` | 125 |
| `no_readme` | 3 |

- **10 of the 13 include their own Dockerfile.** The other 3 use an image on Docker Hub:
  `ADAPT`, `sRGB-TIR` and `AvoidBench`.
- **Set by hand:** `Structure-PLP-SLAM` is `no` (its README says it "does **not** support
  using ROS and Docker"; the Dockerfile in `viewer/` belongs to a bundled viewer);
  `ViPFormer` is `dependency` (Docker only runs a local wandb server).
- **4 more repos have their own Docker files that the README doesn't mention:**
  `Sonicverse`, `PRL4AirSim`, `MB-TREX` (no README) and `Orbeez-SLAM`.
  `RNN-Quadrotor-controller` and `Sim2Real2` contain Docker files of bundled code only.
  Counting the 4, 17 repos (12%) come with Docker support.

### ROS (142 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **20** (14%) |
| `optional` | 4 |
| `data` | 2 |
| `no` | 113 |
| `no_readme` | 3 |

- **Version of the 20:** ROS 1 in 18, ROS 2 in 1 (`FogROS2`), both in 1
  (`sonar_context`, with ROS 1 and ROS 2 applications).
- **`optional`:** `IMOMD-RRTStar` (a dependency-free library plus a ROS wrapper),
  `fewsol-toolkit` (optional AR-tag tracking), `opa` (ROS and Rviz only to debug the
  model in 3D) and `stereovoxelnet` (set by hand: "ROS Noetic (Optional)").
- **`data`:** `l2e` (an extraction script for ROS bags) and `DIME-Models` (ROS only in the
  separate demonstration-collection repositories).
- **Set to `no` by hand:** `Structure-PLP-SLAM` (see Docker), `Edge-Grasp-Network` and
  `3D-DAT` (ROS packages listed as future work), `reflectance_field_map` (ROS integration
  announced for January 2024) and `optas` (ROS support moved to the separate `optas_ros`).
- **ROS packages the README doesn't mention (7 repos):** `policy-guided-lazy-tamp` (8
  `package.xml`), `MPC-D-CBF` (7), `PRL4AirSim` (4), `lndf_robot` (4), `Sonicverse` (3),
  `JointCalib` (1) and `Frida` (1).

### pixi

No repository uses or mentions pixi.

### Repositories of the 20 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 16 |
| **Cloned** | **16** (569 MB) |
| of which hold no code yet (only a README, licence or images) | 2 |

- **No code yet:** `kingwmk/GANet`, `IRMVLab/PLPE-Depth`.
- **Own Docker files the README doesn't mention:** `WATonomous/control`.
- **ROS in the README (1):** `zhuge2333/4DRadarSLAM` (ROS 1).
- **ROS optional:** `ucsdarclab/thread-reconstruction`.
- **ROS packages the README doesn't mention:** `WATonomous/control` (6).
- No repository uses or mentions pixi.
- `IRMVLabIPLPE-Depth` → `IRMVLab/PLPE-Depth` (`URL_FIX`: '/' read as 'I').
- `thread-reconstruction` is set to `optional` for ROS by hand (`ROS_MANUAL`): one ROS node; the reconstruction code runs without ROS.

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
| `available` papers with a link from a PDF | 13 (arXiv 9, IEEE PDF 4) |
| `available` papers with a link from the GitHub search | 4 |
| `promised` papers with a link from a PDF / the GitHub search | 1 / 0 |
| `page_code` papers (code only on the project page) | 23 (23 cloned) |
| `available` papers with a repository link now (all sources) | 163 of 173 |
| … cloned and inspected | 158 |
| … linked, not cloned | 0 |
| … repository not found | 5 |
| Cloned `available` repositories with Docker in the README | 17 of 158 |
| … that need ROS (README) | 24 of 158 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| 3D VSG: Long-term Semantic Scene Change Prediction through … | available | `ethz-asl/3d_vsg` | arXiv (by hand) | cloned |
| A Benchmark for Multi-Robot Planning in Realistic, Complex … | available | `boschresearch/mrp_bench` | IEEE PDF (scan) | cloned |
| A Graph-Based Optimization Framework for Hand-Eye … | available | `https://bitbucket.org/freelist/gm_handeye` | arXiv (scan) | cloned |
| AIMY: An Open-source Table Tennis Ball Launcher for … | available | `intelligent-soft-robots/aimy_target_shooting` | GitHub search (checked by hand) | cloned |
| AMSwarm: An Alternating Minimization Approach for Safe … | available | `utiasDSL/AMSwarm` | arXiv (scan) | cloned |
| COVINS-G: A Generic Back-end for Collaborative … | available | `v4rl-ucy/covins` | GitHub search (checked by hand) | cloned |
| Chronos and CRS: Design of a miniature car-like robot and … | available | `https://gitlab.ethz.ch/ics/crs` | arXiv (by hand) | cloned |
| Continuous-Time Gaussian Process Motion-Compensation for … | available | `UTS-CAS/gp_comet` | arXiv (by hand) | cloned |
| Data-driven Loop Closure Detection in Bathymetric Point … | available | `tjr16/bathy_nn_learning` | GitHub search (checked by hand) | cloned |
| Differentiable Collision Detection for a Set of Convex … | available | `kevin-tracy/DifferentiableCollisions.jl` | arXiv (scan) | cloned |
| General, Single-shot, Target-less, and Automatic … | available | `koide3/direct_visual_lidar_calibration` | arXiv (scan) | cloned |
| Large-Scale Radar Localization using Online Public Maps | available | `perception-and-robotics-group/radarOSM` | IEEE PDF (scan) | **not found** |
| Model-Agnostic Multi-Agent Perception Framework | available | `DerrickXuNu/model_anostic` | arXiv (scan) | cloned |
| On Legible and Predictable Robot Navigation in Multi-Agent … | available | `jlbas/LPSNav` | IEEE PDF (scan) | cloned |
| Self-Entanglement-Free Tethered Path Planning for … | available | `ZJUTongYang/seftpp` | IEEE PDF (scan) | cloned |
| The Sum of Its Parts: Visual Part Segmentation for … | available | `utiasSTARS/inertial-identification-with-part-segmentation` | arXiv (by hand) | cloned |
| Using Registration with Fourier-SOFT in 2D (FS2D) for … | available | `constructor-robotics/fourier-soft-2d` | GitHub search (checked by hand) | cloned |
| An Architecture for Reactive Mobile Manipulation On-The-Move | page_code | `BenBurgessLimerick/ManipulationOnTheMove` | project page (checked by hand) | cloned |
| CabiNet: Scaling Neural Collision Detection for Object … | page_code | `NVlabs/cabi_net` | project page (checked by hand) | cloned |
| Efficiently Learning Small Policies for Locomotion and … | page_code | `hegde95/AdaptivePolicyLearning` | project page (checked by hand) | cloned |
| Extraneousness-Aware Imitation Learning | page_code | `zhengrc19/eil-code` | project page (checked by hand) | cloned |
| Fast-Grasp'D: Dexterous Multi-finger Grasp Generation … | page_code | `dylanturpin/fast-graspd` | project page (checked by hand) | cloned |
| GraspNeRF: Multiview-based 6-DoF Grasp Detection for … | page_code | `PKU-EPIC/GraspNeRF` | project page (checked by hand) | cloned |
| Holo-Dex: Teaching Dexterity with Immersive Mixed Reality | page_code | `SridharPandian/Holo-Dex` | project page (checked by hand) | cloned |
| MVTrans: Multi-View Perception of Transparent Objects | page_code | `ac-rad/MVTrans` | project page (checked by hand) | cloned |
| NOPA: Neurally-guided Online Probabilistic Assistance for … | page_code | `xavierpuigf/online_watch_and_help` | project page (checked by hand) | cloned |
| Neural Grasp Distance Fields for Robot Manipulation | page_code | `facebookresearch/NGDF` | project page (checked by hand) | cloned |
| Open-vocabulary Queryable Scene Representations for Real … | page_code | `ericrosenbrown/nlmap_spot` | project page (checked by hand) | cloned |
| ProgPrompt: Generating Situated Robot Task Plans using … | page_code | `NVlabs/progprompt-vh` | project page (checked by hand) | cloned |
| RLAfford: End-to-End Affordance Learning for Robotic … | page_code | `hyperplane-lab/RLAfford` | project page (checked by hand) | cloned |
| SCARP: 3D Shape Completion in ARbitrary Poses for Improved … | page_code | `vanhalen42/SCARP` | project page (checked by hand) | cloned |
| Simultaneous Tactile Estimation and Control of Extrinsic … | page_code | `sangwkim/Tactile-Estimator-Controller` | project page (checked by hand) | cloned |
| Tac-VGNN: A Voronoi Graph Neural Network for Pose-Based … | page_code | `Neo-manchester/Tac-VGNN` | project page (checked by hand) | cloned |
| TrafficGen: Learning to Generate Diverse and Realistic … | page_code | `metadriverse/trafficgen` | project page (checked by hand) | cloned |
| TransVisDrone: Spatio-Temporal Transformer for … | page_code | `tusharsangam/TransVisDrone` | project page (checked by hand) | cloned |
| USEEK: Unsupervised SE(3)-Equivariant 3D Keypoints for … | page_code | `Steven-xzr/USEEK` | project page (checked by hand) | cloned |
| VP-STO: Via-point-based Stochastic Trajectory Optimization … | page_code | `JuJankowski/vp-sto` | project page (checked by hand) | cloned |
| Visual Language Maps for Robot Navigation | page_code | `vlmaps/vlmaps` | project page (checked by hand) | cloned |
| Zero-Shot Transfer of Haptics-Based Object Insertion … | page_code | `isl-org/0shot-object-insertion` | project page (checked by hand) | cloned |
| nerf2nerf: Pairwise Registration of Neural Radiance Fields | page_code | `nerf2nerf/nerf2nerf` | project page (checked by hand) | cloned |
| StereoPose: Category-Level 6D Transparent Object Pose … | promised | `leo94-hk/StereoPose` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2023_code_available.csv` | The 199 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (14 GB in all, 16 of them for `promised` papers; not meant to be committed) |
