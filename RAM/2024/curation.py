"""Hand-reviewed corrections for RAM 2024, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = []

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'impact on the creation of a compatible software ecosystem',  # Franka survey: software ecosystem as a topic
    'This article presents the complete workflow',  # reproducibility workflow; the abstract does not say its code is available
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/orgs/SmartArmStack': 'https://github.com/SmartArmStack/smart_arm_stack',  # the website links the organization; its ROS Noetic stack (the paper's control software; a ROS 2 port came later)
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'hsp-panda__grasping-benchmarks-panda': 'optional',  # reviewed 2026-12-06: the Python package installs without ROS; the ROS wrapper is a second option
}

# Repo folder -> ros_version, where the README's wording misleads the match.
ROS_VERSION = {
    'hsp-panda__grasping-benchmarks-panda': 'ROS1',  # reviewed 2026-12-06: "no ROS2 yet, sorry"; a catkin workspace
}
