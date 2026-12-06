"""Hand-reviewed corrections for TRO 2023, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'resulted in the publicly available library gafro',  # gafro
    r'Our algorithm is publicly available inside Crocoddyl',  # released as part of Crocoddyl
    r'integrated into the SAPIEN simulator and is open-sourced',  # active stereo pipeline released in SAPIEN
    r'Our method is implemented in the open-source robotics toolkit Drake',  # released as part of Drake
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'from both hardware and software aspects',  # review: 'software' as a topic
    'numerical implementation of both approaches',  # a guide inside the paper, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'loco-3d__crocoddyl': 'optional',  # one of the install options is "With ROS" (a catkin workspace), as in ICRA 2020
    'idiap__gafro': 'optional',  # "can be used either standalone or within a catkin workspace"
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {}
