"""Hand-reviewed corrections for IROS 2015, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we provide it as a freely available open-source package',
    r'the Robot Web Tools project has grown tremendously as an open-source community',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'commercially-available solutions in industrial robotics',              # 'available' products, 'software' approach
    'a software system needs to be able to reason about its current state',  # general statement
    'publish-subscribe software middleware',                                 # 'publish' as messaging pattern
    'guidelines to robotics application engineers for creating and integrating software', # programming model
    'compared with another architecture inspired by a commercially available product',     # commercial product
    'provide rapid design and inexpensive implementation',                   # hardware 'implementation'
    'even with modern implementations, which is the correct determination', # other people's implementations
    'previously developed multilateral manipulation software framework',    # no release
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
    'chili-epfl__pyrobots': 'optional',  # link from the PDF; 'integrates with existing middlewares (ROS, naoqi...)', 'ROS TF when available'
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
