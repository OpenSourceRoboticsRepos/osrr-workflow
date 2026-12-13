"""Hand-reviewed corrections for RAL 2024, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'The method will be published as an open-source library', r'implemented in the widely-used robotics frameworks ROS and ROS2, and are open-sourced',
    r'we have open-sourced our method, promoting collaboration', r'which we provide as open-source package',
    r'We further provide an open-source simulation environment', r'Our method has been open-sourced on GitHub',
    r'Our approach will be open-sourced for community benefit', r'Our pure Python-based simulation platform is publicly available',
    r'we propose an open-sourced drone simulation platform', r'We contribute CodeBotler, an open-source',
    r'we present SHENRON, an open-source framework', r'We introduce RAMP, an open-source robotics benchmark',
    r'we introduce Swarm-SLAM, an open-source C-SLAM system', r'All the work presented here is open-source, including models',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'EPVelasco__VisualServoing_NMPC': 'dependency',  # the NMPC runs inside another repository's Docker image (acados/casadi)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'Garyandtang__GMPC-Tracking-Control': 'optional',  # "Python-based and ROS-free"; ROS Melodic only on the physical robot
    'QVPR__aarapsiproject': 'no',  # the ROS pipeline is in other repositories
    'rvp-group__mad-icp': 'no',  # ROS listed under 'What is missing?'
    'tub-rip__visual_stabilization': 'data',  # output dataset in rosbag format
    'MIT-SPARK__Clio': 'optional',  # README gives instructions with and without ROS
    'uwgraphics__MotionComparator': 'no',  # ROS 2 bags only a to-do item
    'sparolab__solid': 'optional',  # C++/Python library (PyPI); ROS 1 and ROS 2 integration packages
    'marmotlab__large-scale-DRL-exploration': 'no',  # the ROS planner is a separate repository
    'IMRCLab__col-trans': 'optional',  # a ROS 2 package alongside the main code
    'tii-racing__drone-racing-dataset': 'data',  # ROS 2 bags of the dataset
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'charleshamesse__dvi-mapping-system': 'ROS1',  # tested with ROS Noetic; ROS 2 only as a plan ("In the future, we plan to implement a ROS2 compatible version")
    'ethz-asl__terrain-navigation': 'ROS1',  # ROS 2 support is in a separate repository
    'fatemeh-rastgar__PRIEST': 'ROS1',  # ROS 2 only as a wished-for contribution
}
