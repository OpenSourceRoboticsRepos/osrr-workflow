"""Hand-reviewed corrections for IROS 2021, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we present Robofleet, a lightweight open-source system', r'available via open source release',
    r'firmware are available open-source', r'This paper introduces HOPPY, an open-source',
    r'this paper proposes an open-source fiducial-based', r'fastest open-sourced SLAM systems',
    r'benchmarking tool for integrating new datasets', r'iGibson 1\.0 is open-source',
    r'implemented under the Robot Operating System \(ROS\), and it is publicly available',
    r'The benchmark environment and our method are open-sourced', r'The algorithm is open-sourced',
    r'we present Kalibrot, an open source Matlab package',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'evaluated with an implementation on board a MAV',            # implementation, not a release
    'implemented on open source robot audition software HARK',    # someone else's software
    'We describe the implementation of our system, share lessons', # paper outline
    'shared content encoder and fixed style code',                # 'style code' (latent), not software
    'we provide an easy-to-follow structure and implementation of a robot avatar',  # implementation, not a release
    'algorithms whose codes are publicly available',              # other people's code
    'We make a bare-metal implementation of XRCE-DDS',            # implementation, not a release
    'we still lack the software tools',                           # 'software' in the motivation
    'a small number of openly available implementations have stood out',  # other people's code (comparison)
    'we provide the implementation of an incremental replanning algorithm',  # implementation, not a release
    'We describe an implementation of this algorithm',            # implementation, not a release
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
    'Kitware__pyLiDAR-SLAM': 'data',  # reads individual rosbags without a ROS installation
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
