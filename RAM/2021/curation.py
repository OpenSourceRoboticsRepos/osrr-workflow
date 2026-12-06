"""Hand-reviewed corrections for RAM 2021, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = []

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'facilitate the implementation of mobile manipulators',  # hackathon report; implementation = deployment
]

# DOI -> evidence: papers whose code release is stated only in the PDF (RAM's R-articles, checked 2026-12-06).
ADD_BY_HAND = {
    '10.1109/MRA.2020.3004149': 'R-Article (labelled so in the PDF): "the data and the code are made available to the community"; Code Ocean capsule, IEEE DataPort and a zip on the authors\' site, no git repository',
    '10.1109/MRA.2020.3014279': 'R-Article (labelled so in the PDF): an IEEE DataPort repository "includes all the data, code, and hardware designs"; no git repository',
}

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}
