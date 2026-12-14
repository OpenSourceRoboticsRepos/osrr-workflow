"""Hand-reviewed corrections for ICRA 2026, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we propose RealMirror, a comprehensive, open-source', r'efficacy of our opensource package, Psychic',
    r'We have open-sourced the entire project', r'We open-source our planner',
    r'We present multipanda_ros2, a novel open-source', r'we open-source a robotic manipulation training library',
    r'Our open-source framework is available at', r'Our open-source tools and annotated dataset',
    r'we introduce an open-source custom-built simulator', r'The entire system is fully reproducible and open-sourced',
    r'we introduce an open-source simulation benchmark', r'UCA-SLAM is open-sourced',
    r'our open-source simulation environment', r'STLcBOT Planner will be released as an open-source package',
    r'Open-source resources and project updates are available', r'we open-source image templates',
    r'We also open-source a simulation benchmark', r'We also present I-FailSense, an open-source',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'presents the design, implementation, and validation of a comprehensive',  # paper outline
    'We provide an implementation in assistive robotics',                     # implementation, not a release
    'susceptible to failures such as software crashes',                       # 'software' in the motivation
    'existing factor graph-based software libraries',                         # someone else's software
    'We discuss an implementation of this algorithm',                         # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://sites.google.com/bigraspformer': 'https://sites.google.com/view/bigraspformer'}  # '/view' lost

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/NightwatchFox11/DMTrack': 'https://github.com/Nightwatch-Fox11/DMTrack',  # promised paper; hyphen lost (same owner as CGTrack)
    'https://github.com/BACKAI/Latent-RAG': 'https://github.com/BACKAI/Latent-RAG_ICRA26',  # repo since renamed (same owner)
    'https://github.com/amirbelder/-Placement-Aria': 'https://github.com/amirbelder/-Placement-Aria---Benchmark-for-Egocentric-Placement-Assistance',  # em dash cut the URL
    'https://github.com/lucywang720/MOVE5': 'https://github.com/lucywang720/MOVE',  # footnote digit glued to the URL
    'https://github.com/smartslab': 'https://github.com/smartslab/Color-Pair-Guided-Zero-Shot-6D-Pose',  # space after 'smartslab/'
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'KIT-IRS__Roberto': 'yes',  # README runs the workspace in its own container (container/Dockerfile) with Podman (fulltext_code, IEEE PDF, reviewed 2026-12-14)
    'boschresearch__GRACE': 'dependency',  # two learned baseline planners run in Docker images (fulltext_code, reviewed 2026-12-14)
    'robotics-upo__mr-radio-localization': 'planned',  # "COMING SOON: ... docker images" (PDF link, 2026-12-07)
    'rirolab__DiSPo': 'no',                          # "tested ... with docker environment": no instructions
    'RobotControlStack__robot-control-stack': 'no',  # "installed on your system/conda/docker": passing mention
    'shaoyifei96__Symskill': 'no',                   # Docker section is inside an HTML comment
    'priyasundaresan__homer': 'no',                  # only lists a docker/ folder in the file tree
    'autofocus-il__autofocus-il': 'dependency',      # Docker only for the third-party bridge_data_robot server
    'NJU-R-L-Group-Embodied-Lab__lavira-code': 'no',  # only a ticked checklist item, no Docker instructions (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'denglinc__legged_estimation': 'optional',  # standalone C++17 core; ROS 2 Jazzy plugin optional (fulltext_code, reviewed 2026-12-14)
    'robot-learning-freiburg__real2gen': 'no',       # catkin_pkg only as a setuptools workaround
    'RobotControlStack__robot-control-stack': 'no',  # describes itself as ROS-free
    'YanjieZe__GMR': 'no',                           # link to a robot vendor's ROS repo in the license list
    'hhcaz__e2vla': 'no',                            # "something like roscore": comparison only
    'amathislab__Kinesis': 'no',                     # incidental match in a data citation
    'LIAS-CUHKSZ__SonarSweep': 'data',               # rosbag recording to build the dataset
    'hungdche__MUSE': 'data',                        # dataset shipped as ROS 1 bags
    'jackzhy96__dvrk_multimodal_data_collection': 'data',  # ROS bag recording tool for the dataset
    'Debojit-D__Consensus-DS': 'optional',           # ROS 1 only in the hardware scripts
    'SimonSchwaiger__otas': 'optional',              # extra ROS 2 node for real-time mapping
    'URLab-Sim__UnrealRoboticsLab': 'optional',      # ROS 2 bridge is one of several interfaces
    'ogpoyrazoglu__cuniform_sampling': 'optional',   # ROS 2 only for real-world deployment
    'johnzhang3__mujoco_mpc_deploy': 'optional',     # ROS only to read OptiTrack poses
    'Antus8__WatchDog': 'optional',                  # ROS 1 packages for the robot; models run without ROS
    'capy8ra__Tactile-Navigation': 'optional',       # ROS 2 only to drive the Stretch robot
    'arpg__CU-Multi': 'data',  # dataset: ROS topics and conversion to ROS 1/ROS 2 bags (reviewed 2026-12-02)
    'tkkim-robot__safe_control': 'optional',  # Python library; ROS 2 only in the separate hardware-experiment repositories (reviewed 2026-12-02)
    'everydayvla__EveryDayVLA': 'optional',  # ROS only for the real ALOHA path (page_code repository, reviewed 2026-12-02)
    'autoinspection-classification__GaugeFailClassification': 'optional',  # ROS only for real-time deployment (page_code repository, reviewed 2026-12-02)
    'ethz-mrl__OKVIS2-X': 'optional',  # "Optional: you can use this package as part of a ROS2 workspace" (page_code repository, reviewed 2026-12-02)
    'NVlabs__COMPASS': 'optional',  # ROS 2 only for deployment (page_code repository, reviewed 2026-12-02)
    'DAIRLab__dairlib': 'optional',  # ROS only as a build variation (page_code repository, reviewed 2026-12-02)
    'thu-uav__JuggleRL_train': 'optional',  # the deployment ROS package is a separate repository (page_code repository, reviewed 2026-12-02)
    'LimJiyu99__crisp-robot-behavior': 'no',  # ROS 2 only in a note about pytest plugins (page_code repository, reviewed 2026-12-02)
    'kelthuzadyl__ObAct': 'no',  # ROS listed among what the repository does not include (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'cviss-lab__3dgs-holoinspector': 'ROS1',  # Unity app talks to a ROS master through ROS-TCP-Connector (fulltext_code, IEEE PDF, reviewed 2026-12-14)
    'aralab-unr__Autonomous-Balloon': 'ROS2',  # ROS 2 Humble, ament packages; ROS 1 inferred from ordinary words (fulltext_code, IEEE PDF, reviewed 2026-12-14)
    'LanWu076__disflow_ros2': 'ROS2',  # the ROS 2 port; ROS 1 named only as the original version (reviewed 2026-12-14)
    'robotics-upo__DB-TSDF': 'ROS2',                 # ROS 1 named only as the format of a downloaded dataset
    'ivanacollg__stereosonar_camera_mapping': 'ROS1',  # the ROS 1 version; ROS 2 "coming soon" (reviewed 2026-12-02)
    'namwob44__Psychic': 'ROS1',  # a catkin package (reviewed 2026-12-02)
    'sparolab__GSAT_Traversability': 'ROS1',  # catkin workspace (page_code repository, reviewed 2026-12-02)
}
