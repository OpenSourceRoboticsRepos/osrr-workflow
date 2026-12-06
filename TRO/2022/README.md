# TRO 2022: papers with available source code

This folder finds the papers of the journal *IEEE Transactions on Robotics (T-RO)* published in
2022 whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the T-RO folders.
This README covers what is specific to T-RO 2022: the hand-reviewed corrections and the results.

The input is `export_TRO_2022.csv`: the 271 papers with publication year 2022 in the three IEEE
Xplore exports of T-RO (`../export*.csv`; `../README.md` explains the split). It holds no front
matter and no duplicate DOIs.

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

Each step adds columns to `TRO_2022_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 1):** "we developed both online and offline PICE implementations"
  (variants of the method).
- **Website (`WEBSITE_FIX`):** M-LOAM's project page (`ram-lab.com/file/site/m-loam`) is gone, so it
  points to the code in the first author's account, `gogojjh/M-LOAM` (checked with `git ls-remote`).
- **Links:** three are in the abstracts (online object segmentation, the reconfigurable-robot
  knowledge base, and the `promised` LiCaS3, which has its code now). The arXiv versions gave
  FAST-LIO2 (a hyperlink), Scan Context++ (`gisbi-kim/scancontext`, "Code will be available";
  the search also found `scancontext_tro`, but the paper's own link was kept) and the Behavior Trees
  concurrency code (`miccol/TRO2021-code`, set by hand from the hyperlinks).
- **Docker and ROS:** the keyword results are right (FAST-LIO2 and M-LOAM need ROS 1; LiCaS3 has
  Docker).

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Papers in the export | 271 |
| Abstract mentions code availability | **7** (2.6%) |
| `available` | 6 |
| `promised` | 1 |
| `data_only` | 0 |

### Repositories for the 6 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 2 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| Repository found in the paper's PDF (arXiv or IEEE) | 3 |
| Repository found by the GitHub search (not given by the paper) | 0 |
| No repository URL | 0 |
| **Cloned** | **6** (410 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (6 cloned repositories of `available` papers)

- **Docker in the README:** 1 (`hku-mars__FAST_LIO`). Own Docker files that the README doesn't mention: `gogojjh__M-LOAM`.
- **ROS (`readme_ros`):** `no` 4, `yes` 2.
- **pixi:** none.

### Repositories of the 1 `promised` paper

Kept out of the tables above, which cover `available` papers only. It has a repository link, cloned (the table below gives the Docker and ROS use).

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| Active Exploitation of Redundancies in Reconfigurable Multirobot … | available | `rock-knowledge-reasoning/knowledge-reasoning-moreorg` | abstract | no | no |
| FAST-LIO2: Fast Direct LiDAR-Inertial Odometry | available | `hku-mars/FAST_LIO` | PDF | README | yes (ROS 1) |
| Handling Concurrency in Behavior Trees | available | `miccol/TRO2021-code` | PDF | no | no |
| Learn Fast, Segment Well: Fast Object Segmentation Learning on the … | available | `hsp-iit/online-detection` | abstract | no | no |
| Robust Odometry and Mapping for Multi-LiDAR Systems With Online … | available | `gogojjh/M-LOAM` | project website | files | yes (ROS 1) |
| Scan Context++: Structural Place Recognition Robust to Rotation and … | available | `gisbi-kim/scancontext` | PDF | no | no |
| LiCaS3: A Simple LiDAR–Camera Self-Supervised Synchronization Method | promised | `KleinYuan/LiCaS3` | abstract | README | no |

## Repositories found in PDFs, by GitHub search and on project pages (2026-12-06)

T-RO abstracts almost never contain a link (21 of the 2,603 in 2015–2026 name a code host), so for
the papers without one the arXiv versions (downloaded by `pipeline/find_arxiv.py`) and the IEEE PDFs
(downloaded by hand) were scanned (`pipeline/scan_pdfs.py`), and GitHub was searched by title
(`pipeline/find_github.py`). This was done on 2026-12-06, when T-RO was added, so the tables above
include these links. Every pick was checked by hand (`pdf_links.csv`), and every Docker and ROS
match of the clones reviewed (overrides in `curation.py`). Links from the GitHub search
(`search_links.csv`) are **not given by the paper**: the repository gives the paper's title and is
tied to an author, or was found by hand (the note in `search_links.csv` says how); they are counted
apart from the authors' own links. Papers with code status `page_code` say nothing about code in
their abstract but link a project page that links the paper's own repository (`page_code.csv`).

| | Papers |
|---|---|
| `available` papers with a link from a PDF | 3 (arXiv 3, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 0 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 6 of 6 |
| … cloned and inspected | 6 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 6 |
| … that need ROS (README) | 2 of 6 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| FAST-LIO2: Fast Direct LiDAR-Inertial Odometry | available | `hku-mars/FAST_LIO` | arXiv (scan) | cloned |
| Handling Concurrency in Behavior Trees | available | `miccol/TRO2021-code` | arXiv (by hand) | cloned |
| Scan Context++: Structural Place Recognition Robust to … | available | `gisbi-kim/scancontext` | arXiv (scan) | cloned |

## Files

| File | Content |
|---|---|
| `export_TRO_2022.csv` | The 2022 papers of the IEEE Xplore exports (input) |
| `TRO_2022_code_available.csv` | The 7 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `websites/` | The fetched project pages, reused on reruns |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `pdfs/` | The scanned IEEE PDFs (IEEE's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (410 MB; on `/data`, not meant to be committed) |
