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
    'DLR-RM__RAFCON': 'optional',  # "Usage with ROS2" tutorial; RAFCON runs without ROS (PDF link, 2026-12-07)
    'ethz-asl__voxblox-plusplus': 'yes',  # ROS Kinetic/Melodic only in URL-encoded CI badges; catkin packages, install on the wiki
    'WPI-AIM__dvrk_dynamics_identification': 'optional',  # ROS (the dVRK stack) only to excite the robot (reviewed 2026-12-02)
    'd-vo__collab_orb_slam2': 'optional',  # "If you want to use ROS to run the compression" (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'ethz-asl__voxblox-plusplus': 'ROS1',  # Kinetic/Melodic badges
    'uzh-rpg__vimo': 'ROS1',  # "ROS Kinetic or newer" (catkin) (reviewed 2026-12-02)
}
