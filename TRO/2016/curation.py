"""Hand-reviewed corrections for TRO 2016, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we have released open-source MATLAB and C\+\+ libraries',  # wheeled mobile robot models
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'An experimental implementation is also presented',  # experiments, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {}
