"""Hand-reviewed corrections for RAL 2026, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we develop Marble, an open-source QPCC solver',
    r'an open-source reinforcement learning environment and benchmark',
    r'We present GHOST: an open-source VR teleoperation system',
    r'a modular and open-source architecture designed to enable',
    r'We propose a lightweight open-source, odometry-agnostic',
    r'POMDAR provides an open-source, standardized',
    r'we develop an open-source library, Kernel-SDF',
    r'An open-source version of EllipseLIO will be made available',
    r'We present DarkQA, an open-source benchmark',
    r'We plan to release NeuroMesh as an open-source framework',
    r'is released as an open-source repository',
    r'we introduce 3D Cal, an open-source library',
    r'We introduce OpenCDA-MARL, an open-source extension',
    r'is publicly available through the Python-based simulation package UAIBot',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'the original implementation is cumbersome',                                  # someone else's implementation
    'is an open-source software framework often utilised in robotics',            # ROS itself, not the paper's code
    'prohibitively expensive for CPU-based implementations',                      # motivation, not a release
    'provided to facilitate practical implementation',                            # control implementation, not a release
    'In most implementations, 3DGS maintains',                                    # other work, not a release
    'achieves energy efficiency and implementation simplicity',                   # design, not a release
    'Our dataset and code are available upon request',                            # only on request
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://tensegrity.yale.edu': 'https://tensegrity.yale.edu/software-overview/control'}  # the home page links code only from subpages; the control stack (planning, control) is the main repo

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'NorwegianSmokedSalmon__LiDAR-VGGT': 'dependency',  # Docker only for an outside image (lemon-mapping:fastlio) that runs FAST-LIO on raw bags
    'radar-lab__OpenCDA-MARL': 'no',  # Docker only in the acknowledgements ("for Docker support"); its Dockerfiles are in dependencies/docker/
    'ut-dragon-lab__aerial_lab': 'no',  # only a .dockerignore in the file tree
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'NHirose__Learning-to-Drive-Anywhere-via-MBRA': 'optional',  # ROS node is one of two deployment options (FrodoBots SDK is the other)
    'NorwegianSmokedSalmon__LiDAR-VGGT': 'data',  # ROS only for reading the datasets' ROS bags
    'decargroup__gvi_ws': 'data',  # ROS only for the folder of raw ROS bags from the experiments
    'hhhhhli__DLODepth': 'optional',  # a separate "ROS2 implementation" section; the main pipeline is a Python server
    'proroklab__team-prompting': 'optional',  # ROS 2 only for the real-robot deployment (page_code repository, reviewed 2026-12-02)
    'utiasSTARS__geodex': 'optional',  # Python library; ROS 2 Nav2 planner and MoveIt 2 plugin as separate packages
    'jlblancoc__nanoflann': 'no',  # header-only library; ROS only as a distribution channel (vendor package builds)
    'ut-dragon-lab__aerial_lab': 'optional',  # ROS only to generate the URDF with xacro
    'LTU-RAI__InLiER': 'optional',  # ROS 2 nodes as one of several front-ends
    'Kuntz-Lab__bendier': 'no',  # ROS only named as a possible integration
    'marmotlab__ORION': 'optional',  # ROS 2 deployment in a separate repository
    'chart-research__g-mapp': 'optional',  # ROS 2 one of several setups in docs/setup.md
    'aalto-intelligent-robotics__EGG': 'data',  # ROS bags as input data
    'DominikUrbaniak__obst-avoid-dmp-pi2': 'optional',  # ROS 2 only for the pick-and-drop simulation part
    'robotics-upo__gaussian-rio-cpp': 'optional',  # README: 'ROS (optional)'
    'Zolkin1__robot_rl': 'optional',  # README: 'ROS2 is NOT a dependency of this project' (hardware transfer only)
    'uzh-rpg__learning_on_the_fly': 'optional',  # ROS Noetic in the conda environment only for hardware integration
    'LTU-RAI__opt-key': 'optional',  # a ROS 2 wrapper
    'ZhichengSong6__FLORES': 'optional',  # ROS 2 control only for Sim2Real deployment on the robot
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'ChemStud24__tensegrity': 'ROS1',                              # catkin package (rospy/roscpp); README names no version
    'NHirose__Learning-to-Drive-Anywhere-via-MBRA': 'ROS1',        # deployment node imports rospy
    'utiasSTARS__geodex': 'ROS2',  # 'kinetic' only in 'kinetic-energy metric'
}
