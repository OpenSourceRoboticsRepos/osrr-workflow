"""Hand-reviewed corrections for IROS 2023, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We also contribute an open-source Julia library', r'Our open-source library offers model generation',
    r'an open-source Simulation Framework for Electroactive Robotic Sheet',
    r'simulation benchmark that will be made publicly available', r'which is published as open source',
    r'we propose a IHM capable gripper platform that is open-source', r'We have developed an open-source virtual reality testbed',
    r'we developed an open-source virtual testbed', r'T-Top is made available as an open source platform',
    r'we have developed an open-source library that facilitates', r'We also release an open-source library for generating tag families',
    r'the full simulation model of the robot is released as open-source',
    r'We have packaged all methods and evaluations metrics and made them publicly available',
    r'Find code and videos at',                   # no availability word
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'the implementation of readily available SLAM and path planning solutions',  # other people's code
    'largely unresolved in previous implementations',              # other people's code
    'present its implementation on a commercially-available',      # implementation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
    'https://qithub.com/dianveHuanq/RobPMEPASNN': 'https://github.com/dianyeHuang/RobPMEPASNN',  # PDF extraction: 'qithub', 'dianveHuanq'
    'https://elevenjiang1.github.io/ObjectlnHand-Dataset/': 'https://elevenjiang1.github.io/ObjectInHand-Dataset/',  # 'l' for 'I'
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/arc-1/mort': 'https://github.com/arc-l/mort',  # promised paper; 'l' read as '1'
    'https://github.com/theresejoseph/Trajectory_': 'https://github.com/theresejoseph/Trajectory_Tracking_via_MCAN',  # space in the URL
    'https://github.com/sunhan1997/PaneIPose': 'https://github.com/sunhan1997/PanelPose',  # 'I' for 'l'
    'https://github.com/dami23IWREG.sar_KD': 'https://github.com/dami23/WREG_Self_KD',  # PDF extraction; the owner's repo for this paper (Self-Knowledge Distillation)
    'https://github.com/AlexSunNiklReDC': 'https://github.com/AlexSunNik/ReDC',  # '/' read as 'l'
    'https://github.com/lixiaoyu20001P0Iy-MOT': 'https://github.com/lixiaoyu2000/Poly-MOT',  # '/' read as '1', 'Poly' as 'P0Iy'
    'https://github.com/Arena-Rosnav': 'https://github.com/Arena-Rosnav/arena-rosnav',  # organization only (as in IROS 2025)
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'xubo92__async-mahrl': 'dependency',  # only a link to ai2thor-docker for running the simulator headless
    'prime-slam__evolin': 'dependency',  # the evaluated algorithms are Docker-packed in a separate repository
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'hsp-iit__rl-icub-dexterous-manipulation': 'no',  # only 'pip install catkin_pkg'
    'srl-ethz__detectron-realsense': 'no',  # uses imagezmq; the ROS 2 version moved to the RAPTOR codebase
    'dblanm__qdp_srl': 'optional',  # custom ROS node only for the real Franka robot
    'zhujunli1993__SwinDePose': 'optional',  # "To infer pose for ROS manipulation system"
    'dianyeHuang__RobPMEPASNN': 'optional',  # ROS bridge scripts next to the algorithms
    'elevenjiang1__ObjectInHand-Dataset': 'data',  # dataset saved as rosbags
    'HKUST-Aerial-Robotics__MonoLaneMapping': 'data',  # rosbag/ folder of validation recordings
    'yizhuoyang__AV-PedAware': 'data',  # promised paper: "All the data is collected by ROS system" (reviewed 2026-12-02)
    'hisashiishida__SDF_based_assistance': 'optional',  # ROS only for depth and image recording (reviewed 2026-12-02)
    'MIT-SPARK__Kimera-Multi-Data': 'data',  # dataset of rosbags (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
