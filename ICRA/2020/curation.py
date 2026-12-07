"""Hand-reviewed corrections for ICRA 2020, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'introduces new open-source tools that can be used to evaluate',
    r'we introduce an open source 3D point cloud labeling tool',
    r'We provide an open-source C\+\+ library for real-time metric-semantic',
    r'an open-source framework tailored for efficient multi-contact',
    r'We present an open-source framework that provides a low barrier',
    r'the developed post-processing techniques, are made publicly available',
    r'we present Assistive Gym, an open source',
    r'We will open our source code and dataset',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'integrated in the robot autonomy software',                                # software integration, not a release
    'Open-source software is used to estimate',                                 # someone else's software
    'presents the implementation of a Walking Posture Control',                 # implementation on a robot, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/HaonanPeng/RAVEN': 'https://github.com/HaonanPeng/RAVEN_Neural_Network_Estimator',  # 'RAVEN Neural Network Estimator' split by spaces
    'https://github.com/wliu88/railsemanticgrasping': 'https://github.com/wliu88/rail_semantic_grasping',     # underscores lost
    'http://github.com/ethz-asl/camera_miscalib_detection': 'https://github.com/ethz-asl/camera_miscalib_detection',  # http -> https so repo_root matches
    'https://bitbucket.org/jgrogers/subt': 'https://bitbucket.org/jgrogers/subt_reference_datasets',  # SubT-Tunnel paper (PDF link, 2026-12-07): bitbucket.org/jgrogers/subt is gone; its dataset and code repository is now subt_reference_datasets (same owner)
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'asharakeh__bayes-od-rc': 'planned',  # promised paper: "In the future, I might provide a Docker container"
    'rpng__open_vins': 'no',  # Docker only in a changelog line; the instructions are on the docs site (reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'j96w__6-PACK': 'no',                          # only a tip on turning inference.py into a TF broadcaster
    'loco-3d__crocoddyl': 'optional',  # one of the install options is "With ROS" (a catkin workspace)
    'MIT-SPARK__Kimera': 'optional',  # "ROS-enabled" C++ library; the ROS wrapper is a separate repository
    'NVlabs__DREAM': 'optional',  # a ROS node for online inference; training and offline use need no ROS
    'rpng__open_vins': 'optional',  # has a ROS-free build besides the ROS 1/ROS 2 ones (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'UniBwTAS__apriltags_tas': 'ROS1',  # link from the PDF; the cloned master branch is 'the original ROS 1-only version' (ROS 2 is on the rosx branch)
}
