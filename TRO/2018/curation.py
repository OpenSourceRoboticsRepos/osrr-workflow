"""Hand-reviewed corrections for TRO 2018, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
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
ROS_VERSION = {
    'MAPIRlab__srf_laser_odometry': 'ROS1',  # catkin package; the README names ROS only through the mrpt_bridge package
    'HKUST-Aerial-Robotics__VINS-Mono': 'ROS1',  # ROS Kinetic; 'rolling shutter' matched the ROS 2 distro 'rolling' (as in ICRA/IROS 2018)
}
