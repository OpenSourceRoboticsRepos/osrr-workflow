# ICRA 2025: papers with available source code

This folder finds the papers of the *2025 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker,
ROS or pixi.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 8 files,
1,604 papers).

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

Each step adds columns to `ICRA_2025_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

### 1. Filter the abstracts: `filter_code_available.py`

The script merges the exports and removes duplicates by DOI. It keeps a paper if its abstract:

- contains a code-repository URL (github.com, any GitLab server, gitee.com, bitbucket.org,
  codeberg.org, sourceforge.net, or one of the institutional hosts listed in
  `../../pipeline/README.md`), or
- has a sentence that pairs a code word (*code, codebase, software, implementation*)
  with an availability word (*available, released, open-sourced, public, can be found,
  provided, …*), or
- describes the paper's own system as open-source ("AnyCar is fully open-source").
  These 12 papers were picked by hand and are listed in `OPEN_SOURCE_OWN` in `curation.py`.

Before matching, the script repairs spaces that the PDF text conversion put inside
URLs (`github.com/ owner/repo`, `https: //`, `github. io`). Code words followed by a
footnote number ("code1") also count.

The script does not keep:

- abstracts that only link a project page (github.io, sites.google.com) without
  mentioning code;
- mentions of other people's open-source tools or datasets ("based on four open-source
  datasets").

All borderline matches were reviewed by hand, and false positives were removed.

Each paper gets a `code_status`:

| `code_status` | Meaning |
|---|---|
| `available` | Code is released, or a code repository is linked |
| `promised` | Future tense only: "will be released", "upon acceptance", "intend to" |
| `data_only` | The linked repository only hosts a dataset or design files, with no mention of code |

### 2. Find repositories on project websites: `find_repos_on_websites.py`

This step covers `available` papers whose abstract has no repository URL. The script
fetches the project website linked in the abstract and extracts links to code
repositories.

- **Template credits are skipped.** These are links that appear on many project pages
  because of the page template or hosting, such as Nerfies, Academic-project-page-template,
  `google/safevalues` (on every Google Sites page), Bulma, `awesome-*` lists, and
  `*.github.io` repositories that only hold the website.
- **Links inside HTML comments are skipped.** Pages often keep a commented-out "Code"
  button until the code is released, or a link to another paper's repository left in the
  page template.
- **Datasets and dependencies are skipped:** Hugging Face datasets, and common dependencies
  such as SAM 2, DINOv2 and IsaacGymEnvs.
- **Google Sites redirect links are decoded** (`google.com/url?q=...`).
- **When a page links several repositories,** the script picks the one whose link text
  says "Code", or otherwise the first one. All candidates are kept in `website_repos.csv`.
- **URL typos from the PDF text conversion were fixed** before fetching (`WEBSITE_FIX` in
  `curation.py`):
  `vizfiyt` → `vizflyt`, `icrt.de` → `icrt.dev`, and `murpheylab.github.iollow-data-nerfl`
  → `murpheylab.github.io/low-data-nerf/`.

The `code_url_source` column says where the URL came from: `abstract`, `website`, or `pdf`
(found in the paper's PDF by `pipeline/scan_pdfs.py` and step 2b, `add_pdf_links.py`; see
`../../inbox/README.md`).

### 3. Clone: `list_repos.py` and `clone.sh`

- **URL list:** `list_repos.py` writes `repos/urls.txt` with the repository of every
  `available` and (since 2026-11-30) `promised` paper; `data_only` repositories, often large
  datasets, are not cloned. URLs that point to an organization rather than a repository are
  left out and recorded as `invalid_url` in step 4.
- **Shallow clones:** `git clone --depth 1`, latest commit only, no history.
- **No large files or submodules:** Git LFS files are skipped (`GIT_LFS_SKIP_SMUDGE=1`),
  and submodules are not fetched.
- **Parallel, with a time limit:** 6 clones run at once, with a 1-hour timeout for each.
  Failures other than "repository not found" are retried 2 at a time, and then as a partial
  clone (top-level files only, no files over 1 MB), logged as `partial`.
- **Folder names** follow the pattern `repos/<owner>__<repo>`.
- **Results** are written to `repos/clone_log.tsv` (URL, folder, result). Repositories
  already cloned are skipped, so the script can be run again safely.

Nine repository URLs were garbled by the PDF text conversion. They were corrected and
checked with `git ls-remote`; examples are `tud-amrISVG-MPPI` → `tud-amr/SVG-MPPI` and
`virtual-Iayer-…` → `virtual-layer-…`; `arc-1/rvg` → `arc-l/rvg` was only found on 2026-11-30. The corrections are listed in `URL_FIX` in
`curation.py`.

### 4. Clone status: `add_clone_status.py`

The script adds two columns. `repo_folder` is the folder inside `repos/`, and
`clone_status` has one of these values:

| `clone_status` | Meaning |
|---|---|
| `cloned` | Cloned successfully |
| `not_found` | GitHub returns "Repository not found": deleted, private, or a wrong URL |
| `invalid_url` | The URL is garbled, or points to a page or an organization rather than a repository |
| `not_attempted` | A `data_only` paper, whose repository is not cloned (datasets can take many GB). Repositories of `promised` papers are cloned since 2026-11-30 |
| (empty) | No repository URL |

### 5. Docker: `check_docker.py`

The script reads the README at the root of each repository and searches the whole
repository for container files.

| Column | Meaning |
|---|---|
| `readme_docker` | `yes` (the README gives Docker instructions for the repo's own code), `dependency` (Docker only for an outside tool), `planned` (a to-do item), `no`, `no_readme` |
| `docker_files` | Every `Dockerfile`, `docker-compose`, `compose.yaml` or `devcontainer.json` in the repository |
| `own_docker` | True if one of those files is at the repo root or in a top-level `docker*/`, `.devcontainer/` or `.github/` folder. This separates the repo's own files from Dockerfiles of bundled third-party code |

### 6. ROS: `check_ros.py`

| Column | Meaning |
|---|---|
| `readme_ros` | `yes` (the README's setup or run instructions need ROS), `optional` (a ROS interface is offered but not required), `data` (ROS only for rosbag datasets or data recording), `no` (not mentioned, or only in passing), `no_readme` |
| `ros_version` | `ROS1`, `ROS2`, `ROS1+ROS2` or `unknown`, based on the distro names (Noetic, Humble, …) and tools (catkin, colcon, …) the README mentions |
| `ros_packages` | Number of `package.xml` files in the repository |

Every README that matched a Docker or ROS keyword was reviewed by hand. The unclear
cases are listed in `DOCKER_MANUAL` and `ROS_MANUAL` in `curation.py`.

### 7. pixi: `check_pixi.py`

| Column | Meaning |
|---|---|
| `readme_pixi` | `yes` (the README at the repo root mentions pixi), `no`, `no_readme` |
| `pixi_files` | Every `pixi.toml`, `pixi.lock`, and `pyproject.toml` with a `[tool.pixi]` table in the repository |
| `pixi_text` | Other text files that mention pixi (docs, scripts, Dockerfiles, CI, `.gitignore`), apart from the files above |

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,604 |
| Abstract mentions code availability | **339** (21%) |
| `available` | 277 |
| `promised` | 55 |
| `data_only` | 7 |

### Repositories for the 277 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 159 |
| Repository found on the project website (65 of the 83 websites checked) | 65 |
| No repository URL (no link at all, or the website has none) | 53 |
| **Cloned** | **212** (23 GB) |
| Repository not found | 9 |
| Invalid URL | 3 |

The 9 repositories that no longer exist on GitHub:

- `DLRRM/fixture_generation`
- `roboticmanipulation/RNDF`
- `SJTUMKH/OCLTrav`
- `Huang121381/UAPnP`
- `NeSC-IV/AF-RLIO`
- `ocean-luna/Explainable-Prediction`
- `grasp-lyd/active-perception-game`
- `nstrndrbi/Mine-N-Learn`
- `Calvindrinks/music-walker`

The 18 websites without a repository link were 404s, template placeholders
(`github.com/YOUR REPO HERE`), "Code (coming soon)" pages, pages whose "Code" link is
commented out, or pages with no code link at all. One of them, the wood-log grasping
paper's `https://www.acin.tuwien.ac.at/en/d18a/`, is read since the rule revision (its
`.ac.at` domain was not recognised before) and has no code link.

Two results changed when the rules of the four conferences were merged (2026-11-26): the
PseudoTouch page's "Code" button is commented out ("Enable once the code is released"), and
the Panoptic-Depth Forecasting page only had a commented-out link to `CURB-SG`, another
paper's repository, which had been cloned and analysed as this paper's code.

One result changed in the rerun of 2026-11-27 after the shared-rule revision
(`../../pipeline/README.md`): "Mitigating Side Effects in Multi-Agent Systems Using Blame
Assignment" ("Code: https://tinyurl.com/…") now matches, and its short link leads to
`RECON-NSE-Mitigation`, which was cloned.

On 2026-11-30, when the repositories of `promised` papers were checked, `arc-1/rvg` turned out
to be `arc-l/rvg` ('l' read as '1', as in the `promised` IROS 2023 paper's `arc-1/mort`). It
was added to `URL_FIX` and cloned; it has no Docker, ROS or pixi.

### Docker (212 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **18** (8%) |
| `dependency` | 2 (`mats-gym`: CARLA; `remembr`: Milvus) |
| `planned` | 1 (`peract_bimanual`) |
| `no` | 186 |
| `no_readme` | 5 |

- **15 of the 18 include their own Dockerfile.** The other 3 (TranSplat, SpatialBot,
  VPMPCC) point to a ready-made image on Docker Hub or Google Drive.
- **11 more repos have their own Docker setup that the README doesn't mention:**
  FisheyeDepth, OCCUQ, nerfstudio-low-data, SSF, BODex, peract_bimanual, arena-rosnav,
  ghil-glue, Talk2Radar, vMF-Contact and ewfuentes/robot. Counting these, 29 repos (14%)
  come with Docker support of some kind.

### ROS (212 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **24** (11%) |
| `optional` | 4 |
| `data` | 5 |
| `no` | 174 |
| `no_readme` | 5 |

- **Version of the 24:** ROS 1 in 15 (almost all on Noetic), ROS 2 in 6 (mostly Humble,
  one on Jazzy), both named in 2, and unknown in 1.
- **ROS packages the README doesn't mention:** 11 repos contain `package.xml` files
  without saying anything about ROS. Two are clearly ROS-based: `arena-rosnav` (26
  packages) and `vtr3` (27 packages). The other 9 have a single `package.xml`, often a
  robot model or bundled dependency.

### pixi

Only `nerfstudio-low-data` has pixi files (`pixi.toml`, `pixi.lock`). They come from
upstream nerfstudio: the `pixi.toml` project is still named `nerfstudio`, and the
"Using Pixi" section of `docs/quickstart/installation.md` tells readers to clone
`nerfstudio-project/nerfstudio`. No README mentions pixi, and no repository has
`[tool.pixi]` in a `pyproject.toml`.

### Repositories of the 55 `promised` papers

Since 2026-11-30 the repositories of `promised` papers are cloned and checked too (those of
`data_only` papers are not). They are kept out of the tables above, which cover `available`
papers only, so that those stay comparable with the other folders.

| | Papers |
|---|---|
| Repository URL in the abstract or on the website | 35 |
| **Cloned** | **32** (4.6 GB) |
| of which hold no code yet (only a README, licence or images) | 4 |
| Repository not found | 2 (`DebuggerSunfz/PerceptDriveLM`, `Goldfish-Yu/CConv`) |
| Invalid URL | 1 (`xiaolousun`: an organization, no repository) |

- **No code yet:** `nubot-nudt/RLCNet`, `Nightwatch-Fox11/CGTrack`, `SYSU-RoboticsLab/RM-Planner`, `IRMVLab/FreeDriveRF`.
- **Docker in the README (3):** `hku-mars/M2Mapping` (ready-made image), `wooseongY/Go-RIO` (own Dockerfile), `url-kaist/MambaGlue` (ready-made image).
- **ROS in the README (6):** `wooseongY/Go-RIO` (ROS 1), `Yixin-F/LiLoc` (ROS 1), `centiLinda/AToM-human-prediction` (ROS 1), `kkkkkaiai/starshaped_roadmap` (ROS 1), `Haochen-Niu/STGPlanner` (ROS 1), `SYSU-RoboticsLab/NaviD` (ROS 1).
- **ROS optional:** `hku-mars/M2Mapping`, `MIT-SPARK/KISS-Matcher`.
- No repository uses or mentions pixi.
- `M2Mapping` ("not relies on ROS"; ROS only for visualization) and `KISS-Matcher` (a C++/Python library with a ROS 2 wrapper in `ros/`) are set to `optional` for ROS by hand (`ROS_MANUAL`).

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
| `available` papers with a link from a PDF | 29 (arXiv 21, IEEE PDF 8) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 13 / 1 |
| `page_code` papers (code only on the project page) | 92 (89 cloned) |
| `available` papers with a repository link now (all sources) | 258 of 277 |
| … cloned and inspected | 246 |
| … linked, not cloned | 0 |
| … repository not found | 9 |
| Cloned `available` repositories with Docker in the README | 24 of 246 |
| … that need ROS (README) | 31 of 246 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Air-FAR: Fast and Adaptable Routing for Aerial Navigation … | available | `Bottle101/Air-FAR` | arXiv (scan) | cloned |
| AnyCar to Anywhere: Learning Universal Dynamics Model for … | available | `LeCAR-Lab/anycar` | arXiv (by hand) | cloned |
| AstroLoc2: Fast Sequential Depth-Enhanced Localization for … | available | `nasa/astrobee` | IEEE PDF (scan) | cloned |
| Bring Your Own Grasp Generator: Leveraging Robot Grasp … | available | `hsp-iit/byogg` | arXiv (by hand) | cloned |
| CapBot: Enabling Battery-Free Swarm Robotics | available | `mknock-ctl/nrf5340-cpuapp` | GitHub search (checked by hand) | cloned |
| DVM-SLAM: Decentralized Visual Monocular Simultaneous … | available | `jyjblrd/DVM-SLAM` | arXiv (by hand) | cloned |
| Deep Learning Based Topography Aware Gas Source … | available | `CHTiansweet/Topography-aware-Gas-Source-Localization` | GitHub search (checked by hand) | cloned |
| Digiforests: a Longitudinal Lidar Dataset for Forestry … | available | `PRBonn/digiforests` | GitHub search (checked by hand) | cloned |
| Dual-Conditioned Temporal Diffusion Modeling for Driving … | available | `PeteBai/DcTDM` | IEEE PDF (scan) | cloned |
| Evaluating Human-Robot Skill Gaps in Electrical Circuit … | available | `peterso/robotlearningblock` | IEEE PDF (scan) | cloned |
| Fast Global Localization on Neural Radiance Field | available | `kmk97/Fast-Loc-NeRF` | arXiv (scan) | cloned |
| FlightForge: Advancing UAV Research with Procedural … | available | `ctu-mrs/flight_forge` | arXiv (by hand) | cloned |
| Fully Differentiable Adaptive Informative Path Planning | available | `itskalvik/SGP-Tools` | IEEE PDF (scan) | cloned |
| Fusionsense: Bridging Common Sense, Vision, and Touch for … | available | `ai4ce/FusionSense` | arXiv (by hand) | cloned |
| GET-Zero: Graph Embodiment Transformer for Zero-Shot … | available | `real-stanford/get_zero` | arXiv (by hand) | cloned |
| GraspSAM: When Segment Anything Model Meets Grasp Detection | available | `gist-ailab/GraspSAM` | arXiv (by hand) | cloned |
| In-Pipe Navigation Development Environment and a Smooth … | available | `AutoSyst/In-Pipe-Navigation-Development-Environment` | IEEE PDF (scan) | cloned |
| Learning Visuotactile Skills With Two Multifingered Hands | available | `toruowo/hato` | arXiv (by hand) | cloned |
| MARLadona - Towards Cooperative Team Play Using … | available | `leggedrobotics/marladona-isaac-lab` | arXiv (scan) | cloned |
| MVCTrack: Boosting 3D Point Cloud Tracking via … | available | `StiphyJay/MVCTrack` | arXiv (scan) | cloned |
| MochiSwarm: A Testbed for Robotic Micro-Blimps in … | available | `LehighBlimpGroup/BlimpSwarm` | IEEE PDF (scan) | cloned |
| Multi-Agent Inverse Q-Learning from Demonstrations | available | `USC-Lira/MAMQL` | arXiv (by hand) | cloned |
| One-Shot Imitation Under Mismatched Execution | available | `portal-cornell/rhyme` | arXiv (by hand) | cloned |
| Online Diffusion-Based 3D Occupancy Prediction at the … | available | `arpg/sceneSense` | arXiv (scan) | cloned |
| Partial-to-Full Registration based on Gradient-SDF for … | available | `utsTianchengLi/Bone-registration-for-CAOS` | IEEE PDF (scan) | cloned |
| Reliable Aerial Manipulation: Combining Visual Tracking … | available | `raptor-ethz/raptor_setup` | IEEE PDF (scan) | cloned |
| SaViD: Spectravista Aesthetic Vision Integration for … | available | `sanjay-810/SAVID` | arXiv (scan) | cloned |
| Semi-Elastic LiDAR-Inertial Odometry | available | `ZikangYuan/semi_elastic_lio` | arXiv (by hand) | cloned |
| SuPLE: Robot Learning with Lyapunov Rewards | available | `phunguyen1195/TruncLE` | arXiv (scan) | cloned |
| The Experiment Orchestration System (EOS): Comprehensive … | available | `UNC-Robotics/eos` | GitHub search (checked by hand) | cloned |
| UASTHN: Uncertainty-Aware Deep Homography Estimation for … | available | `arplaboratory/UASTHN` | arXiv (by hand) | cloned |
| Visually Robust Adversarial Imitation Learning from Videos … | available | `VittorioGiammarino/C-LAIfO` | arXiv (scan) | cloned |
| VizFlyt: Perception-centric Pedagogical Framework For … | available | `pearwpi/VizFlyt` | GitHub search (checked by hand) | cloned |
| ZeroMimic: Distilling Robotic Manipulation Skills from Web … | available | `junyaoshi/ZeroMimic` | arXiv (by hand) | cloned |
| 3D Spatial Understanding in MLLMs: Disambiguation and … | page_code | `birdy666/3DSpatialUnderstandingMLLM` | project page (checked by hand) | cloned |
| A Parameter-Efficient Tuning Framework for Language-Guided … | page_code | `hjy-u/ETRG-RGS` | project page (checked by hand) | cloned |
| A Real-to-Sim-to-Real Approach to Robotic Manipulation … | page_code | `shivanshpatel35/IKER` | project page (checked by hand) | cloned |
| AVD2: Accident Video Diffusion for Accident Video … | page_code | `An-Answer-tree/AVD2` | project page (checked by hand) | cloned |
| AdaptBot: Combining LLM with Knowledge Graphs and Human … | page_code | `sssshivvvv/adaptbot` | project page (checked by hand) | cloned |
| Adaptive Compliance Policy: Learning Approximate … | page_code | `yifan-hou/adaptive_compliance_policy` | project page (checked by hand) | cloned |
| Adaptive Energy Regularization for Autonomous Gait … | page_code | `Oscar-B-Liang/wtw_new` | project page (checked by hand) | cloned |
| Agile Continuous Jumping in Discontinuous Terrains | page_code | `yxyang/jumping_cod` | project page (checked by hand) | cloned |
| AlignBot: Aligning VLM-Powered Customized Task Planning … | page_code | `zxzm-zak/AlignBot` | project page (checked by hand) | cloned |
| BUMBLE: Unifying Reasoning and Acting with Vision-Language … | page_code | `UT-Austin-RobIn/BUMBLE` | project page (checked by hand) | cloned |
| Bio-Inspired Distributed Neural Locomotion Controller … | page_code | `eigenbot-dnlc/eigenbot-dnlc` | project page (checked by hand) | cloned |
| Blox-Net: Generative Design-for-Robot-Assembly Using VLM … | page_code | `Apgoldberg1/blox-net-coderelease` | project page (checked by hand) | cloned |
| COIGAN: Controllable Object Inpainting Through Generative … | page_code | `vrai-group/COIGAN-controllable-object-inpainting` | project page (checked by hand) | cloned |
| Cage: Causal Attention Enables Data-Efficient … | page_code | `cage-policy/CAGE` | project page (checked by hand) | cloned |
| Canonical Representation and Force-Based Pretraining of 3D … | page_code | `tianhaowuhz/3dtacdex` | project page (checked by hand) | cloned |
| Collaborative Motion Planning for Multi-Manipulator … | page_code | `isl-uva/2024_Collab_DMP_Sid_TianXu` | project page (checked by hand) | cloned |
| Contrastive Touch-to-Touch Pretraining | page_code | `MMintLab/CTTP` | project page (checked by hand) | cloned |
| Coordinated Multi-Robot Navigation with Formation Adaptation | page_code | `https://gitlab.com/HCRLab/project` | project page (checked by hand) | **not found** |
| CurricuLLM: Automatic Task Curricula Design for Learning … | page_code | `labicon/CurricuLLM` | project page (checked by hand) | cloned |
| DELTA: Decomposed Efficient Long-Term Robot Task Planning … | page_code | `boschresearch/DELTA` | project page (checked by hand) | cloned |
| DROP: Dexterous Reorientation via Online Planning | page_code | `Caltech-AMBER/drop` | project page (checked by hand) | cloned |
| Data-Efficient Learning from Human Interventions for … | page_code | `metadriverse/pvp4real` | project page (checked by hand) | cloned |
| DexMimicGen: Automated Data Generation for Bimanual … | page_code | `NVlabs/dexmimicgen` | project page (checked by hand) | cloned |
| Diff-Dagger: Uncertainty Estimation With Diffusion Policy … | page_code | `sean1295/DiffDAgger` | project page (checked by hand) | cloned |
| DroneDiffusion: Robust Quadrotor Dynamics Learning with … | page_code | `avirupdas55/DroneDiffusion` | project page (checked by hand) | cloned |
| Efficient Collision Detection Framework for Enhancing … | page_code | `lichadelz/sdfsc` | project page (checked by hand) | **not found** |
| Efficient Imitation Without Demonstrations via … | page_code | `utiasSTARS/vpace` | project page (checked by hand) | cloned |
| EgoMimic: Scaling Imitation Learning via Egocentric Video | page_code | `SimarKareer/EgoMimic` | project page (checked by hand) | cloned |
| EnvoDat: A Large-Scale Multisensory Dataset for Robotic … | page_code | `LinusNEP/EnvoDat` | project page (checked by hand) | cloned |
| Estimating High-Resolution Neural Stiffness Fields Using … | page_code | `uiuc-iml/openvsf` | project page (checked by hand) | cloned |
| FLEX: A Framework for Learning Robot-Agnostic Force-Based … | page_code | `tufts-ai-robotics-group/FLEX` | project page (checked by hand) | cloned |
| Fast Policy Synthesis with Variable Noise Diffusion Models | page_code | `Streaming-Diffusion-Policy/streaming_diffusion_policy` | project page (checked by hand) | cloned |
| Fast and Accurate Task Planning using Neuro-Symbolic … | page_code | `Minseo10/llm_tp` | project page (checked by hand) | cloned |
| FeelAnyForce: Estimating Contact Force Feedback from … | page_code | `prgumd/FeelAnyForce` | project page (checked by hand) | cloned |
| Flat'n'Fold: A Diverse Multi-Modal Dataset for Garment … | page_code | `cvas-ug/flat-n-fold` | project page (checked by hand) | cloned |
| Foundation Feature-Driven Online End-Effector Pose … | page_code | `tianshuwu/feepe` | project page (checked by hand) | cloned |
| GaussianRoom: Improving 3D Gaussian Splatting with SDF … | page_code | `xhd0612/GaussianRoom` | project page (checked by hand) | cloned |
| Gen-Drive: Enhancing Diffusion Generative Driving Policies … | page_code | `mczhi/gen-drive` | project page (checked by hand) | **not found** |
| Goal-Guided Reinforcement Learning: Leveraging Large … | page_code | `ChirikjianLab/LLMRL` | project page (checked by hand) | cloned |
| Hand-Object Interaction Pretraining from Videos | page_code | `hgaurav2k/hop` | project page (checked by hand) | cloned |
| HeRCULES: Heterogeneous Radar Dataset in Complex Urban … | page_code | `hanjun815/HeRCULES_Pointcloud_Toolbox` | project page (checked by hand) | cloned |
| In-Context Learning Enables Robot Action Prediction in LLMs | page_code | `davidyyd/roboprompt` | project page (checked by hand) | cloned |
| Inference-Time Policy Steering Through Human Interactions | page_code | `yanweiw/itps` | project page (checked by hand) | cloned |
| Interactive OT Gym: A Reinforcement Learning-Based … | page_code | `Zongcai23/ICRA2025-OT-Gym` | project page (checked by hand) | cloned |
| Jailbreaking LLM-Controlled Robots | page_code | `arobey1/robopair` | project page (checked by hand) | cloned |
| KALM: Keypoint Abstraction Using Large Models for … | page_code | `FANG-Xiaolin/KALM` | project page (checked by hand) | cloned |
| KUDA: Keypoints to Unify Dynamics Learning and Visual … | page_code | `StoreBlank/KUDA` | project page (checked by hand) | cloned |
| Knowledge-Driven Visual Target Navigation: Dual Graph … | page_code | `Dogplanningloyo/Dual-Graph-Navigation` | project page (checked by hand) | cloned |
| Large-Scale Gaussian Splatting SLAM | page_code | `lsg-slam/LSG-SLAM` | project page (checked by hand) | cloned |
| Learning Dual-Arm Coordination for Grasping Large Flat … | page_code | `wyl1253/Learning-Dual-arm-Coordination-for-Grasping-Large-Flat-Objects` | project page (checked by hand) | cloned |
| Learning-Based Dynamic Robot-to-Human Handover | page_code | `hyeonseong-kim98/dynamic_handover_dataset` | project page (checked by hand) | cloned |
| Local Policies Enable Zero-Shot Long-Horizon Manipulation | page_code | `mihdalal/manipgen` | project page (checked by hand) | cloned |
| Low-Rank Adaptation-Based All-Weather Removal for … | page_code | `sudraj2002/LoRA-Align` | project page (checked by hand) | cloned |
| MapEx: Indoor Structure Exploration with Probabilistic … | page_code | `castacks/MapEx` | project page (checked by hand) | cloned |
| MatchMaker: Automated Asset Generation for Robotic Assembly | page_code | `wangyian-me/MatchMaker_Code` | project page (checked by hand) | cloned |
| MultiTalk: Introspective and Extrospective Dialogue for … | page_code | `CRRL-Control-Robotics-Research-Lab/multitalk` | project page (checked by hand) | cloned |
| NeuGrasp: Generalizable Neural Surface Reconstruction with … | page_code | `Qingyu-Fan/NeuGrasp` | project page (checked by hand) | cloned |
| Neural $\mathcal{L}_{1}$ Adaptive Control of Vehicle … | page_code | `mukhe027/Pybullet_f1tenth_adaptive_controller` | project page (checked by hand) | cloned |
| Neural Dynamics Augmented Diffusion Policy | page_code | `warshallrho/Dynamics-DP` | project page (checked by hand) | cloned |
| Neuraloc: Visual Localization in Neural Implicit Map With … | page_code | `zju3dv/Vox-Surf` | project page (checked by hand) | cloned |
| Next Best Sense: Guiding Vision and Touch with FisherRF … | page_code | `armlabstanford/NextBestSense` | project page (checked by hand) | cloned |
| ORLA*: Mobile Manipulator-Based Object Rearrangement with … | page_code | `gaokai15/ORLA-Star` | project page (checked by hand) | cloned |
| One-Shot Dual-Arm Imitation Learning | page_code | `kelthuzadyl/ODIL` | project page (checked by hand) | cloned |
| One-Shot Manipulation Strategy Learning by Making Contact … | page_code | `nature21/magic` | project page (checked by hand) | cloned |
| One-Shot Video Imitation via Parameterized Symbolic … | page_code | `jianrenw/PSAG` | project page (checked by hand) | cloned |
| OoDIS: Anomaly Instance Segmentation and Detection Benchmark | page_code | `kumuji/anomaly-benchmark-suite` | project page (checked by hand) | cloned |
| OpenGS-SLAM: Open-Set Dense Semantic SLAM with 3D Gaussian … | page_code | `YOUNG-bit/open_semantic_slam` | project page (checked by hand) | cloned |
| P3-PO: Prescriptive Point Priors for Visuo-Spatial … | page_code | `mlevy2525/P3PO` | project page (checked by hand) | cloned |
| PRESTO: Fast Motion Planning Using Diffusion Models Based … | page_code | `kiwi-sherbet/PRESTO` | project page (checked by hand) | cloned |
| PROBE: Proprioceptive Obstacle Detection and Estimation … | page_code | `dhruvmetha/probe` | project page (checked by hand) | cloned |
| Physics-Informed Split Koopman Operators for … | page_code | `Orikson/Physics-Informed-Split-Koopman-Operators` | project page (checked by hand) | cloned |
| Quart-Online: Latency-Free Multimodal Large Language Model … | page_code | `yuan48/QUART-Online` | project page (checked by hand) | cloned |
| R+X: Retrieval and Execution from Everyday Human Videos | page_code | `gpapagiannis/r-plus-x-hand2actions` | project page (checked by hand) | cloned |
| Robots that Learn to Safely Influence via … | page_code | `CMU-IntentLab/safe-influence` | project page (checked by hand) | cloned |
| Robust Robot Walker: Learning Agile Locomotion over Tiny … | page_code | `zst1406217/robust_robot_walker` | project page (checked by hand) | cloned |
| SPINE: Online Semantic Planning for Missions with … | page_code | `KumarRobotics/spine` | project page (checked by hand) | cloned |
| SPOT: SE(3) Pose Trajectory Diffusion for Object-Centric … | page_code | `NVlabs/object_centric_diffusion` | project page (checked by hand) | cloned |
| Safe Leaf Manipulation for Accurate Shape and Pose … | page_code | `ShaoxiongYao/SafeLeafManip` | project page (checked by hand) | cloned |
| Self-Supervised Meta-Learning for All-Layer DNN-Based … | page_code | `LeCAR-Lab/SSML-AC` | project page (checked by hand) | cloned |
| SplatSim: Zero-Shot Sim2Real Transfer of RGB Manipulation … | page_code | `qureshinomaan/SplatSim` | project page (checked by hand) | cloned |
| SuFIA-BC: Generating High Quality Demonstration Data for … | page_code | `orbit-surgical/orbit-surgical` | project page (checked by hand) | cloned |
| SuperQ-GRASP: Superquadrics-Based Grasp Pose Estimation on … | page_code | `TuXun1999/SuperQ-GRASP` | project page (checked by hand) | cloned |
| SurgPose: a Dataset for Articulated Robotic Surgical Tool … | page_code | `zijianwu1231/SurgPose` | project page (checked by hand) | cloned |
| Towards Effective Utilization of Mixed-Quality … | page_code | `junxix/s2i` | project page (checked by hand) | cloned |
| TransDiff: Diffusion-Based Method for Manipulating … | page_code | `Trans-Diff/TransDiff` | project page (checked by hand) | cloned |
| UAD: Unsupervised Affordance Distillation for … | page_code | `TangYihe/unsup-affordance` | project page (checked by hand) | cloned |
| UGotMe: An Embodied System for Affective Human-Robot … | page_code | `lipzh5/AmecaVLE` | project page (checked by hand) | cloned |
| Verifiably Following Complex Robot Instructions with … | page_code | `benedictquartey/robotlimp` | project page (checked by hand) | cloned |
| ViViDex: Learning Vision-Based Dexterous Manipulation from … | page_code | `zerchen/vividex_mujoco` | project page (checked by hand) | cloned |
| Vision-Based Fuzzy Control System with Intention Detection … | page_code | `tbs-ualberta/Fuzzy-Control-Smart-Walker` | project page (checked by hand) | cloned |
| Weathergs: 3D Scene Reconstruction in Adverse Weather … | page_code | `Jumponthemoon/WeatherGS` | project page (checked by hand) | cloned |
| X-MOBILITY: End-to-End Generalizable Navigation via World … | page_code | `NVlabs/X-Mobility` | project page (checked by hand) | cloned |
| Complementary Information Guided Occupancy Prediction via … | promised | `VitaLemonTea1/CIGOcc` | arXiv (scan) | cloned |
| DGTR: Distributed Gaussian Turbo-Reconstruction for … | promised | `lifuguan/DGTR` | arXiv (by hand) | cloned |
| Deformpam: Data-Efficient Learning for Long-Horizon … | promised | `xiaoxiaoxh/DeformPAM` | arXiv (by hand) | cloned |
| Explore the LiDAR-Camera Dynamic Adjustment Fusion for 3D … | promised | `youngfly/Dynamic-Adjustment-Fusion` | arXiv (scan) | cloned |
| From Cognition to Precognition: A Future-Aware Framework … | promised | `Zeying-Gong/Falcon` | arXiv (by hand) | cloned |
| Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian … | promised | `APRIL-ZJU/Gaussian-LIC` | arXiv (by hand) | cloned |
| Large-Scale UWB Anchor Calibration and One-Shot … | promised | `luobodan/GP-UWB-calibration` | arXiv (scan) | cloned |
| LiteVLoc: Map-Lite Visual Localization for Image Goal … | promised | `RPL-CS-UCL/litevloc_code` | arXiv (by hand) | cloned |
| Master Rules from Chaos: Learning to Reason, Plan, and … | promised | `RobotLL/MasterRulesFromChaos` | arXiv (by hand) | cloned |
| One Map to Find Them All: Real-time Open-Vocabulary … | promised | `KTH-RPL/OneMap` | arXiv (by hand) | cloned |
| Robo-GS: A Physics Consistent Spatial-Temporal Model for … | promised | `louhz/robogs` | GitHub search (checked by hand) | cloned |
| Self-Improving Autonomous Underwater Manipulation | promised | `cvlab-columbia/aquabot` | arXiv (by hand) | cloned |
| Swept Volume-Aware Trajectory Planning and MPC Tracking … | promised | `ccwss-maker/svplan` | arXiv (scan) | cloned |
| UPTor: Unified 3D Human Pose Dynamics and Trajectory … | promised | `nisarganc/UPTor` | arXiv (by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2025_code_available.csv` | The 339 papers, with all the columns described above |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (27 GB in all, 32 of them for `promised` papers; not meant to be committed) |
