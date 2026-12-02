"""Hand-reviewed corrections for IROS 2018, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we introduce a new open-source tracking algorithm and calibration procedure for Vive',
    r'We present Move Base Flex \(MBF\), a highly flexible, modular, map-independent, open-source',
    r'the package is avaible in github public respository', r'ROS Reality is an open-source',
    r'This article presents the design and architecture of this open-source tool',
    r'OpenSeqSLAM2.0, a fully open-source toolbox', r'we have developed an open source simulation environment, Weed World',
    r'IRIS\), a modular, portable, scalable, and open-source testbed',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'open source software for robot audition called HARK',           # someone else's software
    'Unlike other available implementations',                        # other people's implementations
    'We provide an implementation on a bimanual robot',              # implementation, not a release
    'The next generation open source robotic software stack, ROS2',  # ROS 2, not the paper's code
    'functionality provided by the XBotCore Real-Time',              # 'software ... provided', not a release
    'we also provide a highly efficient implementation',             # algorithm variant, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'kindredresearch__SenseAct': 'no',            # 'Create-Docker' is a docking task for the iRobot Create, not Docker
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'lagadic__visp': 'optional',  # standalone C++ library, also packaged for ROS 2 (reviewed 2026-12-02)
    'uzh-rpg__rpg_trajectory_evaluation': 'optional',  # "can be used as a ROS package as well as a standalone tool" (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'HKUST-Aerial-Robotics__VINS-Mono': 'ROS1',  # ROS Kinetic; ROS 2 only in third-party ports (reviewed 2026-12-02)
}
