"""Hand-reviewed corrections for TRO 2026, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'this work introduces a flexible open-source solution for task- and setup-agnostic',  # Holistic Fusion
    r'we propose the first universal open-source simulation platform',  # MagRobot
    r'we provide an open-source solver implemented in C\+\+',  # Reeds-Shepp marching solver
    r'An open-source MVIO pipeline with the suggested initialization algorithm is also provided',  # MVIO initialization
    r'Our custom-written MATLAB and C\+\+ codebases are made publicly available',  # 'codebases' (plural) is missed by the generic code word
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'allows users to use the same implementation of measurement-based factors',  # method description (the release is the next sentence)
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'leggedrobotics__holistic_fusion': 'optional',  # the core library is ROS-independent; ROS 1 and ROS 2 wrappers are separate packages
    'cyclops-double-blind__cyclops': 'optional',  # CMake library; its ROS wrapper is the separate repository cyclops_ros
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {}
