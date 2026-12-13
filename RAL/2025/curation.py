"""Hand-reviewed corrections for RAL 2025, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'implemented as an open-source extension to the widely adopted g2o',
    r'Our project has been open-sourced as a ROS package',
    r'Related files and methods are open-sourced at GitHub repository',
    r'we provide an open-source C\+\+ toolbox',
    r'We open-source the approach and generated designs',
    r'Our method will be made open source',
    r'our open-source Spline-FRIDA approach',
    r"OpenAUV's portability, cost-effectiveness, and open-source framework",
    r'This is a powerful and accessible open-source tool',
    r'introduces LAMM, an open-source framework',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'implementations based on imitation learning',                                # other work, not a release
    'ray-tracing method implemented in WireX software',                           # someone else's software
    'Implementation details, discussion, and further',                            # implementation details in the letter
    'Loop Closure using Shared Latent Code',                                      # "latent code"
    'demonstrate the successful implementation and verification',                 # control implementation, not a release
    'and the implementation of detachable mechanisms',                            # mechanical implementation (OMEGA)
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'MichaelWangGo__StereoMamba': 'no',  # only names the CUDA base image used; no Docker instructions
    'Equinoxxxxx__SPN': 'no',  # 'docker' only in a link anchor to Grounded SAM's install-without-docker section
    'Zhefan-Xu__NavRL': 'dependency',  # Docker only for the Isaac Sim container
    '520xyxyzq__3DGS-CD': 'dependency',  # Docker only as nerfstudio's image
    'hubernikus__obstacle_aware_damping': 'no',  # only names a docker_scripts folder for the robot experiments; no Docker instructions
    'TongxingJin__TXTLCD': 'dependency',  # Docker only for the third-party OCR module (AttentionOCR)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'OstermD__EAIK': 'no',  # ROS only in links: the URDF format on wiki.ros.org and the IKFast tutorial it compares with
    'fly-pigTH__EquiMus': 'no',  # 'kinetic' only in 'kinetic energy'-like wording; MuJoCo framework
    'santoshrajkumar__kq-lmpc-quadrotor': 'optional',  # 'PX4/ROS2 ready': deployment option, not required
    'Woodenonez__DyObAv_MPCnEBM_Warehouse': 'optional',  # ROS 2/Gazebo on a separate branch and repository
    'resuldagdanov__robot-learning-human-trust': 'no',  # ROS only in a video caption
    'cvg__FrontierNet': 'no',  # says a separate (e.g. ROS) implementation would be needed
    'efc-robot__MR-COGraphs': 'data',  # ROS only for rosbag data; the ROS wrapper is a separate repository
    'andreschreiber__CHUNGUS': 'optional',  # the ROS/Gazebo code can be skipped
    'edvinmandrejev__Pi-MPPI': 'optional',  # ROS only for a plotting/visualization launch file
    'UMich-CURLY__LatentBKI': 'optional',  # ROS optional, only to visualize the map in RViz
    'priban42__temporal_pose': 'optional',  # a ROS package only for qualitative evaluation
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'KirillMouraviev__PRISM-TopoMap': 'ROS1',  # ROS 2 version only announced
    'Unsigned-Long__iKalibr': 'ROS1',  # docs build on ROS Noetic
}
