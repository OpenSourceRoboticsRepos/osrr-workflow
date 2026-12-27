# Shared pipeline: papers with available source code

These scripts find the papers of a robotics conference or journal whose abstract says the source code is
available, locate and clone each repository, and check whether it uses Docker, ROS or pixi.
They are shared by every venue folder (ICRA, IROS, T-RO and RAM 2015–2026, RA-L 2016–2026; e.g.
`ICRA/2025`, `RAL/2022`, `TRO/2023`, `RAM/2024`). The method and every column are described in full in `../ICRA/2025/README.md`;
each folder's README has that conference's corrections and results.

## Running

Run each step from a conference folder, in this order:

```bash
cd ICRA/2025                                   # any conference folder
python3 ../../pipeline/filter_code_available.py   # 1.  filter the abstracts
python3 ../../pipeline/add_page_code.py           # 1b. papers whose abstract only links a project page that links the code (page_code.csv)
python3 ../../pipeline/add_paper_code.py          # 1c. papers whose code link is known from an earlier study (paper_code.csv)
python3 ../../pipeline/add_fulltext_code.py       # 1d. papers whose full text links the code (fulltext_code.csv; RA-L 2023-2026, ICRA 2017, ICRA and IROS 2026)
python3 ../../pipeline/find_repos_on_websites.py  # 2.  look for repositories on the project websites
python3 ../../pipeline/add_pdf_links.py           # 2b. links found in the papers' PDFs (pdf_links.csv, if any)
python3 ../../pipeline/add_search_links.py        # 2c. repositories found by searching GitHub (search_links.csv, from find_github.py)
python3 ../../pipeline/list_repos.py              # 3a. write repos/urls.txt
../../pipeline/clone.sh                           # 3b. clone the repositories (NEW_CLONES=0: only check new ones, not_cloned)
python3 ../../pipeline/add_clone_status.py        # 4.  record which repositories were cloned
python3 ../../pipeline/check_docker.py            # 5.  Docker usage
python3 ../../pipeline/check_ros.py               # 6.  ROS usage
python3 ../../pipeline/check_pixi.py              # 7.  pixi usage
python3 ../../pipeline/add_forks.py               # 8.  fork_url: the copy in OpenSourceRoboticsRepos (../../forks.tsv)
```

- A conference folder holds the IEEE Xplore exports (`export*.csv`) and a `curation.py`.
  The output file is named after the folder: `ICRA/2025` → `ICRA_2025_code_available.csv`.
- Each step adds columns to that CSV. Step 1 rewrites it from scratch, so the later steps
  must be run again after it. Every step can be rerun on its own.
- Step 2 fetches the project websites, so its result can change as pages change.
- Step 3b skips repositories that are already cloned. Check new URLs with `git ls-remote`
  before cloning, and add corrections to `URL_FIX`.

Requirements: Python 3 with `pandas`, `requests` and `beautifulsoup4`; `git`.

After all folders are done, `python3 pipeline/summarize.py` (run from the top-level folder)
prints the combined table of every folder (repository columns for `available` papers only),
plus tables for the repositories of `promised` and `page_code` papers and (since 2026-12-06) for the Docker
replications in `../inbox/replications.csv`; it goes into `../summary_2015_2026.md`, whose
last section lists the known problems in these rules. `python3 pipeline/plot_summary.py` (also from the
top-level folder) draws the chart at the top of its Results, `../summary_2015_2026_chart_found.svg`: the share of
each year's papers whose code repository was found by any route (every code status), one line per venue;
rerun it with `summarize.py`. Since 2026-12-14 this replaces the chart of papers whose abstract mentions code
(`../summary_2015_2026_chart.svg`, `--abstract`), which is deprecated: it leaves out the papers whose code is
linked only in the full text.
`python3 pipeline/export_all.py database/code_available_2015_2026.csv` (also from the
top-level folder) joins every folder's CSV into one, with `venue`, `year` and `code_status`
as the first columns; it feeds the paper browser in `../database/` (see its CLAUDE.md).

**Links from the papers' PDFs.** For `available` and (since 2026-12-01) `promised` papers whose
abstract and website give no link,
`python3 pipeline/scan_pdfs.py` (from the top level) reads the PDFs saved in `../inbox/` (the list
of papers to download is `../inbox/wanted.csv`; see `../inbox/README.md`). It matches each PDF to
its paper (arnumber in the file name, DOI, or title), takes the repository links from the text
before the References section, picks the one next to a code word (a repository named after a word
of the title counts most), and writes `<CONF>/<YEAR>/pdf_links.csv`, which step 2b reads
(`code_url_source` = `pdf`). The PDFs move to `<CONF>/<YEAR>/pdfs/` and stay local. Check every
pick it prints; fix one by editing `pdf_links.csv`. `--run` also runs steps 2b-8 in the changed
folders and regenerates the database.

## `curation.py`: hand-reviewed corrections

Each conference folder keeps its own hand-reviewed lists. A missing name means an empty list.

| Name | Used by | Content |
|---|---|---|
| `OPEN_SOURCE_OWN` | step 1 | Regexes for sentences that declare the paper's own system open-source |
| `EXCLUDE_SUBSTR` | step 1 | Substrings of matched sentences that don't release the paper's code |
| `ADD_BY_HAND` | step 1 | DOI → note: papers whose code release is stated only in the PDF (since 2026-12-06; RAM's R-articles), kept as `available` with the evidence "Added by hand: …" |
| `WEBSITE_FIX` | step 2 | Typo'd or moved project-website URL → corrected URL |
| `URL_FIX` | steps 3a, 4 | Garbled repository URL → corrected URL (verified with `git ls-remote`) |
| `DOCKER_MANUAL` | step 5 | Repo folder (`owner__repo`) → `readme_docker` |
| `ROS_MANUAL` | step 6 | Repo folder → `readme_ros` |
| `ROS_VERSION` | step 6 | Repo folder → `ros_version`, where the README's wording misleads the match |

## Generic rules

The rules below apply to every conference. They merge the rules that grew separately
during the first four reviews (November 2026) and were revised on 2026-11-27 (see the end of
this section).

- **Repository hosts (steps 1, 2):** github.com, any `*gitlab.*` server (including hosts
  with a hyphen, such as `gricad-gitlab.univ-grenoble-alpes.fr`), gitee.com,
  `cau-git.rz.uni-kiel.de`, `collaborating.tuhh.de`, `gitsvn-nt.oru.se`,
  `git-amd.tuebingen.mpg.de`, `rgit.acin.tuwien.ac.at`, bitbucket.org, codeberg.org and
  sourceforge.net (step 2 also accepts huggingface.co). En dashes inside URLs (from PDF
  extraction) are read as hyphens.
- **Availability (step 1):** a sentence pairs a code word (*code, codebase, software,
  implementation*) with an availability word (*available, released, open-source, public,
  provided, can be found, …*, a URL such as "Code: https://…", or the frequent typo
  *avaliable*).
- **Future tense (step 1):** *will*, *soon*, *upon acceptance*, *in the future*, *to be
  released*, *intend to*, *plan to* → `promised`.
- **`data_only` (step 1):** a repository link whose sentence names data, datasets or design
  files but none of *code, software, implementation, open-source, simulation, tool,
  framework*, and doesn't say "we provide/release the … system".
- **Website URLs (step 2):** the first website URL of the abstract that isn't a video link
  (YouTube, Vimeo, Bilibili), with country domains (`.re.kr`, `.edu.hk`, `.ac.at`, `.fi`,
  `.ca`, …) and newer ones (`.app`, `.info`, …), in lower case only (so a sentence break such
  as "436.Compared" isn't a website); a space after `sites.google.com/` is removed.
- **Ignored website links (step 2):** links inside HTML comments (pages often keep a
  commented-out "Code" button, or a template's link to another paper's repository);
  template credits and themes (Nerfies, Academic-project-page-template, Bulma, Jekyll,
  al-folio, any `*-theme`/`*_theme` repository, `google/safevalues`, `awesome-*`);
  `*.github.io` website repositories; Hugging Face datasets; and common dependencies (SAM,
  SAM 2, DINOv2, IsaacGymEnvs, ManiSkill-Learn, `whatwg/*`).
- **Choosing the repository on a website (step 2):** links labelled as code (*Code*, *GitHub*,
  *Source*) come first. Among them, and among the rest, the repository named after the
  project wins: each word (4+ letters) of the repository name found in the website URL counts
  2, found in the paper title 1, and a link whose text is the repository's name 1 more. A
  "source code" footer link from `owner.github.io/proj` to `github.com/owner/proj` (the
  website's own source, as in the Nerfies template) is skipped. Ties keep the page order.
- **Saved pages (step 2):** every fetched page is kept in `websites/` (gzipped JSON, one file
  per URL), so a rerun gives the same result offline; `--refresh` fetches them again. A page
  that can't be fetched keeps the candidates of the previous `website_repos.csv`.
- **Invalid URLs (step 3a):** a URL without an owner/repo path (an organization link) is not
  cloned and is recorded as `invalid_url`. A `URL_FIX` to `''` removes a wrong URL.
- **Repository root (step 3a, `common.repo_root`):** `https://host/owner/repo`, the rest of the
  URL cut off. On a GitLab server the path is kept up to GitLab's route words (`-`, `tree`,
  `blob`, …), since a project can sit in subgroups (since 2026-12-06; it changed only
  `gitlab.kuleuven.be/robotgenskill/public_code/invariants_mat` in TRO 2023). The clone folder
  is named after the last two parts of the path (`public_code__invariants_mat`).
- **What is cloned (step 3a):** the repositories of `available` and `promised` papers (the
  latter since 2026-11-30). Those of `data_only` papers are not cloned, since they are often
  datasets of many GB; step 4 records them as `not_attempted`.
- **Cloning (step 3b):** 6 in parallel; failures other than "repository not found" (dropped
  connections on large repositories, timeouts) are retried 2 at a time, then as a partial
  clone (`--filter=blob:limit=1m --sparse`: top-level files only, no files over 1 MB), logged
  as `partial`. `clone_log.tsv` is written at the end from the folders on disk. Folders that
  drop out of `urls.txt` (a corrected URL) are not deleted; remove them by hand.
- **Docker (step 5):** a container file counts as the repository's own (`own_docker`) at the
  root or in a top-level folder whose name contains `docker` (`docker/`, `seq_docker/`),
  `.devcontainer/` or `.github/`.
- **Only the clone's own files are read (steps 5–7, since 2026-12-07):** files git does not track
  and submodule folders are skipped (`common.walk_files`). The separate Replication project writes a
  `Dockerfile`, `docker/` and `CLAUDE.md` into the clones it runs and initializes submodules, which
  `clone.sh` never fetches; without this rule a rerun counted 285 repositories as having their own
  Docker files. `summarize.py` skips them too when it looks for code files.
- **ROS (step 6):** `catkin` also matches `catkin_make` and `catkin_tools` but not
  `catkin_pkg`; "ROS 2" must be on one line, so a "ROS" heading followed by a numbered list
  item doesn't count as ROS 2; negated mentions ("without ROS", "do not need … ROS",
  "ROS-free", "Non-ROS", "does not support … ROS") are ignored; the README is URL-decoded,
  so badges such as `ROS%202-Humble` count.

Merging the rules changed the results of one conference only, ICRA 2025: two project pages
keep their "Code" link inside an HTML comment, so `robot-learning-freiburg/CURB-SG` (another
paper's repository, left in the Panoptic-Depth Forecasting page template) and the unreleased
`PseudoTouch` repository are no longer counted.

**Revision of 2026-11-27.** The list of problems in `../summary_2015_2026.md` led to the
changes above in "plan to", URLs as availability words, *avaliable*, en dashes, the
`data_only` system clause, the three institutional hosts, website domains, themes, the
repository choice, saved pages, clone retries, `own_docker` and the ROS negations. All 35
folders were rerun and every column compared with a backup taken before. The changes:
6 papers became `promised`; 11 new papers match (availability stated with a URL; 5 of them
have a cloned repository); 1 `data_only` paper became `available` and was cloned
(`stroll_bearnav`); 11 other papers gained a repository URL (new hosts, website domains or
picks; 9 cloned, 2 on servers that can't be cloned) and 5 picks changed to a better
repository; 2 repositories gained `own_docker`. Twelve `URL_FIX`/`WEBSITE_FIX` entries and
two `OPEN_SOURCE_OWN` patterns were no longer needed and were removed. No Docker or ROS
classification of an existing repository changed: every negation the new ROS rule catches
was already set by hand. Branch or subfolder links (`/tree/<branch>`)
and organization-only links are still not handled; see the summary.

**Revision of 2026-11-30.** The repositories of `promised` papers are now cloned and checked
as well, to see which promises were kept; `data_only` repositories are still not cloned.
Steps 3a–7 were rerun in all 35 folders (steps 1–2 were not, so the papers and their URLs
did not change) and every column was compared with a backup. Only the 204 `promised` papers
with a URL changed: 189 were cloned, 14 repositories don't exist and 1 link is an
organization. Four garbled URLs were found while checking the failures and added to
`URL_FIX` (three `promised` papers and one `available` one, ICRA 2025's `arc-l/rvg`, which is
the only change to the `available` results). The new Docker and ROS matches were reviewed by
hand (2 `DOCKER_MANUAL` and 10 `ROS_MANUAL` entries). The repository columns of `promised`
papers are reported separately (`summarize.py`'s last table, and a section in each folder's
README), so the `available` tables stay comparable with earlier runs.

**Copies in OpenSourceRoboticsRepos (2026-11-30 to 2026-12-01).** Every cloned repository of
an `available` paper was copied into the GitHub organization
[OpenSourceRoboticsRepos](https://github.com/OpenSourceRoboticsRepos) as `<owner>__<repo>`,
so the code stays reachable if the original is deleted. GitHub repositories were forked
(2,927 on 2026-12-04); the ones GitHub can't fork (other hosts, and `nikolaradulov/slamfuse`, which is in the
same fork network as `pamela-project/slambench`) were copied with all branches and tags (12
mirrors, openly licensed ones only). The copies are not kept in sync with the originals.
Not copied: 5 empty GitHub repositories (`spider-tronix/RepAr-Net`,
`coconut-zs/Fvidar-DopplerFormer`, `zhenqi72/DREAM`, and from the GitHub search
`ShaneTransue/generative_deformation` and `CDF-Glove/CDF-Glove`), which GitHub refuses to fork, and 6
repositories on other hosts with no open license. One name longer than GitHub's 100-character
limit was cut (`DafaRen__Learning_Bifunctional_…_Goal-oriente`). `promised` and `data_only`
repositories were not copied. `../forks.tsv` (source, fork_url, kind) lists the 2,944 copies (2026-12-04; 3,018 on 2026-12-06, after
the T-RO repositories: 70 forks and 4 mirrors of openly licensed Bitbucket and GitLab projects, the
empty `DLR-RM/PK-ROKED` not copied; 3,039 after the RAM repositories: 20 forks and the mirror of the
MIT-licensed RWTH GitLab project `quanser-vision/furuta-pixel-to-torque-control`; 3,146 on 2026-12-07, after
107 forks of the repositories found in the IEEE PDFs; 3,151 after mirroring the openly licensed
ones on other hosts, `frostlab/actag` (BSD-2), `hbpneurorobotics/splishsplash` (MIT),
`srrg-software/srrg_hbst` (BSD) and `ics/crs` (BSD-2), and copying, as kind `snapshot`, the MIT
`rbo-lab/rbo-apc-object-segmentation`, whose host gitlab.tubit.tu-berlin.de no longer exists: one
commit with the files of the local shallow clone (author, date and message kept), without four
generated data caches over GitHub's 100 MB file limit. Not copied, for want of an open licence:
`jgrogers/subt_reference_datasets`, `altairLab/unityflexml`, `fgi_nls/public/hd-map` and
`gferrer/eigen-factors-iros2019`; 3,154 after 3 forks from the last IEEE PDF batch; 3,693 on 2026-12-13,
after 514 forks and 2 mirrors (`tum-cps/mpr`, GPL-3, and `robots/dijit-pub`, MIT) of the RA-L
`fulltext_code` repositories; not copied from those: the empty `stateofyuta-y-cl/NODA` and
`stateofyuta-y-cl/CGL`, `callar/limodyn` and `amarino/multi-robot-cluster-assignment` (no licence),
and `joro3001/multidimensionalplots` (BSD, but a 121 MB file exceeds GitHub's limit; its empty
repository in the organization says so); 3,699 after 5 forks and the mirror of `castacks/kite_optimizer`
(BSD) for the ICRA 2017 `fulltext_code` papers, not `sanjiban/matlab_learning_info_gain` (Microsoft
Research licence, non-commercial); 3,728 after recording 29 forks that the Replication project had made
for `promised` papers' repositories (checked: each is a fork of the paper's repository; step 8 fills
their `fork_url`). Not recorded: its three mirrors of `jgrogers/subt_reference_datasets`,
`gferrer/eigen-factors-iros2019` and `altairLab/unityflexml`, which have no open licence); 3,874 on 2026-12-14 after 144 forks for the ICRA and IROS 2026 `fulltext_code` papers and 2 for `available` ones (`iamsalvatore/room`, published after the first clone, and `MLDXY/VLA-long-tail`, found on a project page), then 3,894 after 20 forks for the 22 ICRA 2026 papers whose IEEE PDF links the code, and 3,897 after 3 more forks made by the Replication project for `promised` papers;
it was made from the organization's repository list, matching each name to its source, and
step 8 (`add_forks.py`) fills `fork_url` from it for 3,199 papers (2026-12-07; 3,780 on 2026-12-13; 3,949 on 2026-12-14). Repositories added later (for example from the
papers' PDFs) are forked the same way, one at a time, and added to `../forks.tsv`. The scripts and logs are
in `../../OSRR_fork_work/` (`run_forks.py`, `fork_log.tsv`); GitHub's limit on new
repositories (about one every 12 seconds, with long pauses after bursts) made the run take
about a day. To copy a new repository later, fork it with
`gh api -X POST repos/<owner>/<repo>/forks -f organization=OpenSourceRoboticsRepos -f name=<owner>__<repo>`,
add a row to `../forks.tsv` and rerun step 8.

**Revision of 2026-12-01.** `scan_pdfs.py` and step 2b (`add_pdf_links.py`) now take `promised`
papers as well as `available` ones, so a link in a promised paper's PDF shows whether the code
was released; its repository is cloned and reported with the other `promised` repositories, and
it is not forked. Before, those PDFs were left unmatched in `../inbox/`. `wanted.csv` gained a
`code_status` column. At first only RA-L 2023 and 2024 changed (4 `promised` papers gained a
repository: AutoTrans, ST2, RoDyn-SLAM, Star-Searcher); by the end of the day 14 `promised`
RA-L papers had one from their PDF; 11 of them hold code (`SLOT-MPC`, `CENav` and `SAOG` do not
yet).

**arXiv versions and hyperlinks (2026-12-01).** `find_arxiv.py` looks up every paper of
`../inbox/wanted.csv` on arXiv by title (accepted only if the title matches and an author's
surname is among the arXiv authors) and downloads the latest arXiv PDF to `../inbox/arxiv/`
(`<arnumber>_arXiv_<id>.pdf`; matches and any repository link in the arXiv abstract or comments in
`arxiv_matches.csv`). It waits 3 s between requests, as arXiv asks, and resumes where it stopped.
`scan_pdfs.py --inbox inbox/arxiv` scans them like the IEEE PDFs; the row's `matched_by` says
`arXiv <id>` and the PDF is filed as `pdfs/<arnumber>_arXiv.pdf`. The arXiv version can differ from
the published one (authors often add the code link after acceptance), so such a link is the
authors' own statement, not the IEEE text; `code_url_source` is still `pdf`.
`scan_pdfs.py` now also reads the PDF's link annotations (`pdfinfo -url`): many papers, arXiv
versions especially, give their code only as a hyperlink ("available here", "[Code]"). A link
found only that way has no sentence to score, so it scores by its name (named after the paper +2,
a title word +1, the author's account +1, first page +1, +1 base, and +1 if it is the only
repository the PDF names); a pick still needs 3 and a clear lead. On the first 93 arXiv PDFs,
reviewed by hand, this raised the scan's agreement with the final decisions from 69 to 73 and
added no wrong pick; the remaining errors are text picks of a related repository (a baseline, the
simulator used, the authors' earlier library) or a URL cut at a line break, so every pick is still
checked by hand.

**No new clones (2026-12-01).** Some repositories hold gigabytes of data (one found through an
arXiv PDF is 9.4 GB), so cloning stopped: `clone.sh` keeps the clones already made and only checks
new repositories with `git ls-remote`, logged `not_cloned` (it exists) or `failed` (step 4 makes
these `not_cloned` and `not_found`). Their Docker, ROS and pixi columns stay empty; `summarize.py`
and the folder tables count cloned repositories only. `NEW_CLONES=1 ../../pipeline/clone.sh`
clones them as before. The repositories are still copied to OpenSourceRoboticsRepos:
`python3 pipeline/fork_new.py` (from the top level) forks every `available` paper's GitHub
repository that exists and has no copy yet, adds it to `../forks.tsv` and lists the ones on other
hosts (mirrored by hand when openly licensed); step 8 then fills `fork_url` for cloned and
`not_cloned` rows alike. `python3 pipeline/readme_pdf_section.py` writes each folder README's
section "Links found in arXiv versions and PDFs": the folder's updated totals and every link found
in a PDF, with where and how it was found and its status. An arXiv PDF of a paper whose earlier
(IEEE PDF) scan found no link replaces that row of `pdf_links.csv`.

**GitHub search (2026-12-01).** For the papers still in `../inbox/wanted.csv`, `find_github.py`
(from the top level; resumable, ~30 searches a minute) searches GitHub's repositories by the
title's distinctive words, and, for a title that starts with a system name ("RoboSherlock: …"),
by that name. A repository is a candidate (`match`) only if its README or description gives the
paper's title (a line at least 90% similar) and it is tied to an author (a surname is the owner's
account or appears in the README, or the owner and the repository are both named after the
system); lists of papers are left out. Results, with near misses (`title_only`, `weak`), go to
`../inbox/github_search.csv`. Every candidate was checked by hand: of the 681 papers searched, 240
were `match` and 206 of them kept (the rest: paper lists, courses, namesakes, another paper's or
another group's code, reimplementations), plus 30 `title_only` hits that are clearly the authors'
own repository with no author name in the README; the kept ones are in each folder's
`search_links.csv`, read by step 2c (`add_search_links.py`). These links are **not given by the
paper**, so they get their own source, `code_url_source = github_search`, and are counted apart
from the authors' own links in the summary, the folder READMEs and the browser. Like all links
since 2026-12-01 they are linked and forked, not cloned.

**GitHub search as a recurring step (2026-12-20).** Repositories often appear after a paper is
published, above all for `promised` papers, so the search is run again on the whole of
`../inbox/wanted.csv`, not only on papers never searched:

```bash
python3 pipeline/find_github.py --out inbox/github_search_<date>.csv   # all papers still without a link
```

Only candidates that are new compared with the earlier runs are checked by hand: a `match` or
`title_only` whose repository is not in `github_search_accepted.csv` and was not rejected before.
Rejections are recorded in `../inbox/github_search_rejected.csv` (repo, date, reason) so later runs
skip them. First rerun, 2026-12-20: of 323 papers, 29 `match` and 34 `title_only`; 4 were new and
all 4 were rejected (a co-author's profile page, a 2021 namesake, a spam repository, and another
paper with the same system name), so no link was added.
Second rerun, 2026-12-27: 29 `match` and 34 `title_only` again; 1 was new and was rejected (a C#
namesake of TriggerSync), so no link was added.
Kept ones are appended to `../inbox/github_search_accepted.csv` and to the folder's
`search_links.csv`; then `python3 pipeline/scan_pdfs.py --run` reruns steps 2b-8 in the changed
folders and regenerates the database. Run it about once a week, and after `wanted.csv` changes.

**Public copy (2026-12-02).** `build_public_repo.py` copies the workspace to `../../OSRR_workflow`,
published as https://github.com/OpenSourceRoboticsRepos/osrr-workflow (landing page:
`PUBLIC_README.md`). It leaves out copyrighted and third-party material: the IEEE Xplore exports and
the abstracts (the folder and database CSVs are copied without their `Abstract` column, and the
browser gets the abstract-free `papers.json`), the papers' PDFs, IEEE's and arXiv's, the saved
project web pages and the clones. Rebuild it, then commit and push in that folder, after changes. Its licences (MIT for the code, CC BY 4.0 for the data and documentation) and `CITATION.cff` come from `PUBLIC_LICENSE`, `PUBLIC_LICENSE-DATA.md` and `PUBLIC_CITATION.cff` here. Version 1.0.0 (2026-12-07, tag `v1.0.0`) is archived on Zenodo: DOI 10.5281/zenodo.24945691 (this version) and 10.5281/zenodo.24945690 (all versions, always the latest).

**Clones on /data, cloning resumed (2026-12-02).** The clones moved to `/data/ecervera/OSRR`, a
mirror of this workspace on a larger disk; each `<CONF>/<YEAR>/repos` is now a symlink there, so the
pipeline runs from here as before. Cloning is the default again (`NEW_CLONES=0` keeps the
check-only mode). The 513 repositories that had been only linked (`not_cloned`: 277 from PDFs,
236 from the GitHub search) were cloned and steps 4-8 rerun; no other row changed. Their Docker
and ROS matches were reviewed by hand like all earlier ones: 57 overrides in the folders'
`curation.py` (7 Docker, 40 ROS, 10 ROS versions), marked "reviewed 2026-12-02". The recurring
cases: Docker only in a changelog or a to-do item (`no`, `planned`); catkin or colcon used only as
a build tool (`no`); ROS through a separate wrapper repository or an optional node (`optional`);
ROS only to read rosbags of a dataset (`data`); a README that names both ROS versions while the
repository is one of them (version set by hand). All clones together take 282 GB.

**Code only on the project page (2026-12-02).** IROS 2026 had fewer papers with code than expected:
its abstracts link a code repository half as often as IROS 2025's (123 against 251) and a
`github.io` project page alone almost twice as often (180 against 129), and a paper whose
abstract says nothing about code was never selected. `find_page_code.py` (run in each folder after
step 1) takes the papers step 1 left out whose abstract links a web page, fetches the page (cached
in `websites/`, like step 2) and picks the paper's own repository with step 2's rules; the result
is `page_code_candidates.csv`. Every pick was checked by hand: 587 papers in all folders had a
repository on their page; 548 were kept and 39 rejected (page templates, other people's libraries
or datasets, another project of the same authors), all listed with the reason in each folder's
`page_code.csv`. Step 1b (`add_page_code.py`) adds the kept ones to the folder CSV, after step 1,
with code status **`page_code`** and link source **`project_page`**; their repositories are cloned,
inspected and forked like the others. They are counted apart: `summarize.py` leaves them out of
the venue tables ("Code mentioned" and the repository columns) and gives them their own last table.
While adding them, step 2 was found to relabel step 2c's links (`github_search`) as `abstract`
when rerun; it now undoes them like its own and step 2b's, and 2c restores them. Step 2 was not
rerun for this batch: it refetches project pages that are not in its cache, and two of them have
changed since their picks were checked (a rerun with `--refresh` would need a new review).

**RAM added (2026-12-06).** The *IEEE Robotics & Automation Magazine* (folder `RAM`, 12 years) was
added like T-RO (see `../RAM/README.md`). Two changes to `filter_code_available.py` (step 1), neither
of which changes any other folder: a folder where no abstract matches now gets an empty CSV with the
usual columns instead of an error (RAM 2016, 2020, 2023), and the new `curation.py` key
`ADD_BY_HAND` adds papers by DOI whose code release is stated only in the PDF, used for RAM's four
R-articles (reproducible articles, each checked in its IEEE PDF). RAM was also added to the venue
lists of `make_wanted_pdfs.py`, `readme_pdf_section.py`, `build_public_repo.py` (which leaves out
`RAM/not_RAM_rows.csv` and `RAM/front_matter_rows.csv`) and the paper browser.

**Code known from an earlier study (2026-12-08).** E. Cervera, "Try to Start It! The Challenge of
Reusing Code in Robotics Research" (IEEE RA-L 4(1), 2019), listed the repositories of ICRA 2017
papers, 24 of which this survey had missed because their abstracts say nothing about code: 19 ICRA
2017 papers and 5 RA-L 2017 papers presented at ICRA 2017. The private Replication project added
them to its queue and cloned their repositories into `ICRA/2017/repos` and `RAL/2017/repos`.
Here the new step 1c (`add_paper_code.py`) reads each folder's `paper_code.csv` (DOI, link, the
study's reference number) and adds those papers with code status **`paper_code`** and link source
**`earlier_study`**; one RA-L paper whose abstract already said its code was available but gave no
link (`10.1109/LRA.2016.2645124`) keeps its status and gets the study's link. Like `page_code`,
`paper_code` papers are cloned, inspected and forked, are left out of the venue tables and the
chart, and have their own table in `summarize.py`. Step 2 keeps the `earlier_study` source when
rerun. For the ICRA 2017 paper `10.1109/ICRA.2017.7989321`, whose PDF names three repositories, the
link in `pdf_links.csv` was changed from `EmaroLab/HMPy` to `EmaroLab/smartwatches_apps`, the one
the study used (the author's choice). The clone log lines written by the Replication project
(`cloned`) were changed to the value `clone.sh` writes (`ok`).

**Code links in the full text, RA-L 2023–2026 (2026-12-13).** Since 2023 IEEE removes the whole
sentence about code, not only the link, from RA-L abstracts: of the 6,207 RA-L papers of 2023–2026,
only a handful of IEEE abstracts still mention code. Instead of downloading the IEEE PDFs in bulk
(not allowed by the IEEE licence), `find_arxiv.py` (new options `--input` and `--out`) found the
arXiv versions of 2,260 of them (36%), kept outside this folder in `inbox/arxiv_ral/` (see
`../inbox/README.md`). Their links were extracted with `scan_pdfs.py`'s functions and the same pick
rule (score of 3 or more and a clear lead), truncated links completed from the PDF's hyperlinks or
the owner's repository list, and every new pick checked by hand: 541 accepted, 28 rejected
(datasets, videos, third-party tools, wrong links, a placeholder). The new step 1d
(`add_fulltext_code.py`) reads each folder's `fulltext_code.csv` (DOI, link, note) and adds those
papers with code status **`fulltext_code`** and link source **`arxiv_fulltext`**; papers already in
the folder keep their row. Like `page_code` and `paper_code`, they are cloned, inspected and forked,
left out of the venue tables and the chart, and have their own table in `summarize.py`. Step 2 keeps
the `arxiv_fulltext` source when rerun. Steps 2–3a were rerun in the four folders; the rows already
there did not change. The new Docker and ROS README matches were reviewed by hand as before
(`DOCKER_MANUAL`, `ROS_MANUAL`, `ROS_VERSION` in each folder's `curation.py`).

**IEEE Xplore full-text search, ICRA 2017 (2026-12-13).** IEEE Xplore's advanced search can look in
"Full Text & Metadata". A search for "github" limited to ICRA 2017, exported by hand
(`../inbox/ieee_fulltext/`), returned 48 papers: 25 already in the folder and 23 new. Their links were
read in the arXiv versions (8 found) and in the 15 IEEE PDFs downloaded by hand; 8 papers link their
own code and were added to `ICRA/2017/fulltext_code.csv`, which now has an optional `source` column:
step 1d writes it as the link source (`ieee_fulltext` for a link read in the IEEE PDF; empty means
`arxiv_fulltext`), and step 2 keeps both sources when rerun. The list with every hit and the
decision is `../inbox/ieee_fulltext/ICRA_2017_github_hits.csv`.

**Code links in the full text, ICRA and IROS 2026 (2026-12-14).** The arXiv versions of all 3,452
ICRA and IROS 2026 papers were looked up (2,068 found) and scanned like RA-L's
(`../inbox/arxiv_conf2026/`); of the 146 picks among papers not yet in the folders, 135 link their own
code (11 rejected: datasets, a video-only repository, others' code). The same IEEE Xplore full-text
search for "github", limited to each conference, returned 150 ICRA and 141 IROS 2026 papers not in the
folders; the 41 IROS and 36 ICRA ones without an arXiv version were read in their IEEE PDFs (16 and 22
added, source `ieee_fulltext`). 96 ICRA and 77 IROS 2026 papers were added (`fulltext_code.csv`), 165 of
their repositories cloned, 164 forked (not the empty `YangDL-BEIHANG/EventFrameFlow`), 8 not found (not
yet published).
