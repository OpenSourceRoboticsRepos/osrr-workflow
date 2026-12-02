# RAL 2016: papers with available source code

This folder finds the papers of the journal *IEEE Robotics and Automation Letters (RA-L)*,
2016 volume, whose abstract says that the source code is available. It then locates and
clones each repository, and checks whether the repository uses Docker, ROS or pixi.

It runs the shared pipeline (`../../pipeline/`); the ICRA 2025 README (`../../ICRA/2025/README.md`)
describes each step and column in full. This README covers what is specific to RA-L 2016:
the hand-reviewed corrections and the results.

The input is the paper metadata exported from IEEE Xplore (`export*.csv`, 2 files,
167 entries, no duplicate DOIs). `../RAL_2016.csv` holds the same exports
concatenated and is not read by the pipeline.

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

Each step adds columns to `RAL_2016_code_available.csv`. Step 1 rewrites that file from
scratch, so the later steps must be run again after it.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

## Rules

The generic rules (repository hosts, ignored website links, future tense, `data_only`, ROS
patterns) are shared by all conferences and journals and listed in `../../pipeline/README.md`.
They were applied unchanged.

## Hand-reviewed corrections

All matches, all open-source and "publicly available" mentions in unmatched abstracts, and
all website picks were reviewed by hand.

- **Removed (`EXCLUDE_SUBSTR`, 2 papers):** "the implementation of theoretical models in
  real distributed systems" and "challenges of hardware implementation", where
  "implementation" doesn't mean released code.
- **Added (`OPEN_SOURCE_OWN`):** none. The unmatched abstracts mention only public datasets.
- **Website picks:** one website (`berkeleyautomation.github.io/caging`), which links the
  project's own repository `BerkeleyAutomation/caging`.
- **Repository URLs:** the one URL was checked with `git ls-remote`.

## Results (November 2026)

### Code availability

| | Papers |
|---|---|
| Papers in the exports | 167 |
| Abstract mentions code availability | **3** (1.8%) |
| `available` | 3 |
| `promised` | 0 |
| `data_only` | 0 |

### Repositories for the 3 `available` papers

| | Papers |
|---|---|
| Repository URL in the abstract | 0 |
| Repository found on the project website (1 of the 1 websites checked) | 1 |
| No repository URL (no link at all, or the website has none) | 2 |
| **Cloned** | **1** (99 MB) |
| Repository not found | 0 |
| Invalid URL | 0 |

Two `available` papers ("A Matlab/C code is made available", "Our implementation is made
available") give no link at all.

### Docker (1 cloned)

`BerkeleyAutomation/caging` has no README at its root, so it is `no_readme` for Docker,
ROS and pixi. It has no Docker files, no ROS packages and no pixi files.

### ROS (1 cloned)

No cloned repository uses or mentions ROS, and none contains a `package.xml`.

### pixi

No repository uses or mentions pixi.

## Files

| File | Content |
|---|---|
| `export*.csv` | IEEE Xplore exports (input) |
| `RAL_2016_code_available.csv` | The 3 papers, with all the columns described in the ICRA 2025 README |
| `website_repos.csv` | Per website: final URL, HTTP status, every repository candidate, the chosen repository |
| `curation.py` | Hand-reviewed corrections read by the shared scripts |
| `repos/urls.txt`, `repos/clone_log.tsv` | Repositories to clone, and the result of each clone |
| `repos/<owner>__<repo>/` | Cloned repositories (99 MB; not meant to be committed) |
