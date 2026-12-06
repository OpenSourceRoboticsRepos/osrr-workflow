# RAM 2017: papers with available source code

This folder finds the articles of the *IEEE Robotics & Automation Magazine* (RAM) published in 2017
whose abstract says that the source code is available. It then locates and clones each
repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full, and `../README.md` what is common to the RAM folders.
This README covers what is specific to RAM 2017: the hand-reviewed corrections and the results.

The input is `export_RAM_2017.csv`: the 141 articles with publication year 2017 in the two IEEE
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

Each step adds columns to `RAM_2017_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

## Hand-reviewed corrections (2026-12-06)

All keyword matches, all open-source and "publicly available" mentions in the other abstracts,
all website picks, every link from a PDF or the GitHub search, and every Docker and ROS keyword
result of the clones were reviewed by hand. The generic rules (`../../pipeline/README.md`) were
applied unchanged.

- **Removed (`EXCLUDE_SUBSTR`, 5):** the special issue on open-source hardware matched only
  because it contrasts hardware with software: Thymio ("differentiate open-source hardware from
  open-source software"), the Soft Robotics Toolkit (a website of design files and tutorials),
  WoodenHaptics (hardware blueprints), and the two guest editorials ("The Surgical Robot
  Challenge", "Open-Source and Widely Disseminated Robot Hardware").
- **Not added:** the Yale OpenHand, BigANT (PARF) and do-it-yourself social robot articles release
  hardware designs, not code; the STRANDS article links only the project's website.

## Results (2026-12-06)

### Code availability

| | Papers |
|---|---|
| Articles in the export | 141 |
| Abstract mentions code availability, or added by hand | **0** (0.0%) |
| `available` | 0 |
| `promised` | 0 |
| `data_only` | 0 |

## Files

| File | Content |
|---|---|
| `export_RAM_2017.csv` | The 2017 articles of the IEEE Xplore exports (input) |
| `RAM_2017_code_available.csv` | The 0 papers, with all the columns described in the ICRA 2025 README |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `page_code_candidates.csv` | Unselected papers whose abstract links a web page, and any repository on it (none kept) |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
