"""Hand-reviewed corrections for ICRA 2015, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we develop an open-source street-map simulator',
    r'The proposed framework is released as an open-source ROS package',
    r'A free, open-source graphical programming environment',
    r'deeply embedded open source systems by providing a modular',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'suitable for practical implementations',                  # implementation, not a release
    'We provide results from a real-time implementation',      # implementation, not a release
    'The implementation of collision detection mechanisms',    # implementation, not a release
    'complemented by a suite of software tools',               # Open-EASE: hosted service, no code release stated
    'valuable results in future implementations',              # other people's future implementations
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
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
