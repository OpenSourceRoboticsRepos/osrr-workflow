# Why the Xplore full-text query misses papers (RA-L 2025, 2026-12-16)

The 92 RA-L 2025 papers whose arXiv version links the code but that the Xplore query (github, gitlab, bitbucket,
sourceforge, "code is/will be/is publicly available" in "Full Text & Metadata") did not return. Their IEEE PDFs
were downloaded by hand (`inbox/xplore_check_RAL_2025/`), list `inbox/xplore_check_RAL_2025.csv`
(`pipeline/xplore_check.py`), comparison `inbox/xplore_check_RAL_2025_compare.csv` (`pipeline/xplore_compare.py`),
term locations with `pipeline/xplore_where.py`.

| Where the query terms are in the IEEE PDF | Papers |
|---|---|
| only in the first-page footnote (affiliations, e-mail, DOI) | 70 |
| first-page footnote, and the references | 17 |
| nowhere (the link is only in the arXiv version) | 5 |

In the 87 papers the IEEE version has the same link as the arXiv version, almost always as a sentence in the
unnumbered first-page footnote ("Our code is available at https://github.com/..."), just before "Digital Object
Identifier". Nothing in the body text, in any of them.

Control: of 315 RA-L and T-RO papers the query did return (IEEE PDFs on disk), 305 have a term in the body text;
of the other 10, 2 have it in the abstract, 6 in a numbered body footnote on page 1, 1 only in the references, and
only 2 (T-RO, "Data are available online at https://github...") in the affiliation footnote.

Conclusion: Xplore's full-text index leaves out the first-page affiliation footnote (and apparently the
references), which is where RA-L and T-RO authors usually put the code link. No change of query terms can reach
it. The papers were not missed by date (spread evenly over the year) or by licence.

## Test in Xplore (2026-12-16)

`("Publication Title":"IEEE Robotics and Automation Letters") AND ("Full Text & Metadata":"recommended for publication by
associate editor")`, a sentence in every RA-L first-page footnote: 31 results (`inbox/xplore_tests/RAL_2025_recommended_by_AE.csv`),
none of them in the RA-L 2025 folder. The year filter was not applied: 25 are from the 2027 issue 1 (added to Xplore on
15 Dec 2026), 4 early access (7-10 Dec 2026), 1 from 2026 (issue 10) and 1 from 2025 (VR-Robo, issue 8; its abstract does not
have the sentence). So among all RA-L papers, the footnote is searchable only for the ones added in the last weeks and two others.
`"Full Text & Metadata":LVS_ST_CALIB` (a repository name only in a footnote, article 11230659): no results.
PeopleAsPlanner (article 11123734, name only in the footnote link): no results. TrajTopo looks like an exception.

## Sample: arXiv versions of the RA-L 2022 papers that are not keyword hits (2026-12-17)

`pipeline/arxiv_all.py` on RAL/2022 (1,255 papers; 7 h 10 min alongside the IROS queue, 24 ten-minute waits),
then `pipeline/arxiv_page1.py` (where the picked link is). 327 have an arXiv version; 34 picks:
13 from the arXiv metadata (comments field, no PDF needed), 17 on page 1 of the PDF (mostly the affiliation
footnote or the abstract), 4 only as a hyperlink on a later page (2 doubtful). Checked by hand: the 30 metadata and
page-1 picks all look like the papers' own code. RA-L 2022 had 216 links from the keyword hits: +30 (14%).
Not added to the folder yet (a finish.sh run would add them through add_fulltext.py).
