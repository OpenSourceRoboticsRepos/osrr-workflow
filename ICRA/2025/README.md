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

## Repositories found in PDFs and by GitHub search (2026-12-01)

IEEE Xplore abstracts often give no link, so the PDFs of the papers without one were scanned
(`pipeline/scan_pdfs.py`): IEEE PDFs downloaded by hand and the arXiv versions downloaded by
`pipeline/find_arxiv.py`. Every pick was checked by hand (the reason for each is in
`pdf_links.csv`). Since 2026-12-01 new repositories are linked and forked but **not cloned**
(`not_cloned`), so their Docker, ROS and pixi columns are empty; the tables above count only cloned
repositories and were written before these links were added. Links from the GitHub search
(`pipeline/find_github.py`, list in `search_links.csv`) are **not given by the paper**: the
repository has the paper's title in its README or description and is tied to an author, and each was
checked by hand; they are counted apart from the authors' own links.

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 21 (arXiv 21, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 13 / 1 |
| `available` papers with a repository link now (all sources) | 250 of 277 |
| … cloned and inspected | 212 |
| … linked, not cloned | 26 |
| … repository not found | 9 |
| Cloned `available` repositories with Docker in the README | 18 of 212 |
| … that need ROS (README) | 24 of 212 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| Air-FAR: Fast and Adaptable Routing for Aerial Navigation … | available | `Bottle101/Air-FAR` | arXiv (scan) | not cloned |
| AnyCar to Anywhere: Learning Universal Dynamics Model for … | available | `LeCAR-Lab/anycar` | arXiv (by hand) | not cloned |
| Bring Your Own Grasp Generator: Leveraging Robot Grasp … | available | `hsp-iit/byogg` | arXiv (by hand) | not cloned |
| CapBot: Enabling Battery-Free Swarm Robotics | available | `mknock-ctl/nrf5340-cpuapp` | GitHub search (checked by hand) | not cloned |
| DVM-SLAM: Decentralized Visual Monocular Simultaneous … | available | `jyjblrd/DVM-SLAM` | arXiv (by hand) | not cloned |
| Deep Learning Based Topography Aware Gas Source … | available | `CHTiansweet/Topography-aware-Gas-Source-Localization` | GitHub search (checked by hand) | not cloned |
| Digiforests: a Longitudinal Lidar Dataset for Forestry … | available | `PRBonn/digiforests` | GitHub search (checked by hand) | not cloned |
| Fast Global Localization on Neural Radiance Field | available | `kmk97/Fast-Loc-NeRF` | arXiv (scan) | not cloned |
| FlightForge: Advancing UAV Research with Procedural … | available | `ctu-mrs/flight_forge` | arXiv (by hand) | not cloned |
| Fusionsense: Bridging Common Sense, Vision, and Touch for … | available | `ai4ce/FusionSense` | arXiv (by hand) | not cloned |
| GET-Zero: Graph Embodiment Transformer for Zero-Shot … | available | `real-stanford/get_zero` | arXiv (by hand) | not cloned |
| GraspSAM: When Segment Anything Model Meets Grasp Detection | available | `gist-ailab/GraspSAM` | arXiv (by hand) | not cloned |
| Learning Visuotactile Skills With Two Multifingered Hands | available | `toruowo/hato` | arXiv (by hand) | not cloned |
| MARLadona - Towards Cooperative Team Play Using … | available | `leggedrobotics/marladona-isaac-lab` | arXiv (scan) | not cloned |
| MVCTrack: Boosting 3D Point Cloud Tracking via … | available | `StiphyJay/MVCTrack` | arXiv (scan) | not cloned |
| Multi-Agent Inverse Q-Learning from Demonstrations | available | `USC-Lira/MAMQL` | arXiv (by hand) | not cloned |
| One-Shot Imitation Under Mismatched Execution | available | `portal-cornell/rhyme` | arXiv (by hand) | not cloned |
| Online Diffusion-Based 3D Occupancy Prediction at the … | available | `arpg/sceneSense` | arXiv (scan) | not cloned |
| SaViD: Spectravista Aesthetic Vision Integration for … | available | `sanjay-810/SAVID` | arXiv (scan) | not cloned |
| Semi-Elastic LiDAR-Inertial Odometry | available | `ZikangYuan/semi_elastic_lio` | arXiv (by hand) | not cloned |
| SuPLE: Robot Learning with Lyapunov Rewards | available | `phunguyen1195/TruncLE` | arXiv (scan) | not cloned |
| The Experiment Orchestration System (EOS): Comprehensive … | available | `UNC-Robotics/eos` | GitHub search (checked by hand) | not cloned |
| UASTHN: Uncertainty-Aware Deep Homography Estimation for … | available | `arplaboratory/UASTHN` | arXiv (by hand) | not cloned |
| Visually Robust Adversarial Imitation Learning from Videos … | available | `VittorioGiammarino/C-LAIfO` | arXiv (scan) | not cloned |
| VizFlyt: Perception-centric Pedagogical Framework For … | available | `pearwpi/VizFlyt` | GitHub search (checked by hand) | not cloned |
| ZeroMimic: Distilling Robotic Manipulation Skills from Web … | available | `junyaoshi/ZeroMimic` | arXiv (by hand) | not cloned |
| Complementary Information Guided Occupancy Prediction via … | promised | `VitaLemonTea1/CIGOcc` | arXiv (scan) | not cloned |
| DGTR: Distributed Gaussian Turbo-Reconstruction for … | promised | `lifuguan/DGTR` | arXiv (by hand) | not cloned |
| Deformpam: Data-Efficient Learning for Long-Horizon … | promised | `xiaoxiaoxh/DeformPAM` | arXiv (by hand) | not cloned |
| Explore the LiDAR-Camera Dynamic Adjustment Fusion for 3D … | promised | `youngfly/Dynamic-Adjustment-Fusion` | arXiv (scan) | not cloned |
| From Cognition to Precognition: A Future-Aware Framework … | promised | `Zeying-Gong/Falcon` | arXiv (by hand) | not cloned |
| Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian … | promised | `APRIL-ZJU/Gaussian-LIC` | arXiv (by hand) | not cloned |
| Large-Scale UWB Anchor Calibration and One-Shot … | promised | `luobodan/GP-UWB-calibration` | arXiv (scan) | not cloned |
| LiteVLoc: Map-Lite Visual Localization for Image Goal … | promised | `RPL-CS-UCL/litevloc_code` | arXiv (by hand) | not cloned |
| Master Rules from Chaos: Learning to Reason, Plan, and … | promised | `RobotLL/MasterRulesFromChaos` | arXiv (by hand) | not cloned |
| One Map to Find Them All: Real-time Open-Vocabulary … | promised | `KTH-RPL/OneMap` | arXiv (by hand) | not cloned |
| Robo-GS: A Physics Consistent Spatial-Temporal Model for … | promised | `louhz/robogs` | GitHub search (checked by hand) | not cloned |
| Self-Improving Autonomous Underwater Manipulation | promised | `cvlab-columbia/aquabot` | arXiv (by hand) | not cloned |
| Swept Volume-Aware Trajectory Planning and MPC Tracking … | promised | `ccwss-maker/svplan` | arXiv (scan) | not cloned |
| UPTor: Unified 3D Human Pose Dynamics and Trajectory … | promised | `nisarganc/UPTor` | arXiv (by hand) | not cloned |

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
