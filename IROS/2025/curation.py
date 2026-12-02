"""Hand-reviewed corrections for IROS 2025, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'The open-source project can be found', r'Our open-source project page can be found',
    r'By open-sourcing the dataset, tools, and models', r'Our open-source system operates faster',
    r'We make our method available in the open-source robotics toolkit, Drake',
    r'Duke Humanoid, an open-source', r'Co-designed, open-source VBTS and MBTS', r'Q8bot 2, an open-source',
    r'introduces an open-source framework for optimizing topology',
    r'Our project, along with our dataset, has been open-sourced in the form of ROS package',
    r'Our method will be open-sourced for community benefit', r'We open-sourced our methods on GitHub',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = ['open-source 3D graphics software (Blender)',   # someone else's software
                         'Videos and implementation details are available']  # implementation details, not code

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}  # typo'd website URL (PDF extraction) -> corrected URL

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/ami-iit/paper_guo_2025_iros_human_kinematics_prediction': 'https://github.com/ami-iit/paper_guo_2025_iros_neural_kinematics_prediction',  # repo since renamed (iros_human_ -> iros_neural_)
    'https://github.com/Arena-Rosnav': 'https://github.com/Arena-Rosnav/arena-rosnav',  # organization only
    'https://github.com/Amos-Chen98/neo-plannerVideo': 'https://github.com/Amos-Chen98/neo-planner',  # 'Video:' label glued to the URL
    'https://github.com/gistailab/JSL': 'https://github.com/gist-ailab/JSL',
    'https://github.com/sai-krishnaghanta/3DS-SLAM': 'https://github.com/sai-krishna-ghanta/3DS-SLAM',
    'http://github.com/PathPlanning/MPPI-Collision-Avoidance': 'https://github.com/PathPlanning/MPPI-Collision-Avoidance',  # http -> https so repo_root matches
    'https://github.com/knu-citac/HierarchicalQA': 'https://github.com/knu-citac/Hierarchical_QA',  # underscore lost
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'huangyanh__ADNet': 'no',              # leftover Ultralytics README (Docker Hub badge/link)
    'Gary3410__eif_unknown': 'planned',    # TODO: "Provide a Dockerfile for installation"
    'IRMVLab__EgoLoc': 'no',  # promised paper: AM_I_DOCKER environment variable only
    'mihdalal__neuralmotionplanner': 'planned',  # "we will soon be releasing ... dockerfiles" (reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'wujiazheng2020a__hyper_graph_ros': 'no',  # "HyperGraph ROS" is the authors' own OS, not ROS
    'StanfordASL__oscbf': 'no',                # ROS 2 hardware code is in a separate repo
    'nubot-nudt__LuSeg': 'no',                 # passing mention: simulator supports ROS
    'shadynasrat__RDMM': 'no',                 # badge + TODO "ROS2 integration" only
    'TATP-233__DISCOVERSE': 'optional',        # ROS only for the optional hardware extra
    'hku-mars__GS-SDF': 'optional',            # "not relies on ROS"; ROS only for visualization
    'iBims1JFK__gait_in_eight': 'optional',    # ROS frontend only for on-robot experiments
    'APRIL-ZJU__learn-to-calibrate': 'data',   # rosbag input data
    'GreatenAnoymous__RGBTrack': 'no',  # promised paper: only points to Isaac ROS for a ROS version
    'HorizonRobotics__GeoFlowSlam': 'optional',  # promised paper: "## ROS (optional)" examples inherited from ORB-SLAM3
    'HITSZ-MAS__STORM': 'optional',  # promised paper: ROS only for the data-loading node (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'Faryal-Batool__ImpedanceGPT': 'ROS2',     # 'kinetic energy' matched ROS1 Kinetic
    'Taekmino__LaC': 'ROS1',                   # 'rolling' matched ROS2 Rolling
    'SJTU-ViSYS-team__avoid-mpc': 'ROS1',      # ROS 2 only as a TODO
    'ivanacollg__sonar_camera_reconstruction': 'ROS1',  # the ROS 1 version; ROS 2 is a separate repository (reviewed 2026-12-02)
}
