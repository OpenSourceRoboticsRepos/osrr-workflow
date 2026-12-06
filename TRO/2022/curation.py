"""Hand-reviewed corrections for TRO 2022, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'we developed both online and offline PICE implementations',  # variants of the method, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://ram-lab.com/file/site/m-loam': 'https://github.com/gogojjh/M-LOAM'}  # page gone (404); M-LOAM's code (first author's account), checked with git ls-remote

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {}
