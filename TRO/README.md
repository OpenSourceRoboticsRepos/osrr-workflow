# T-RO 2015–2026: papers with available source code

The journal *IEEE Transactions on Robotics* (T-RO), 2015–2026, run through the same shared
pipeline (`../pipeline/`) as the ICRA, IROS and RA-L folders. It was added on 2026-12-06. There is
one folder per publication year (`2015/` … `2026/`), and each folder's README gives its
hand-reviewed corrections, its results and every paper with code. The combined tables are in
`../summary_2015_2026.md`.

## Input

- `export*.csv`: three IEEE Xplore exports of T-RO (2026-12-05), 2,623 entries with no duplicate
  DOIs.
- **20 of them are conference papers** that IEEE Xplore indexes under T-RO (their *Publication
  Title* is a conference). They were set aside in `not_TRO_rows.csv`. Eight are from ICRA or IROS
  and already in those folders, matched by DOI: IROS 2020 (LIC-Fusion 2.0), ICRA 2021, ICRA 2023,
  ICRA 2024, IROS 2024 (EyeSight Hand), IROS 2025 and ICRA 2026 (two papers). Of these, only "Sparse
  Variable Projection in Robotic Perception" (ICRA 2026) is in its folder's code list. The other 12
  are from venues this project doesn't cover (ICUAS twice, RoboSoft, SSRR, ITSC, ICMRE, RAAI, the
  ICCV Workshops, CDC, ACC, HRI and IJCNN), so nothing is lost by leaving them out.
- The other **2,603 papers** were split by *Publication Year* into the year folders
  (`<YEAR>/export_TRO_<YEAR>.csv`). `TRO_<YEAR>.csv` here hold the same rows and are not read by
  the pipeline.

## How T-RO differs

- **The abstracts almost never link code.** Only 21 of the 2,603 abstracts name GitHub, GitLab or
  Bitbucket (none before 2018). So the papers' PDFs and the GitHub search were used for every year
  from the start: arXiv versions downloaded by `../pipeline/find_arxiv.py`, the IEEE PDFs of the
  papers not on arXiv (or without a link there) downloaded by hand from
  `../inbox/wanted_pdfs.html`, and the GitHub search of `../pipeline/find_github.py`. Every pick was
  checked by hand. No T-RO paper with code mentioned is left on the download list.
- **Libraries as links.** Five abstracts say the method is implemented inside a larger open-source
  library (Crocoddyl, Drake twice, Pinocchio, aligator). The link is that library, as for Drake and
  Crocoddyl at RA-L and ICRA, so its Docker and ROS columns describe the library, not the paper.
- **Few papers per year:** about 150 until 2021, then 270–370.

## Results (2026-12-06)

| Year | Papers | Code mentioned | `available` | With a link | Cloned repos | README Docker | README ROS |
|---|---|---|---|---|---|---|---|
| 2015 | 157 | 2 (1.3%) | 2 | 1 | 1 | 0 | 1 |
| 2016 | 156 | 1 (0.6%) | 1 | 1 | 1 | 0 | 0 |
| 2017 | 146 | 1 (0.7%) | 1 | 1 | 1 | 0 | 0 |
| 2018 | 154 | 3 (1.9%) | 3 | 3 | 3 | 1 | 2 |
| 2019 | 146 | 1 (0.7%) | 1 | 1 | 1 | 0 | 0 |
| 2020 | 151 | 8 (5.3%) | 8 | 7 | 7 | 0 | 2 |
| 2021 | 180 | 9 (5.0%) | 9 | 8 | 8 | 1 | 3 |
| 2022 | 271 | 7 (2.6%) | 6 | 6 | 6 | 1 | 2 |
| 2023 | 317 | 14 (4.4%) | 13 | 12 | 12 | 0 | 4 |
| 2024 | 275 | 9 (3.3%) | 8 | 7 | 7 | 0 | 3 |
| 2025 | 372 | 28 (7.5%) | 22 | 20 | 20 | 5 | 7 |
| 2026 | 278 | 17 (6.1%) | 15 | 14 | 14 | 1 | 2 |
| **Total** | 2,603 | 100 (3.8%) | 89 | 81 | 81 | 9 | 26 |

- **Where the 81 links of `available` papers come from:** the abstract 14, a project website 3,
  the paper's PDF 43 (arXiv or IEEE), the GitHub search 21 (not given by the paper; 11 of them
  corrected or found by hand, each with a note in its folder's `search_links.csv`). The 81 cloned
  repositories are 80 distinct ones: Drake is linked by a 2023 and a 2025 paper.
- **`promised`:** 11 papers, 10 with a repository link, all cloned. **`page_code`:** 2 papers (2023
  and 2025) whose abstract says nothing about code but whose project page links it.
- **One `available` repository is empty:** `DLR-RM/PK-ROKED` (2025).
- **ROS:** 26 of the 81 cloned repositories of `available` papers need ROS by their README (32%,
  against 16% at ICRA and IROS); 11 more were set to `optional` by hand, libraries that only offer
  ROS wrappers or examples.
- **Clones:** 15 GB in all (on `/data/ecervera/OSRR/TRO`); the largest are `DegradedControl` and
  `CLF_reactive_planning_system` (1.9 GB each), ORB-SLAM3 (1.7 GB) and GS-LIVO (1.2 GB).
- **Copies in the GitHub organization (2026-12-06):** 70 GitHub repositories forked and 4 mirrored
  (the three on Bitbucket and the KU Leuven GitLab project, all GPLv3 or MIT). `DLR-RM/PK-ROKED`
  is empty, so GitHub can't fork it; the repositories of `promised` papers are not copied.

## Shared rule changed for T-RO

`repo_root` (`../pipeline/common.py`) kept only `owner/repo`, so a GitLab subgroup project
(`gitlab.kuleuven.be/robotgenskill/public_code/invariants_mat`, 2023) failed to clone. On GitLab
servers it now keeps the whole project path; across all 47 folders this changed only that URL.
