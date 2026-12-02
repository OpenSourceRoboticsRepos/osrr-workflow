"""Hand-reviewed corrections for ICRA 2016, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'implemented and open-sourced as a collection of Robot Operating System',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'in a 3D design software such as AutoCAD',                 # someone else's software
    'we demonstrate the implementation of our shared CNN',     # implementation, not a release
    'A computationally efficient implementation is derived',   # implementation, not a release
    'relative to other software involved in the mission',      # software in the simulations, not a release
    'suitable for real-time implementation',                   # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/BerkeleyAutomation/gqcnn': 'https://github.com/BerkeleyAutomation/dex-net',  # website pick was Dex-Net 2.0's GQ-CNN; the page also links dex-net
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'uzh-rpg__rpg_ig_active_reconstruction': 'ROS1',  # tested with ROS Indigo (reviewed 2026-12-02)
    'team-vigir__flexbe_behavior_engine': 'ROS1',  # this repository is the ROS 1 version; ROS 2 FlexBE is a separate repository (reviewed 2026-12-02)
}
