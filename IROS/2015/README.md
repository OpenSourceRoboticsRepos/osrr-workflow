# IROS 2015: papers with available source code

This folder finds the papers of the *2015 IEEE/RSJ International Conference on Intelligent
Robots and Systems (IROS)* whose abstract says that the source code is available. It then
locates and clones each repository, and checks whether the repository uses Docker, ROS or
pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README
(`../../ICRA/2025/README.md`) describes each step and column in full. This README covers
what is specific to IROS 2015: the corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 1 file,
971 papers, no duplicate DOIs).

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

Each step adds columns to `IROS_2015_code_available.csv`. Step 1 rewrites that file from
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
- 2026-11-30: two repository links found in the papers' PDFs (`../../pipeline/scan_pdfs.py`, step 2b); see the results.

## Hand-reviewed corrections

All matches, and every sentence mentioning open source, public availability or downloads in
the unmatched abstracts, were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 8 sentences):** matches where "available", "implementation",
  "publish" or "provide" don't refer to released code: commercially available solutions, a
  publish-subscribe middleware, a programming model's guidelines, hardware implementations,
  other people's normal-estimation implementations, a previously developed (unreleased)
  surgical-robot software framework, and one `promised` match that referred to a commercial
  product.
- **Added (`OPEN_SOURCE_OWN`, 2 sentences):** the COSΦ pheromone system ("we provide it as a
  freely available open-source package") and Robot Web Tools ("has grown … as an open-source
  community"). Open-source mechanical designs (a 3D-printable payload mechanism and
  anthropomorphic robot hands) and other people's software (the NASA Tensegrity Robotics
  Toolkit) were not added.
- **Website:** the one linked page (`rll.berkeley.edu/iros2015colormodels`) only links the
  paper PDF and an e-mail address.
- **Repository URLs:** there were none to check.
- **Docker and ROS:** nothing was cloned.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 971 |
| Abstract mentions code availability | **8** (0.8%) |
| `available` | 8 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 8 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (0 of the 1 website checked) | 0 |
| Repository found in the paper's PDF | 2 |
| No repository URL | 6 |
| **Cloned** | **2** (`karlpauwels/simtrack`, `chili-epfl/pyrobots`; 11 MB) |

The 8 papers say their code is available but link no repository in the abstract. On
2026-11-30 their PDFs were read (`../../pipeline/scan_pdfs.py`, step 2b): SimTrack's footnote links
`karlpauwels/simtrack` and PYROBOTS's text "the source code and documentation, available
from" `chili-epfl/pyrobots`; both were cloned. The other 6 still have no repository: COSΦ and
the laser-camera calibration have no URL; the color-models PDF only links its project page
(no code link); the 3D surface descriptor's footnote URL lost its underscores in the PDF
(`ipa-josh/cob_environment_perception`), the articulated-structure estimator's is a bare
footnote (`iron76/bnt_time_varying`), and Robot Web Tools links only a protocol document
in `rosbridge_suite` (the project is the whole `RobotWebTools` organization); these three
are listed as candidates in `pdf_links.csv` for a decision by hand.

### Docker, ROS and pixi (2 cloned repositories)

- **Docker:** neither README mentions it; `simtrack` has its own `Dockerfile` at the root.
- **ROS:** `simtrack` needs ROS 1 (Kinetic, catkin; 8 packages). `pyrobots` only says it
  integrates with middlewares such as ROS ("ROS TF when available"), so it is set to
  `optional` by hand (`ROS_MANUAL`).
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
| `available` papers with a link from a PDF | 2 (arXiv 0, IEEE PDF 2) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 3 of 8 |
| … cloned and inspected | 3 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 0 of 3 |
| … that need ROS (README) | 1 of 3 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| COSΦ: Artificial pheromone system for robotic swarms … | available | `gestom/CosPhi` | GitHub search (checked by hand) | cloned |
| PYROBOTS, a toolset for robot executive control | available | `chili-epfl/pyrobots` | IEEE PDF (scan) | cloned |
| SimTrack: A simulation-based framework for scalable … | available | `karlpauwels/simtrack` | IEEE PDF (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `IROS_2015_code_available.csv` | The 8 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv`, `pdfs/` | Links found in the papers' PDFs (step 2b), and the PDFs (local only, IEEE's files) |
| `repos/<owner>__<repo>/` | Cloned repositories (11 MB; not meant to be committed) |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
