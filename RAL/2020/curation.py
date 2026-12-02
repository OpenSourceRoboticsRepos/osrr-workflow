"""Hand-reviewed corrections for RAL 2020, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We present an open-source framework for developing optimal leg designs',
    r'We propose an open-source spatiotemporal calibration framework',
    r'the entire system is made open source on GitHub',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'Numerical simulations by COMSOL',                    # commercial simulation software
    'within standard factor graph software',             # someone else's library
    'wide variety of designs, morphologies and implementations',  # related work
    'example implementations to characterize a variety of robot end-effectors',  # protocols, data sets and test designs
    'additional implementation details can be found at',  # details, not code (the EMPPI page has no code link)
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://sites.google.com/view/': 'https://sites.google.com/view/panoptic-mope'}  # space inside the URL

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/Chenyang-Lu/semantic-foregroundinpainting': 'https://github.com/Chenyang-Lu/semantic-foreground-inpainting',  # hyphen lost at a line break
    'https://github.com/ethliup/SelfDeblurhttps': 'https://github.com/ethliup/SelfDeblur',  # URL repeated without a space
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'dougsm__egad': 'no',                       # a Singularity container ('similar to Docker'), not Docker
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'jhu-lcsr__good_robot': 'optional',         # ROS only for image collection on the real UR5; simulation runs on CoppeliaSim
    'KleinYuan__RGGNet': 'no',  # promised paper: "extend this to some ... ROS node. Do it on your own"
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
