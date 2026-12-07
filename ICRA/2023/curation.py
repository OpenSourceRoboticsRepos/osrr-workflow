"""Hand-reviewed corrections for ICRA 2023, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'Further details including a github repo and videos about our project, PRL4AirSim',
    r'The full reconstruction pipeline is released to the public as an open-source project',
    r'we present WorldGen - an open source framework', r'in a new open-source large-scale navigation benchmark',
    r'we propose an open-source benchmark suite that aims to close this gap',
    r'This paper presents an open source LiDAR-camera calibration toolbox',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'many open-source hardware and software frameworks for wheeled robots',  # prior work (own CRS sentence still matches)
    'depending on implementation - which indicates a solution will',          # algorithm implementation
    'successfully generated control software',                                # generated controllers
    'the complexity of the control software',                                 # motivation
    'provided in a form of latent code',                                      # latent code
    'feasibility of such algorithms for real-time implementation',            # control implementation
    'The dataset is available at https://www.tu-ilmenau.de/neurob/data-sets-code',  # 'code' only in the URL path
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
    'https://sites.google.com/berkeley.edulsystematiccomparison': 'https://sites.google.com/berkeley.edu/systematiccomparison',  # '/' read as 'l'
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/IRMVLabIPLPE-Depth': 'https://github.com/IRMVLab/PLPE-Depth',  # promised paper; '/' read as 'I'
    'https://github.com/kev-in-ta/12e': 'https://github.com/kev-in-ta/l2e',  # 'l' read as '1'
    'http://github.com/jsford64/jiffy-compression': 'https://github.com/jsford64/jiffy-compression',  # http -> https so repo_root matches
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'PeterFWS__Structure-PLP-SLAM': 'no',  # "does not support using ROS and Docker"
    'auniquesun__ViPFormer': 'dependency',  # Docker only runs a local wandb server
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'ZJUTongYang__seftpp': 'no',  # "will be re-written ... into a ROS package" (not yet) (PDF link, 2026-12-07)
    'RIVeR-Lab__stereovoxelnet': 'optional',  # "ROS Noetic (Optional)"
    'PeterFWS__Structure-PLP-SLAM': 'no',  # "does not support using ROS and Docker"
    'HaojHuang__Edge-Grasp-Network': 'no',  # ROS package listed under Future Updates
    'collinej__reflectance_field_map': 'no',  # ROS integration announced for the future
    'cmower__optas': 'no',  # ROS support moved to the separate optas_ros repository
    'markus-suchi__3D-DAT': 'no',  # the ROS-based recorder is announced for the future
    'UMich-BipedLab__IMOMD-RRTStar': 'optional',  # dependency-free library plus a ROS wrapper
    'IRVLUTD__fewsol-toolkit': 'optional',  # optional AR-tag tracking with ROS
    'Alvinosaur__opa': 'optional',  # ROS and Rviz only to debug model behaviour in 3D
    'NYU-robot-learning__DIME-Models': 'data',  # ROS only in the separate demonstration-collection repositories
    'kev-in-ta__l2e': 'data',  # extraction script for ROS bags
    'ucsdarclab__thread-reconstruction': 'optional',  # promised paper: one ROS node; the reconstruction code runs without ROS
    'vlmaps__vlmaps': 'no',  # ROS only as an axis convention (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
