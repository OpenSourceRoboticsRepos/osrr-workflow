"""Hand-reviewed corrections for ICRA 2019, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'The full pipeline is released as opensource',
    r'Our method provides an automated open-source tool',
    r'We present a novel open-source tool for extrinsic calibration',
    r'Pavilion, a novel open-source simulation system',
    r'we present an open source high fidelity dynamic simulation',
    r'The robot is fully open sourced',
    r'our proposed algorithm is available for the community in the open-source autopilot',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'We moreover provide an implementation of this specification',              # implementation, not a release
    'freely available UAV planning and simulation software suites',             # someone else's software (UxAS, AMASE)
    'We also provide a practical implementation for object fetching',           # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/dhaldane/OpenRoACH': 'https://github.com/yxyang/ros_openroach',  # wiki links both; dhaldane/OpenRoACH is the mechanical design, ros_openroach the software
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'lianghongzhuo__PointNetGPD': 'optional',      # ROS only for the UR5 robot experiment
    'gkahn13__GtS': 'optional',                    # ROS only mentioned for the real quadrotor setup
    'PRBonn__bonnet': 'optional',  # C++ library used "in ROS and standalone"
    'fabianschenk__RESLAM': 'no',  # "ros" only inside a URL (cvpr-ros-pkg) (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'PRBonn__bonnet': 'ROS1',  # catkin packages; README names no version
}
