"""Hand-reviewed corrections for TRO 2024, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'will be open-sourced for community usage',  # Sim2Real protocol (promised)
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'ensure that the robot can provide correct and effective assistance in actual implementation',  # 'implementation' as deployment
    'consideration of code-generation techniques',  # code generation as a topic
    'the DSR implementation does not require additional information',  # method description
    'cross fertilization of software and research results',  # 'software' as a topic
    'we provide a list of open-source SLAM implementations and datasets',  # survey: other people's code
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'tub-rip__cmax_slam': 'yes',  # catkin package (package.xml at the root); the README only links docs/, where roslaunch is used
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'tub-rip__cmax_slam': 'ROS1',  # catkin, roscore/roslaunch in docs/
}
