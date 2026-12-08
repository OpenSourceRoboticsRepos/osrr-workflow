"""Hand-reviewed corrections for ICRA 2017, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'microMVP is an affordable, portable, and open source',
    r'All materials are available as open source',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'hinges around the implementation of transparent systems', # implementation, not a release
    'We present the hardware, software and middleware components', # robot description, not a release
    'we will discuss the implementation of the resulting',     # implementation, not a release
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
    'young-geng__gps_superball_public': 'no',  # only a file path (agent/ros/agent_superball.py); no ROS instructions
    'm4nh__skimap_ros': 'optional',  # paper_code: wrapped in a ROS package, but a header-only library that "can be easily used elsewhere"
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'USC-ACTLab__crazyswarm': 'ROS1',  # paper_code: README states no version; Crazyswarm runs on ROS 1, its ROS 2 successor is Crazyswarm2
}
