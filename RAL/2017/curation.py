"""Hand-reviewed corrections for RAL 2017, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'features open-source hardware and firmware',  # ADA micro AUV: own firmware
    r'through an open-source tool which can be implemented',  # ARK
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'The performance of CODE is tested',              # 'CODE' is the name of a descriptor
    'leverages mostly open-source software',           # other people's software (Shakey 2016)
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'KumarRobotics__jps3d': 'optional',  # paper_code: plain CMake build, catkin only as an alternative
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
