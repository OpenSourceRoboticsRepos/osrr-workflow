"""Hand-reviewed corrections for RAM 2025, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = []

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'provide insights into its software design',  # OpenSoT: software design as a topic, no release stated
    'Open source software is nowadays a cornerstone',  # reproducibility workflow; open source as a topic
    'sharing their algorithms in public',  # same paper
    'include a link to a GitHub',  # same paper
    'Software is constantly upgrading',  # same paper
    'proposes a workflow for achieving reproducibility',  # same paper
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'idiap__gafro': 'optional',  # reviewed 2026-12-06: "can be used either standalone or within a catkin workspace" (as in TRO 2023)
}
