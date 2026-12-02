"""Hand-reviewed corrections for RAL 2018, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'HBST is available as a compact open-source',
    r'We provide full open source to our algorithm',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'with software-created telemetry delays',          # 'software' in the experiment setup
    'We provide implementations examples for a long-reach',  # mechanical design examples
    'We present particular implementations of our approach',  # implementation, not a release
    'controlled by the open source da Vinci research kit',    # other people's software (dVRK)
    'Implementation and experimentation on a custom-made',    # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'tynguyen__unsupervisedDeepHomographyRAL2018': 'no',  # 'docker' only in folder names (docker_folder/...)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'ethz-adrl__towr': 'optional',  # library with a ROS integration (towr_ros, rviz) (reviewed 2026-12-02)
    'uzh-rpg__rpg_public_dronet': 'data',  # ROS only to extract the Udacity rosbags (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
