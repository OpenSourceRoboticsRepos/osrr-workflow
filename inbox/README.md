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

