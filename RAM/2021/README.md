# RAM 2021: papers with available source code

This folder finds the articles of the *IEEE Robotics & Automation Magazine* (RAM) published in 2021
whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the RAM folders.
This README covers what is specific to RAM 2021: the hand-reviewed corrections and the results.

The input is `export_RAM_2021.csv`: the 120 articles with publication year 2021 in the two IEEE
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

Each step adds columns to `RAM_2021_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 1):** the Mobile Manipulation Hackathon report ("facilitate the
  implementation of mobile manipulators"), implementation as deployment.
- **Kept:** ReSort-IT, whose abstract links `kskmar/ReSort-IT` (the data set and "a group of image
  processing scripts").
- **Added (`ADD_BY_HAND`, 2):** two **R-Articles** (labelled so on the IEEE PDFs' first pages) whose
  abstracts say nothing about code: "Robot Dynamics Identification ... Kinova Jaco" (code on Code
  Ocean, on IEEE DataPort and as a zip on the authors' site) and "A Simple Visual-Servoing Task on a
  Low-Accuracy, Low-Cost Arm" (data, code and hardware designs on IEEE DataPort). Neither has a git
  repository, so both stay without a link and are not cloned.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Articles in the export | 120 |
| Abstract mentions code availability, or added by hand | **3** (2.5%) |
| `available` | 3 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 3 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 1 |
| Repository found on the project website (0 of the 0 websites checked) | 0 |
| Repository found in the paper's PDF (arXiv or IEEE) | 0 |
| Repository found by the GitHub search or by hand (not given by the paper) | 0 |
| No repository URL | 2 |
| **Cloned** | **1** (9 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (1 cloned repositories of `available` papers)

- **Docker in the README:** 0; Docker files of its own: 0.
- **ROS (`readme_ros`):** `no` 1.
- **pixi:** none.

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| A Simple Visual-Servoing Task on a Low-Accuracy, Low-Cost Arm: An Experimental Comparison Between Belief Space Planning and Proportional-Integral-Derivative Controllers | available | — | — |  |  |
| Robot Dynamics Identification: A Reproducible Comparison With Experiments on the Kinova Jaco | available | — | — |  |  |
| Robotic Waste Sorting Technology: Toward a Vision-Based Categorization System for the Industrial Robotic Separation of Recyclable Waste | available | `kskmar/ReSort-IT` | abstract | no | no |

## Files

| File | Content |
|---|---|
| `export_RAM_2021.csv` | The 2021 articles of the IEEE Xplore exports (input) |
| `RAM_2021_code_available.csv` | The 3 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `page_code_candidates.csv` | Unselected papers whose abstract links a web page, and any repository on it (none kept) |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `pdfs/` | The scanned PDFs (IEEE's and arXiv's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (9 MB; on `/data`, not meant to be committed) |
