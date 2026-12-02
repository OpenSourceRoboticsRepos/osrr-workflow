"""Hand-reviewed corrections for RAL 2021, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'proposes an open-source baseline, which includes a high-performance',
    r'Our system, termed GLocal, is made available open source',
    r'We therefore present Bench-MR, the first open-source',
    r'a real-time open-source millimeter-wave radar simulation framework',
    r'The presented framework will be open-sourced',
    r'We provide an open-source library which implements our controller',
    r'we introduce Elastica, an open-source simulation environment',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'whose pre-trained models and code for re-training are publicly available',  # other people's networks
    'overview the solutions proposed in open-source libraries',  # survey of existing libraries
    'Our optimized FPGA and GPU implementations provide',       # implementation, not a release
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
    'MaverickPeter__DiSCO-pytorch': 'optional', # "If you want to integrate it into ROS"
    'ZJU-Robotics-Lab__CICT': 'data',           # ROS wrapper only to record and read sensor rosbags
    'birlrobotics__rlkit_autotune': 'no',       # 'ros' is a git branch name
    'aau-cns__mars_lib': 'optional',  # middleware-independent library; the ROS wrapper is a separate repository (mars_ros) (reviewed 2026-12-02)
    'weigao95__kPAM': 'optional',  # the ROS bindings are separate repositories used as submodules of spartan (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
