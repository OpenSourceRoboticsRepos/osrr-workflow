# Consistency pass over the hand review (2026-12-18), rules decided by the user

The first pass (pipeline/REVIEW_BRIEF.md) appended a block "# Hand review of the automatic picks and PDF candidates
(review_sheet.md, 2026-12-18)" to each folder's curation.py under /home/ecervera/Desktop/OSRR/2.0/<VENUE>/<YEAR>/.
The doubtful cases are listed in /home/ecervera/Desktop/OSRR/2.0/review_doubtful.md. The user decided four rules:

1. Gone repositories: when a paper links ITS OWN code in a repository that existed but no longer exists (e.g. a deleted
   Bitbucket repo), KEEP the original URL as the link (do not reject it, do not replace it with someone else's copy or
   with the OpenSourceRoboticsRepos copy). This does not apply to URLs that never existed because the PDF text broke
   them (those are corrected or rejected as before). Evidence that it existed: a local clone in repos/, the old workflow's
   CSV (../../../<VENUE>/<YEAR>/<VENUE>_<YEAR>_code_available.csv) or a clear "our code" sentence with a well-formed URL.
2. Lab libraries/frameworks (mc_rtc, crocoddyl, pinocchio, Apollo, robotics-toolbox, an autopilot fork branch, ...):
   keep such a link ONLY when the paper itself says its code is in that library (the PDF/arXiv context in review_sheet.md,
   or the abstract); reject it when the paper merely uses it. Apply the same rule to picks and to kept automatic picks.
3. Guessed links: drop every link the paper (PDF, arXiv version, abstract) or its project page does not name, unless the
   repository's README/description names the paper's exact title. Examples flagged: voxblox-plusplus (RA-L 2019),
   francescoriccio/r_coordination_ros (IROS 2016), cairo-lfd picked from an organisation list (IROS 2018),
   abonzini/GPUtil (T-RO 2025), ForzaETH/multiopponent-pspliner (IROS 2025), IIT yoga-teacher-llm (IROS 2025),
   PaoloForte95/navigo (RA-L 2025/26), lounick/lwga (RA-L 2018, assumed). For a guessed CORRECTION, map the URL to ''
   (no link); for a guessed PICK, remove the PICK entry.
4. Hardware design repositories (CAD files) count for hardware papers: keep them. Dataset-only repos (or a dataset with a
   few loading/visualisation scripts) do not: reject them.

Work: go through review_doubtful.md entry by entry, and also scan every review block for comments matching
gone|no longer|does not exist|not found|framework|library|lab's|inferred|guess|assum|dataset|CAD to catch unflagged cases.
Change only the review blocks appended on 2026-12-18 (and the hiros-unipd entry in RAL/2024, which follows rule 1-3 fine).
Edit entries in place, keeping a comment that states the rule applied (e.g. "# rule 1: own code, repository gone").
To keep a gone own-code link that the first pass rejected, delete that URL_REVIEW entry (if the link came from the
automatic pick) or turn the rejection into a PICK by DOI (if needed). Check every file loads:
`python3 -c "import runpy; runpy.run_path('curation.py')"` inside the folder.

Do NOT run pipeline scripts, edit other files, or write to GitHub. Network: only `git ls-remote` and read-only `gh api`.

Report: the list of folders changed, and for each change: folder, DOI or URL, before -> after, rule.
