# ICRA 2019: papers with available source code

This folder finds the papers of the *2019 IEEE International Conference on Robotics and
Automation (ICRA)* whose abstract says that the source code is available. It then locates
and clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../2025/README.md`)
describes each step and column in full. This README covers what is specific to ICRA 2019:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 2 files,
1,026 papers, no duplicate DOIs).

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

Each step adds columns to `ICRA_2019_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This folder
was first run on 2026-11-27, after the rules were merged.

- Rerun on 2026-11-27 after the shared-rule revision (`../../pipeline/README.md`): no
  result changed; the new website pick prefers `dhaldane/OpenRoACH` (its name matches the
  website), so `URL_FIX` now keeps `yxyang/ros_openroach`.

## Hand-reviewed corrections

All matches without a repository URL, all matches that mention datasets or other people's
software, all open-source mentions in unmatched abstracts, and all website picks were
reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 3 papers):** "We moreover provide an implementation of this
  specification" and "We also provide a practical implementation for object fetching"
  (implementations, not releases), and Salty's "freely available UAV planning and simulation
  software suites UxAS and AMASE" (someone else's software).
- **Added (`OPEN_SOURCE_OWN`, 7 sentences):** papers that call their own system open-source:
  the suction pick-and-place pipeline, the procedural-perforation tool, the radar–camera–lidar
  calibration tool, Pavilion, Flappy Hummingbird, OpenRoACH, and the collaborative-transport
  algorithm released in the open-source Paparazzi autopilot.
- **Website picks:** all 5 were checked. OpenRoACH's wiki links several repositories; the
  automatic pick is `dhaldane/OpenRoACH`, which holds the mechanical design files.
  `URL_FIX` replaces it with `yxyang/ros_openroach`, the page's "ROS Integration" link,
  which fits the paper's onboard-ROS platform.
- **Repository URLs:** all 14 URLs passed `git ls-remote`; only the OpenRoACH pick above
  was corrected.
- **Dataset repository counted as code:** BLVD's abstract says "the benchmark can be
  downloaded from" its GitHub repository. "Benchmark" isn't one of the `data_only` words, so
  the paper stays `available`; the repository holds the dataset's description, calibration
  data and a few loading tools.
- **Code on hosts the pipeline doesn't accept:** libRSF's link goes through `mytuc.org`
  (resolved on the website to GitHub); others point to university pages
  (`ai.stanford.edu/mech-search`, `microgps.cs.princeton.edu`, `usa.honda-ri.com/hevi`),
  "an open repository" or a reference ("[1]") with no URL.
- **Docker and ROS (`ROS_MANUAL` in `curation.py`):** see the notes under the results.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 1,026 |
| Abstract mentions code availability | **39** (3.8%) |
| `available` | 39 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 39 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 9 |
| Repository found on the project website (5 of the 8 websites checked) | 5 |
| No repository URL (no link at all, or the website has none) | 25 |
| **Cloned** | **14** (700 MB) |
| Repository not found | 0 |
| Invalid URL | 0 |

The 3 websites without a repository link: Mechanical Search, MicroGPS (dataset downloads
only) and HEVI (a dataset request page).

### Docker (14 cloned repositories)

| `readme_docker` | Repos |
|---|---|
| `yes` | **1** (GtS, with its own Dockerfile) |
| `no` | 13 |

No other repository has Docker files.

### ROS (14 cloned repositories)

| `readme_ros` | Repos |
|---|---|
| `yes` | **6** |
| `optional` | 2 (PointNetGPD, GtS) |
| `no` | 6 |

- **Version of the 6:** ROS 1 in 5 (visual_mpc, CNN-SVO, TCG, mvp_grasp, ros_openroach),
  both in 1 (moveit_task_constructor, with ROS 1 and ROS 2 branches).
- **`optional` (set by hand):** PointNetGPD uses ROS only for the UR5 robot experiment, and
  GtS mentions ROS only for the real quadrotor.
- No repository has ROS packages that the README doesn't mention.

### pixi

No repository uses or mentions pixi.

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
| `available` papers with a link from a PDF | 10 (arXiv 7, IEEE PDF 3) |
| `available` papers with a link from the GitHub search | 6 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 2 (2 cloned) |
| `available` papers with a repository link now (all sources) | 30 of 39 |
| … cloned and inspected | 30 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 4 of 30 |
| … that need ROS (README) | 13 of 30 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Maximum Likelihood Approach to Extract Finite Planes … | available | `acschaefer/ppe` | arXiv (by hand) | cloned |
| ATLAS FaST: Fast and Simple Scheduled TDOA for Reliable … | available | `tudo-cni-atlas/atlas_rtls` | GitHub search (checked by hand) | cloned |
| An Extrinsic Calibration Tool for Radar, Camera and Lidar | available | `tudelft-iv/multi_sensor_calibration` | IEEE PDF (scan) | cloned |
| Beyond Point Clouds: Fisher Information Field for Active … | available | `uzh-rpg/rpg_information_field` | GitHub search (checked by hand) | cloned |
| Bioinspired Direct Visual Estimation of Attitude Rates … | available | `robotics-upo/OCELLIMAV-Project` | IEEE PDF (scan) | cloned |
| Bonnet: An Open-Source Training and Deployment Framework … | available | `PRBonn/bonnet` | arXiv (scan) | cloned |
| Critically fast pick-and-place with suction cups | available | `hungpham2511/rapid-transport` | arXiv (by hand) | cloned |
| Dynamically-consistent Generalized Hierarchical Control | available | `ndehio/2019_ICRA` | IEEE PDF (scan) | cloned |
| Flappy Hummingbird: An Open Source Dynamic Simulation of … | available | `purdue-biorobotics/flappy` | arXiv (scan) | cloned |
| GPS-Denied UAV Localization using Pre-existing Satellite … | available | `hmgoforth/gps-denied-uav-localization` | GitHub search (checked by hand) | cloned |
| Generative Deformation: Procedural Perforation for Elastic … | available | `ShaneTransue/generative_deformation` | GitHub search (checked by hand) | cloned |
| Pavilion: Bridging Photo-Realism and Robotics | available | `ProfFan/UnrealOpticalFlowDemo` | GitHub search (checked by hand) | cloned |
| RESLAM: A real-time robust edge-based SLAM system | available | `fabianschenk/RESLAM` | GitHub search (checked by hand) | cloned |
| Real-time Scalable Dense Surfel Mapping | available | `HKUST-Aerial-Robotics/DenseSurfelMapping` | arXiv (scan) | cloned |
| Stair Climbing Stabilization of the HRP-4 Humanoid Robot … | available | `stephane-caron/lipm_walking_controller` | arXiv (by hand) | cloned |
| The Phoenix Drone: An Open-Source Dual-Rotor Tail-Sitter … | available | `utiasSTARS/PhoenixDrone` | arXiv (scan) | cloned |
| Learning Deep Visuomotor Policies for Dexterous Hand … | page_code | `aravindr93/hand_dapg` | project page (checked by hand) | cloned |
| Robust Learning of Tactile Force Estimation through Robot … | page_code | `balakumar-s/biotac_force_net` | project page (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `ICRA_2019_code_available.csv` | The 39 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b): IEEE PDFs and arXiv versions (`*_arXiv.pdf`); the PDFs stay local |
| `repos/<owner>__<repo>/` | Cloned repositories (700 MB; not meant to be committed) |
