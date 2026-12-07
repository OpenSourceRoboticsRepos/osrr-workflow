"""Hand-reviewed corrections for IROS 2022, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We present an open source motion planning framework for ROS', r'fully reproducible open-source testing system',
    r'Our solution is an open source, easy to configure tool', r'The system is available as Open-Source material',
    r'Our open-source release includes well-defined interfaces', r'HoloOcean, our open-source marine robotics simulator',
    r'the simulation environment is available at', r'Our method will be made open source',
    r'we present Gazebo Fluids, an open-source extension', r'provided as an open-source package',
    r'benchmark tools used have been made publicly available',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'viable for practical implementation on an aerial vehicle',    # implementation, not a release
    'provided by off-the-shelf simulator software',                # someone else's software
    'successful implementation of a unified reduced order model',  # implementation, not a release
    'carefully-selected open-source ROS implementations',          # other people's code
    'faster frontend processing speed over the ARM-based implementation',  # implementation, not a release
    'to enable the implementation of a wide range of desired admittance',  # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
    'https://githuh.com/jet-uestc/MVA-Net': 'https://github.com/jet-uestc/MVA-Net',  # 'githuh' typo in the abstract
    'https://sites.google.com/berkeley.edu/': 'https://sites.google.com/berkeley.edu/cloudfolding',  # space in the URL
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://www.github.com/hku-mars/LiDAR': 'https://github.com/hku-mars/LiDAR_IMU_Init',  # spaces in the footnote URL
    'https://github.com/versatran01/dso1': 'https://github.com/versatran01/dso',  # footnote digit glued to the URL
    'https://github.com/cpezzato/unbiasedaic': 'https://github.com/cpezzato/unbiased_aic',  # underscore lost
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'patrickhaoy__ptp': 'no',  # only a conda file stored in a docker/ folder (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'semroco__giskardpy': 'optional',  # ROS interfaces are in the separate giskardpy_ros repositories (PDF link, 2026-12-07)
    'CMURoboTouch__Taxim': 'data',  # optional ROS usb-cam driver only to collect tactile images
    'versatran01__dso': 'no',  # "to use DSO interactively without ROS"
    'url-kaist__patchwork-plusplus': 'optional',  # C++/Python library; ROS 2 is one of three example front ends
    'BenBurgessLimerick__DGBench': 'optional',  # an optional ROS control node (reviewed 2026-12-02)
    'xuhao1__TaichiSLAM': 'optional',  # ROS node optional; the demo "does not require ROS" (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'fourier-scan-matcher__fsm-lidar-odometry': 'ROS2',  # now a ROS 2 package; ROS 1 is an older version (reviewed 2026-12-02)
}
