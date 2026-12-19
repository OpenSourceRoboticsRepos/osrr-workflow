# Hand review of the automatic code links (workflow 2.0, 2026-12-18)

Goal: for each robotics paper, the link must be the paper's OWN source code repository. You review the folders listed
in your task, under /home/ecervera/Desktop/OSRR/2.0/<VENUE>/<YEAR>/. In each, read `review_sheet.md` (made by
pipeline/review_sheet.py). It has three parts:

- A1: automatic picks whose cloned README shares the paper's title words or whose repo name is the title acronym.
  Skim; act only on the clearly wrong ones (e.g. a dataset-only repo, an awesome list, a library).
- A2: the other automatic picks, with the PDF/arXiv context, other candidates and the start of the cloned README.
  Decide each one: keep (do nothing), correct, or reject.
- B: papers with no link whose PDFs name candidate repositories. Pick one only if it is the paper's own code.

Rules (the same as the earlier ICRA 2023/2024 reviews; see ICRA/2024/curation.py for examples):
- Reject (map to ''): datasets only (no code), libraries/tools/simulators the paper uses (libigl, pybullet, ROS
  packages of others, labelme...), other papers' code (cited work, baselines), awesome/literature lists, project-page
  themes or templates, docs-only repos, organisation or user pages with no repo, other papers by the same authors.
- Keep: the paper's own code even if the README is a placeholder ("code coming soon"), and repos of the authors' lab
  that clearly hold this paper's system.
- Correct: names broken by PDF extraction (lost '_' or '-', text run together, cut at line breaks, extra
  characters, http vs https, `.git` suffix, `/tree/...` paths -> the repo root https://host/owner/repo). Check every
  corrected or picked URL exists with `git ls-remote --heads <url>` (prefix GIT_TERMINAL_PROMPT=0; a 0 exit code
  means it exists). For GitHub you may also use read-only `gh api repos/OWNER/REPO --jq .description` or
  `gh api users/OWNER/repos` to find the right name. url_check `not_found` in the sheet means the URL as written
  does not exist: correct it if you can find the real one, else reject it.
- Signals: repo owner = an author or their lab; README/description naming the paper title or method; the PDF
  sentence saying "our code"/"we release". "Available at" in a reference or a footnote citing others is not own code.
- When unsure, keep the pick (A) or leave the paper unpicked (B), and list it in your report as doubtful.
- Clones are in `repos/<owner>__<repo>/` inside the folder (a symlink to /data); you may read them.

How to record decisions: append ONE block at the end of that folder's `curation.py` (do not edit anything else):

```python
# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/libigl/libigl': '',                       # a library the paper uses
    'https://github.com/T-Da-Vinci/M3': 'https://github.com/T-Da-Vinci/M3Tac',   # space lost in the PDF
})
PICK.update({
    '10.1109/TRO.2024.xxxxxxx': 'https://github.com/owner/repo',   # "our code is available at" (IEEE PDF p. 1)
})
```

URL_REVIEW keys are the exact `pick:` URL strings from the sheet (they apply to every paper of that folder with that
URL). PICK keys are DOIs from part B. Every entry gets a short comment saying why. Skip empty dicts. After editing, check
the file still loads: `python3 -c "import runpy; runpy.run_path('curation.py')"` from inside the folder (it must print
nothing and exit 0).

Do NOT run any pipeline script, do not edit any other file, do not clone, fork, push or write anything on GitHub. Network
use is limited to `git ls-remote` and read-only `gh api` GET calls.

Report at the end (short): per folder, the numbers kept / corrected / rejected in A1+A2 and picked in B, and a list of
doubtful cases (DOI, URL, why).
