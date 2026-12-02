"""Hand-reviewed corrections for IROS 2016, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'HPP is an open-source answer', r'We also provide an open source library entitled epic',
    r'this paper presents a novel open-source millirobot', r'The open-source platform aims to provide both a communal environment',
    r'are provided as an open-source, extendable package', r'This paper presents OpenSwarm, a lightweight easy-to-use open-source',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'fast lock/release mounting system',                                   # 'release' as a mechanism
    'A simulation is provided demonstrating the successful implementation', # control 'implementation'
    'availability of complex software models',                             # general statement
    'applied to several publicly available ROS repositories',              # other people's repositories (HAROS itself not released in the abstract)
    'built upon the Raven-II open source surgical robot',                  # someone else's robot software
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
    'kylewray__epic': 'no',  # ROS support only planned ("intends to support ... ROS") (reviewed 2026-12-02)
    'darwinlau__CASPR': 'optional',  # ROS only to visualise models in RViz (CASPR-RViz) (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
