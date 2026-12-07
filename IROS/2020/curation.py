"""Hand-reviewed corrections for IROS 2020, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we also open source the complete project', r'we introduce an open-source simulation environment providing support',
    r'PDRA is available to the community under an open-source license', r'provide open-source methods and data',
    r'we propose an open source toolkit: robo-gym', r'we introduce BARK, an open-source behavior benchmarking',
    r'These algorithms together with the evaluation tools and the VCU-RVI dataset are made publicly available',
    r'We also release an open-source library for creating and training differentiable',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'we provide the community with feedback about implementation',   # implementation, not a release
    'there are implementation issues',                               # 'implementation' in another sense
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
    'http://www.xinshuoweng.com/projects/AB3DMOT': 'https://github.com/xinshuoweng/AB3DMOT',  # site is down; the project's repository
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'jr-robotics__robo-gym': 'no',  # Docker only in a note about Dockerfiles of old commits (reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'CenekAlbl__mvus': 'no',  # "kinetic energy" (a regularization), not ROS Kinetic (PDF link, 2026-12-07)
    'ivipsourcecode__dxslam': 'no',               # ROS version is in a separate repo (dxslam_ros)
    'xinshuoweng__AB3DMOT': 'no',                 # ROS version is someone else's separate repo
    'uzh-rpg__vilib': 'optional',                 # CUDA library; ROS node is an add-on
    'SBPL-Cruz__perception': 'optional',          # ROS only to run on a robot; Docker for the rest
    'nasa__mosaic': 'optional',  # middleware that can route to "existing computational resources (e.g. ROS packages)" (reviewed 2026-12-02)
    'RWTHVision__2D_lidar_person_detection': 'optional',  # Python package with an example ROS node (reviewed 2026-12-02)
    'thomasweng15__cloth-segmentation': 'optional',  # ROS code only to execute grasps on the robot (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'StanfordVL__JRMOT_ROS': 'ROS1',              # README just says 'ROS'; catkin package
    'SBPL-Cruz__perception': 'ROS1',              # catkin packages, kinetic
}
