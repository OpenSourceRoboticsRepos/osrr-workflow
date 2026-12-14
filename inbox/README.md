# inbox: PDFs of papers whose code link is missing

`wanted.csv` lists the `available` and (since 2026-12-01) `promised` papers with no repository link
(681 on 2026-12-01, after the arXiv scan: 555 available, 126 promised; 324 on 2026-12-07, after the
IEEE PDFs: 242 available, 82 promised): venue, year, IEEE Xplore page, DOI, title,
code status, and the file name to save the PDF as (`<arnumber>.pdf`; other names work too, since
PDFs are also matched by DOI or title). For a `promised` paper, a link in the PDF shows whether
the promise was kept.

`arxiv/` holds the arXiv versions of the wanted papers, downloaded by `pipeline/find_arxiv.py`
(no manual downloading; scan them with `python3 pipeline/scan_pdfs.py --inbox inbox/arxiv`; see
`../pipeline/README.md`). Only papers not on arXiv, or whose arXiv version gives no link, still
need their IEEE PDF.

`wanted_pdfs.html` (and `.csv`) is the download page for the papers still without a link (421 on
2026-12-06; none on 2026-12-07, after 421 IEEE PDFs were scanned in ten batches and gave 134 links;
none of them TRO or RAM: those in `wanted.csv` whose IEEE PDF has not been scanned yet), sorted by citations,
with direct PDF links and a note saying whether the arXiv version was already scanned or the paper
is not on arXiv. Rebuild it with `python3 pipeline/make_wanted_pdfs.py` (from the top level) after
`scan_pdfs.py` has rewritten `wanted.csv` and the database CSV is up to date.

`RAL_2023_2026_pdfs.html` (and `.csv`) lists the 176 RA-L papers of 2023–2026 whose abstract says
code is available or promised, by citations, with direct PDF links: IEEE Xplore removes the URLs
from RA-L abstracts from 2023 on, so their PDFs are the main way to find the repositories. It was
made on 2026-12-01 and is not regenerated; the papers whose link has been found since are those
with a `pdf_links.csv` row in their folder.

`arxiv_ral/` (a symlink to `/data/ecervera/OSRR/arxiv_ral`, since 2026-12-12): the arXiv versions of **all** RA-L
papers of 2023–2026, not only those whose abstract mentions code, for a full-text scan (the *Try to Start It!*
comparison showed that abstract screening finds only about one in four papers that link code). The list is
`arxiv_ral/ral_2023_2026_papers.csv` (6,207 papers from the IEEE exports, front matter left out); run with
`python3 pipeline/find_arxiv.py --input inbox/arxiv_ral/ral_2023_2026_papers.csv --out inbox/arxiv_ral`
(resumable; about 6 s per paper; log in `arxiv_ral/find_arxiv.log`). IEEE PDFs are not downloaded in bulk:
UJI's licence forbids systematic downloading.

Results (2026-12-13): arXiv versions were found for 2,260 of the 6,207 papers (36%; 2023: 363 of 1,084,
2024: 546 of 1,499, 2025: 644 of 1,686, 2026: 707 of 1,938). They were scanned with `scan_pdfs.py`'s functions
and its pick rule; truncated links were completed from the PDF's hyperlinks (59) or the owner's repository list
(10). `arxiv_ral/scan_links.csv` holds every result (with `in_survey`, `survey_status`, `survey_url`,
`url_check`); of the 623 picks, 54 were papers already in the survey (51 with the same repository) and 569 new
ones, listed in `arxiv_ral/review_new_picks.csv` with the hand decision: 541 accepted, 28 rejected (datasets,
videos, third-party tools, wrong links, a placeholder). The accepted ones are in each RA-L 2023–2026 folder's
`fulltext_code.csv` (code status `fulltext_code`, step 1d). Not used yet: 319 PDFs with link candidates but no
clear pick, and 27 papers whose only link is in their arXiv comments.

`replications.csv` (since 2026-12-06) is a copy of `~/Desktop/Replication/replications.csv`, the
results of the Docker replications made in the separate, private project `Replication`
(GitHub `OpenSourceRoboticsRepos/Replication`; see its README): one row per replicated repository and
paper (`venue`, `year`, `repo` = `repo_folder`, `result`, `result_detail`, `fork_branch`, `log`, …).
It is not read by the pipeline; `database/web/build_data.py` merges it into the paper browser.
Copy it again from there when new replications are logged, then rebuild the browser (see
`../database/CLAUDE.md`).

1. Download PDFs from the Xplore pages into this folder.
2. From the top-level folder run `python3 pipeline/scan_pdfs.py`. It matches each PDF to its paper,
   looks for repository links before the References section, records them in
   `<CONF>/<YEAR>/pdf_links.csv` and moves the PDF to `<CONF>/<YEAR>/pdfs/`. It prints each pick
   with the sentence around it: check them. Unmatched PDFs stay here, with the reason. A PDF whose
   paper was already scanned (usually its arXiv version, with no link) also stays here: delete that
   paper's row in `pdf_links.csv` and run the scan again, since the IEEE version can differ (on
   2026-12-07, about 22 of 216 such rescans gave a link the arXiv scan had not). Check the candidates
   the scan did not pick too: links in footnotes and author blocks are often the paper's own code.
3. Fix a wrong pick by editing `pdf_links.csv` (clear `code_url`, or paste one of the `candidates`).
4. Run `python3 pipeline/scan_pdfs.py --run` (or steps 2b-8 by hand in the changed folders) to add
   the links, clone the repositories and regenerate the database. Then review the Docker/ROS
   matches of the new clones by hand, update the folder READMEs, push `database/pages`.

The PDFs are IEEE's copyrighted files: keep them local, never publish them.
`wanted.csv` is rewritten on every run, so it shrinks as links are found.

`github_search.csv` holds the results of `pipeline/find_github.py` (GitHub searched by title for
every paper in `wanted.csv` on 2026-12-01: `match`, `title_only`, `weak` or `none`), and
`github_search_accepted.csv` the 236 repositories kept after checking each by hand; they went to
the folders' `search_links.csv` (see `../pipeline/README.md`). Those papers then left
`wanted.csv`, although the paper itself still gives no link.


`ieee_fulltext/` (2026-12-13) holds an IEEE Xplore export of an advanced search for "github" in
"Full Text & Metadata", limited to ICRA 2017 (`export_ICRA_2017_github_*.csv`, with abstracts, so not
in the public copy), and `ICRA_2017_github_hits.csv`: each of its 48 papers, whether it was already in
the survey, where the link was read (arXiv version or IEEE PDF) and the hand decision. 8 papers were
added to `ICRA/2017/fulltext_code.csv`; their 15 IEEE PDFs, downloaded by hand into this folder, were
moved to `ICRA/2017/pdfs/`.

`arxiv_conf2026/` (2026-12-14): the arXiv versions of the 3,452 ICRA and IROS 2026 papers
(`conf_2026_papers.csv`, from the IEEE exports; `arxiv_matches.csv`, 2,068 found), scanned for code links
like `arxiv_ral/` (`scan_links.csv`); `new_picks_reviewed.csv` has the 146 picks among papers not in the
folders with the hand decision (135 added to `ICRA/2026/` and `IROS/2026/fulltext_code.csv`). In
`ieee_fulltext/`, the IEEE Xplore full-text searches for "github" in ICRA and IROS 2026
(`ICRA_2026_github_new.csv`, `IROS_2026_github_new.csv`: the papers not yet in the folders, with an
`arxiv` column; `*_wanted.html`: the IEEE PDFs to download by hand) and `IROS_2026_ieee_scan.csv` and
`ICRA_2026_ieee_scan.csv`, the 41 IROS and 36 ICRA IEEE PDFs read and decided (16 and 22 added, now in
`IROS/2026/pdfs/` and `ICRA/2026/pdfs/`).

`repo_issues.csv`: issues opened on 2026-12-14 (from the `ecervera` GitHub account) on the papers' repositories that were still empty (`no commits`, 11 issues, one of them for an ICRA 2026 paper added later the same day) or held only a README and no code (`README only`, 99 issues), introducing OSRR and asking whether the code will be released. Columns: repo, kind, issue_url, opened, note. Rows without an issue say why none was opened: an open issue already asked for the code, the code is on another branch, or the repository is archived. Repositories whose README points to the code elsewhere, or that hold a dataset, a short script or a moved notice, were left out by hand and are not listed. Check the issues for replies: a new code link goes into that folder's `curation.py` (`URL_FIX`).
