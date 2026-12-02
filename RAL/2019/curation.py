"""Hand-reviewed corrections for RAL 2019, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We present an open-source dynamic model identification package',
    r'integrated in our open-source task programming framework RAFCON',
    r'We release an open-source version of our framework',
    r'We present ConFusion, an open-source package',
    r'Our algorithm and datasets are made publicly available',  # MAVNet
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'reviews the source code published with the papers',  # study of other papers' code
    'require significantly more online calculation in real-time implementation',  # implementation, not a release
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
    'ethz-asl__voxblox-plusplus': 'yes',  # ROS Kinetic/Melodic only in URL-encoded CI badges; catkin packages, install on the wiki
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'ethz-asl__voxblox-plusplus': 'ROS1',  # Kinetic/Melodic badges
}
