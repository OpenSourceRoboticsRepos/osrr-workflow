"""Hand-reviewed corrections for RAM 2019, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = []

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'the advance of open source ideas have radically changed',  # ROSLab: open source as a topic, no release stated
]

# DOI -> evidence: papers whose code release is stated only in the PDF (RAM's R-articles, checked 2026-12-06).
ADD_BY_HAND = {
    '10.1109/MRA.2019.2923452': 'R-Article (labelled so in the PDF): the code, its libraries and scripts to rerun every experiment are in a VirtualBox image on IEEE DataPort (supplementary material)',
}

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}
