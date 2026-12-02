"""Hand-reviewed corrections for ICRA 2022, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we present HoloOcean, an open source underwater simulator', r'We release GRiD as an open-source library',
    r'Code is open sourced at https://handover-sim', r'ComOpT is an open-source research tool',
    r'This paper develops open-source, modular, and readily available LiDAR-based lifelong mapping',
    r'Autonomous Exploration Development Environment is an open-source repository',
    r'We also built an open-source and lightweight simulation pipeline',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'teams were tasked to develop software systems',                  # challenge description
    'validate the simulation comparing to hardware implementations',  # hardware experiments
    'real-time and real-world DMPC implementations nontrivial',       # control implementation
    'impediments to users of open robotics systems',                  # user study of others' tools
    'shared skill implementations',                                   # prior work
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/YufengYuan/ur5_async_r1': 'https://github.com/YufengYuan/ur5_async_rl',  # 'l' read as '1'
    'https://github.com/sisl/MultiAgentVariationalOcclusionInferenc': 'https://github.com/sisl/MultiAgentVariationalOcclusionInference',  # last letter cut
    'https://github.com/hku-mars/r31ive': 'https://github.com/hku-mars/r3live',  # 'l' read as '1'
    'https://github.com/luyh20IFGC-GraspNet': 'https://github.com/luyh20/FGC-GraspNet',  # '/' read as 'I'
    'https://github.com/ASU-APG': 'https://github.com/ASU-APG/Targeted-Physical-Adversarial-Attacks-on-AD',  # space after 'ASU-APG/'
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'Owen-Liuyuxuan__visualDet3D': 'no',  # promised paper: only a link to an external cookbook for using it in ROS
    'jedeschaud__ct_icp': 'optional',  # "can be run with ROS, but also as an independent library" (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
