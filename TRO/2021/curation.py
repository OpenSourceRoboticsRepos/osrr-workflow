"""Hand-reviewed corrections for TRO 2021, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'An implementation of the proposed approach on quadrotor vehicles simulated',  # simulation results, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'NVlabs__PoseRBPF': 'optional',  # runs on datasets without ROS; a ROS Kinetic node only for the real-world demo
    'MIT-SPARK__TEASER-plusplus': 'optional',  # a C++/Python library; ROS is one of the listed ways to use it ("In ROS")
    'UZ-SLAMLab__ORB_SLAM3': 'optional',  # README: "ROS (optional)"; the library and examples build without ROS
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {}
