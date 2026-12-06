# RAM 2026: papers with available source code

This folder finds the articles of the *IEEE Robotics & Automation Magazine* (RAM) published in 2026
whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the RAM folders.
This README covers what is specific to RAM 2026: the hand-reviewed corrections and the results.

The input is `export_RAM_2026.csv`: the 70 articles with publication year 2026 in the two IEEE
Xplore exports of RAM (`../export*.csv`; `../README.md` explains the split). Front matter without an
abstract and conference papers indexed under RAM were set aside.

## Steps

Run the steps from this folder, in this order (`../../CLAUDE.md` and `../../pipeline/README.md`
explain each one):

```bash
python3 ../../pipeline/filter_code_available.py   # 1.  filter the abstracts
python3 ../../pipeline/add_page_code.py           # 1b. papers whose project page links the code (page_code.csv)
python3 ../../pipeline/find_repos_on_websites.py  # 2.  look for repositories on the project websites
python3 ../../pipeline/add_pdf_links.py           # 2b. links found in the PDFs (pdf_links.csv)
python3 ../../pipeline/add_search_links.py        # 2c. links found by the GitHub search (search_links.csv)
python3 ../../pipeline/list_repos.py              # 3a. write repos/urls.txt
../../pipeline/clone.sh                           # 3b. clone the repositories
python3 ../../pipeline/add_clone_status.py        # 4.  record which repositories were cloned
python3 ../../pipeline/check_docker.py            # 5.  Docker usage
python3 ../../pipeline/check_ros.py               # 6.  ROS usage
python3 ../../pipeline/check_pixi.py              # 7.  pixi usage
python3 ../../pipeline/add_forks.py               # 8.  copies in the GitHub organization
```

Each step adds columns to `RAM_2026_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 1):** the soft-robot adaptability survey ("through the lenses of
  implementation").
- **Added (`OPEN_SOURCE_OWN`, 1):** PhysioSense ("an open-source framework for synchronized
  multimodal data acquisition").
- **Kept:** "The Open Motion Planning Library 2.0" ("OMPL, first released in 2008"), the library the
  article presents.
- **Links:** CARIC's page was picked as `caomuqing/caric_docker` (a Docker helper); `URL_FIX` sets
  `ntu-aris/caric_mission`, the page's first `git clone`. The GitHub search found `uiuckimlab/PAPRLE`
  (a `promised` paper whose code is now out) and the iMarkers repositories (the standalone
  detector, which includes the others as submodules, was kept). Set by hand: `ielmakri/PhysioSense`
  (the first author's repository; the search's pick was an unrelated game),
  `vinayakkapoor/vision_based_grasping_benchmarking` ("the official repository for A Benchmarking
  Study of Vision-based Robotic Grasping Algorithms") and `ompl/ompl`. The voice-and-pointing HRI
  article's IEEE PDF gives `laiyuzhi/NMM-HRI` ("our system design, algorithms, and solutions are
  open source, at ..."); the URL is split across a line, so it was set by hand in `pdf_links.csv`.
- **Docker and ROS (`ROS_MANUAL` 3):** `optional` for PAPRLE (MuJoCo, Isaac Gym, or ROS 1/ROS 2),
  PhysioSense (LSL streams; ROS named only as a possible output) and the iMarker detector (ROS only in
  the separate `iMarker_detector_ros`). `NMM-HRI` is a small catkin workspace (ROS messages and
  rosbags), but its README mentions neither ROS nor catkin, so by the README rule it stays `no`.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Articles in the export | 70 |
| Abstract mentions code availability, or added by hand | **7** (10.0%) |
| `available` | 6 |
| `promised` | 1 |
| `data_only` | 0 |

### Repositories for the 6 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| Repository found in the paper's PDF (arXiv or IEEE) | 1 |
| Repository found by the GitHub search or by hand (not given by the paper) | 4 |
| No repository URL | 0 |
| **Cloned** | **6** (1892 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (6 cloned repositories of `available` papers)

- **Docker in the README:** 1; Docker files of its own: 1.
- **ROS (`readme_ros`):** `no` 3, `optional` 2, `yes` 1.
- **pixi:** none.

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| A Comparative Analysis A Benchmarking Study of Vision-Based Robotic Grasping Algorithms | available | `vinayakkapoor/vision_based_grasping_benchmarking` | GitHub search / by hand | yes | yes (ROS 1) |
| Cooperative Aerial Robot Inspection Challenge: A Benchmark for Heterogeneous Multi-Uncrewed-Aerial-Vehicle Planning and Lessons Learned | available | `ntu-aris/caric_mission` | website | no | no |
| Natural Multimodal Fusion-Based Human–Robot Interaction: Application With Voice and Deictic Posture via Large Language Model | available | `laiyuzhi/NMM-HRI` | PDF | no | no |
| PAPRLE: Plug-And-Play Robotic Limb Environment: A Modular Ecosystem for Robotic Limbs | promised | `uiuckimlab/PAPRLE` | GitHub search / by hand | no | optional (ROS 1+ROS 2) |
| PhysioSense: An Open Source Multimodal Monitoring Framework for Human Movement and Behavior Analysis | available | `ielmakri/PhysioSense` | GitHub search / by hand | no | optional |
| The Open Motion Planning Library 2.0: Introducing a Major Evolution | available | `ompl/ompl` | GitHub search / by hand | no | no |
| Unveiling the Potential of iMarkers: Invisible Fiducial Markers for Advanced Robotics | available | `snt-arg/iMarker_detector_standalone` | GitHub search / by hand | no | optional |

## Repositories found in PDFs, by GitHub search and on project pages (2026-12-06)

Only 2 of the 1,319 RAM abstracts of 2015–2026 link a code repository, so for the papers without a
link the arXiv versions (`pipeline/find_arxiv.py`) and the IEEE PDFs of the four R-articles were
scanned (`pipeline/scan_pdfs.py`), and GitHub was searched by title (`pipeline/find_github.py`),
then by hand. This was done on 2026-12-06, when RAM was added, so the tables above include these
links. Links from the GitHub search (`search_links.csv`) are **not given by the paper**: the
repository gives the paper's title and is tied to an author, or was found by hand (the note in
`search_links.csv` says how); they are counted apart from the authors' own links.

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 1 (arXiv 0, IEEE PDF 1) |
| `available` papers with a link from the GitHub search | 4 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 1 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 6 of 6 |
| … cloned and inspected | 6 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 6 |
| … that need ROS (README) | 1 of 6 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| A Comparative Analysis A Benchmarking Study of … | available | `vinayakkapoor/vision_based_grasping_benchmarking` | GitHub search (checked by hand) | cloned |
| Natural Multimodal Fusion-Based Human–Robot Interaction: … | available | `laiyuzhi/NMM-HRI` | IEEE PDF (by hand) | cloned |
| PhysioSense: An Open Source Multimodal Monitoring … | available | `ielmakri/PhysioSense` | GitHub search (checked by hand) | cloned |
| The Open Motion Planning Library 2.0: Introducing a Major … | available | `ompl/ompl` | GitHub search (checked by hand) | cloned |
| Unveiling the Potential of iMarkers: Invisible Fiducial … | available | `snt-arg/iMarker_detector_standalone` | GitHub search (checked by hand) | cloned |
| PAPRLE: Plug-And-Play Robotic Limb Environment: A Modular … | promised | `uiuckimlab/PAPRLE` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_RAM_2026.csv` | The 2026 articles of the IEEE Xplore exports (input) |
| `RAM_2026_code_available.csv` | The 7 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `page_code_candidates.csv` | Unselected papers whose abstract links a web page, and any repository on it (none kept) |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned PDFs (IEEE's and arXiv's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (1892 MB; on `/data`, not meant to be committed) |
