Search for source code repositories in IEEE Xplore papers.

1. Search for a publication title and year
2. Filter out front matter
3. Save total number of papers
4. Search for keywords (github, gitlab, bitbucket, "code is available", "code will be available", ...) in full text and metadata
5. Retrieve CSV of records (including abstracts), save number of papers with indications of code availability
6. Look for URLs in the metadata (abstract)
7. If URL is a repository, check whether it exists, its contents, ...
8. If URL is a project page, look for a repository (if found, apply step 7)
9. If no URL is found in the metadata:
   a. Look for an arxiv version of the paper
   b. If found, look for the repo/project in the arxiv metadata
   c. If there is no URL in the metadata, download the PDF and scan it
   d. If there is no arxiv version, add the Xplore URL to a list of wanted PDFs
10. If there is no arxiv version and still no URL (also after the IEEE PDF), search GitHub for the paper (title in the README or description, an author as owner or in the README); every match checked by hand, and counted apart as not given by the paper

