# RAM 2025: papers with available source code

This folder finds the articles of the *IEEE Robotics & Automation Magazine* (RAM) published in 2025
whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the RAM folders.
This README covers what is specific to RAM 2025: the hand-reviewed corrections and the results.

The input is `export_RAM_2025.csv`: the 65 articles with publication year 2025 in the two IEEE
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

Each step adds columns to `RAM_2025_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 6):** OpenSoT ("provide insights into its software design"; the
  abstract does not say the library is released) and five sentences of "One-Click Reproducibility of
  Robotics Software" (open source as a topic; no release of its own code stated).
- **Kept:** HuBotVerse ("For codes ... please check our website"; the Google Sites page links no
  repository, the search found none, and its IEEE PDF names only a third-party ROS package,
  `abhinavjain241/comm_tcp`, and says "the software architecture will be open sourced"), GAFRO ("our library gafro") and EAGERx ("its code is
  available at https://eagerx.readthedocs.io", whose page links `eager-dev/eagerx`). The GitHub
  search found `idiap/gafro`.
- **Docker and ROS (`ROS_MANUAL` 1):** gafro "can be used either standalone or within a catkin
  workspace" → `optional`, as in TRO 2023. EAGERx's README offers Docker as an install option.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Articles in the export | 65 |
| Abstract mentions code availability, or added by hand | **3** (4.6%) |
| `available` | 3 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 3 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (1 of the 2 websites checked) | 1 |
| Repository found in the paper's PDF (arXiv or IEEE) | 0 |
| Repository found by the GitHub search or by hand (not given by the paper) | 1 |
| No repository URL | 1 |
| **Cloned** | **2** (171 MB with the other clones of this folder) |
| Repository not found / invalid URL | 0 / 0 |

### Docker, ROS and pixi (2 cloned repositories of `available` papers)

- **Docker in the README:** 1; Docker files of its own: 2.
- **ROS (`readme_ros`):** `optional` 1, `no` 1.
- **pixi:** none.

### Papers

| Paper | Code | Repository | Link from | Docker | ROS |
|---|---|---|---|---|---|
| Engine Agnostic Graph Environments for Robotics (EAGERx): A Graph-Based Framework for Sim2real Robot Learning | available | `eager-dev/eagerx` | website | yes | no |
| GAFRO: Geometric Algebra for Robotics [Tutorial] | available | `idiap/gafro` | GitHub search / by hand | no (files) | optional (ROS 1) |
| HuBotVerse: Toward Internet of Human and Intelligent Robotic Things With a Digital Twin-Based Mixed Reality Framework | available | — | — |  |  |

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
| `available` papers with a link from a PDF | 0 (arXiv 0, IEEE PDF 0) |
| `available` papers with a link from the GitHub search | 1 |
| `promised` papers with a link from a PDF / the GitHub search | 0 / 0 |
| `page_code` papers (code only on the project page) | 0 (0 cloned) |
| `available` papers with a repository link now (all sources) | 2 of 3 |
| … cloned and inspected | 2 |
| … linked, not cloned | 0 |
| … repository not found | 0 |
| Cloned `available` repositories with Docker in the README | 1 of 2 |
| … that need ROS (README) | 0 of 2 |

| Paper | Code | Repository | Found in | Status |
|---|---|---|---|---|
| GAFRO: Geometric Algebra for Robotics [Tutorial] | available | `idiap/gafro` | GitHub search (checked by hand) | cloned |

## Files

| File | Content |
|---|---|
| `export_RAM_2025.csv` | The 2025 articles of the IEEE Xplore exports (input) |
| `RAM_2025_code_available.csv` | The 3 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `page_code_candidates.csv` | Unselected papers whose abstract links a web page, and any repository on it (none kept) |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `pdf_links.csv` | Links found in the scanned PDFs, with the candidates and the context of each |
| `search_links.csv` | Links found by the GitHub search or by hand, each with a note |
| `pdfs/` | The scanned PDFs (IEEE's and arXiv's files: keep them local) |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (171 MB; on `/data`, not meant to be committed) |
