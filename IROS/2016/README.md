# IROS 2016: papers with available source code

This folder finds the papers of the *2016 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2016: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
834 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2016_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and listed in `../../pipeline/README.md`. This
folder was first run on 2026-11-27, with the merged rules.

Abstracts from these years almost never contain repository URLs. Where the code was
released, the abstract says so in words ("open-source package", "the source code is publicly
available") and the repository is not linked, so the pipeline, which only follows links in the
abstract and on the linked project website, finds no repository for most of these papers.
They are counted as "no repository URL"; no repository was searched for by name.

## Hand-reviewed corrections

All matches, and every sentence mentioning open source, public availability or downloads in
the unmatched abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 5 sentences):** a "lock/release" mounting system, a
  simulation demonstrating a controller "implementation", a general statement about
  "availability of complex software models", the HAROS paper's "publicly available ROS
  repositories" (other people's code; the abstract doesn't say HAROS is released), and a
  simulator built on the Raven-II open-source surgical robot (someone else's software).
- **Added (`OPEN_SOURCE_OWN`, 6 sentences):** papers that call their own system open-source:
  HPP, the `epic` library, the mROBerTO millirobot, the CASPR platform, an open-source
  estimation and simulation package, and OpenSwarm. As in IROS 2025, an open-source robot
  platform counts; the adapted MORSE simulator (someone else's) does not.
- **Website:** no abstract links a project website.
- **Repository URLs:** there were none to check.
- **Docker and ROS:** nothing was cloned.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 834 |
| Abstract mentions code availability | **10** (1.2%) |
| `available` | 10 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 10 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (no website linked) | 0 |
| No repository URL | 10 |
| **Cloned** | **0** |

None of the 10 papers links a repository or a project website (one says "we share the code
on the website" without giving the address).

### Docker, ROS and pixi

Nothing was cloned, so the Docker, ROS and pixi columns are empty.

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
| `available` papers with a link from a PDF | 3 (arXiv 0, IEEE PDF 3) |
| `available` papers with a link from the GitHub search | 5 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 8 of 10 |
| … cloned and inspected | 8 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 8 |
| … that need ROS (README) | 2 of 8 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| CASPR: A comprehensive cable-robot analysis and simulation … | available | `darwinlau/CASPR` | GitHub search (checked by hand) | cloned |
| Fast range image-based segmentation of sparse 3D laser … | available | `PRBonn/depth_clustering` | GitHub search (checked by hand) | cloned |
| Log-space harmonic function path planning | available | `kylewray/epic` | GitHub search (checked by hand) | cloned |
| Map2DFusion: Real-time incremental UAV image mosaicing … | available | `zdzhaoyong/Map2DFusion` | GitHub search (checked by hand) | cloned |
| Omni-directional person tracking on a flying robot using … | available | `bennihepp/uwb_tracker_ros` | IEEE PDF (scan) | cloned |
| OpenSwarm: An event-driven embedded operating system for … | available | `OpenSwarm/OpenSwarm` | GitHub search (checked by hand) | cloned |
| Particle filter framework for 6D seam tracking under large … | available | `baggepinnen/PFSeamTracking.jl` | IEEE PDF (scan) | cloned |
| Probabilistic multi-class segmentation for the Amazon … | available | `https://gitlab.tubit.tu-berlin.de/rbo-lab/rbo-apc-object-segmentation` | IEEE PDF (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2016_code_available.csv` | The 10 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
