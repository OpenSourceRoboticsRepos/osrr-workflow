# RAM 2015–2026: papers with available source code

The *IEEE Robotics & Automation Magazine* (RAM), 2015–2026, run through the same shared pipeline
(`../pipeline/`) as the ICRA, IROS, RA-L and T-RO folders. It was added on 2026-12-06. There is one
folder per publication year (`2015/` … `2026/`), and each folder's README gives its hand-reviewed
corrections, its results and every paper with code. The combined tables are in
`../summary_2015_2026.md`.

## Input

- `export*.csv`: two IEEE Xplore exports of RAM (2026-12-06), 1,556 entries with no duplicate DOIs.
- **7 of them are conference papers** that IEEE Xplore indexes under RAM; they were set aside in
  `not_RAM_rows.csv`. Two are in this project's folders already, matched by DOI: IROS 2023
  (underwater gliders for seafloor imaging) and ICRA 2026 (model-based engineering for soft continuum
  robots); the other five are from CVPRW, ICUAS, ICDL, ONCON and EEITE.
- **230 front-matter items with no abstract** (covers, tables of contents, mastheads, calendars,
  society advertisements) were set aside in `front_matter_rows.csv`: with no abstract they can't
  match, and they would only lower the share of papers with code. Columns, editorials and society
  news that have an abstract were kept.
- The other **1,319 articles** were split by *Publication Year* into the year folders
  (`<YEAR>/export_RAM_<YEAR>.csv`). After 2022 the magazine has fewer items with an abstract
  (65–97 a year, against 115–141 before).

## How RAM differs

- **The abstracts rarely mention code.** RAM abstracts are often the article's opening paragraph, so
  only 2 of the 1,319 link a code repository. Of the 32 keyword matches, 13 only name software as a
  topic (guest editorials, tutorials on commercial robots, surveys) and were removed; 7 abstracts
  that release the authors' own library or tool in other words were added (`OPEN_SOURCE_OWN`).
  Several tutorial-style articles present a library (PCL, OMPL, gafro, OpenPHRI); the link is that
  library. OpenSoT's abstract does not say the library is released, so it is not counted.
- **R-articles.** Since 2017 RAM publishes *R-Articles*, reproducible articles that come with their
  data and code (on IEEE DataPort, Code Ocean or GitHub). Four are in these exports, each labelled
  "R-Article" on the first page of its IEEE PDF: 2019 (time-constrained exploration, the first),
  2021 (Kinova Jaco dynamics identification; a visual-servoing task on a low-cost arm) and 2022
  (pixel-to-torque control). None mentions code in its abstract, so they were added by DOI
  (`ADD_BY_HAND` in `curation.py`, a key added to step 1 for them) after checking each PDF. Two have
  a git repository (RWTH GitLab, from the PDF; the first author's GitHub copy of the DataPort image,
  found by hand); the two 2021 ones are only on IEEE DataPort and Code Ocean, so they have no link
  and nothing was cloned. Two other articles on reproducibility ("Run to the Source", 2024, and
  "One-Click Reproducibility of Robotics Software", 2025) are not R-articles and do not say in their
  abstract that their own code is available, so they are not counted.
- **Links outside the abstract.** As for T-RO, the arXiv versions (3 found, none with a link), the
  IEEE PDFs (the four R-articles and the four papers still without a link) and the GitHub search
  were used, and every pick was checked by hand; most links (13 of 22) come from the search or a
  search by hand, and are counted as **not given by the paper**.
- **No `page_code` papers:** the 12 unselected abstracts that link a web page link society or project
  sites with no repository of theirs.

## Results (2026-12-06)

| Year | Articles | Code mentioned | `available` | With a link | Cloned repos | README Docker | README ROS |
|---|---|---|---|---|---|---|---|
| 2015 | 129 | 5 (3.9%) | 5 | 4 | 4 | 0 | 0 |
| 2016 | 128 | 0 (0.0%) | 0 | 0 | 0 | 0 | 0 |
| 2017 | 141 | 0 (0.0%) | 0 | 0 | 0 | 0 | 0 |
| 2018 | 122 | 3 (2.5%) | 3 | 3 | 3 | 0 | 0 |
| 2019 | 115 | 1 (0.9%) | 1 | 1 | 1 | 0 | 0 |
| 2020 | 119 | 0 (0.0%) | 0 | 0 | 0 | 0 | 0 |
| 2021 | 120 | 3 (2.5%) | 3 | 1 | 1 | 0 | 0 |
| 2022 | 121 | 2 (1.7%) | 2 | 2 | 2 | 0 | 1 |
| 2023 | 92 | 0 (0.0%) | 0 | 0 | 0 | 0 | 0 |
| 2024 | 97 | 3 (3.1%) | 3 | 3 | 3 | 1 | 1 |
| 2025 | 65 | 3 (4.6%) | 3 | 2 | 2 | 1 | 0 |
| 2026 | 70 | 7 (10.0%) | 6 | 6 | 6 | 1 | 1 |
| **Total** | 1,319 | 27 (2.0%) | 26 | 22 | 22 | 3 | 3 |

- **Where the 22 links of `available` papers come from:** the abstract 2, a project website 4
  (Ach, the multiarm platform's SmartArmStack, EAGERx, CARIC; two corrected with `URL_FIX`), the
  IEEE PDF 3 (the 2022 R-article, WHARF and the voice-and-pointing HRI article), the GitHub search
  or a search by hand 13. The 4 papers without a link: the two 2021 R-articles (DataPort and Code
  Ocean only), SynGrasp (a download from its website; its PDF names no repository) and HuBotVerse
  (its PDF names only a third-party package and says the software "will be open sourced").
- **`promised`:** 1 paper (PAPRLE, 2026), whose code is now on GitHub (`uiuckimlab/PAPRLE`, cloned).
- **ROS:** 3 of the 22 cloned repositories of `available` papers need ROS by their README; 4 more
  were set to `optional` by hand (a ROS wrapper or one option among several). Three repositories that
  are ROS code (`mav_dji_ros_interface`, 2018, the 2019 R-article's code, and `NMM-HRI`, 2026) say
  nothing about ROS in their README, so by the README rule they count as `no`.
- **Clones:** 3.6 GB in all (on `/data/ecervera/OSRR/RAM`); the largest are `double_pendulum` (1.2 GB),
  `vision_based_grasping_benchmarking` (977 MB), PAPRLE (601 MB) and PCL (209 MB).
- **Copies in the GitHub organization (2026-12-06):** 20 GitHub repositories forked and 1 mirrored
  (the RWTH GitLab repository of the 2022 R-article, MIT); `idiap/gafro` was copied already for
  T-RO 2023. All 22 cloned repositories of `available` papers have a copy; the `promised` PAPRLE
  repository is not copied.

## Shared rules changed for RAM

- **Step 1 with no match** (`filter_code_available.py`): a folder whose abstracts match nothing
  (RAM 2016, 2020, 2023 before the R-articles) made step 1 fail; it now writes an empty CSV with the
  usual columns. No other folder has an empty result, so nothing else changed.
- **`ADD_BY_HAND`** (new `curation.py` key, step 1): DOI → note, for papers whose code release is
  stated only in the PDF; they are kept as `available` with the evidence "Added by hand: …". Used
  only by the four R-articles.
