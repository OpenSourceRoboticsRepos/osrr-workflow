"""Hand-reviewed corrections for IROS 2026, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'LOTUSim, an open-source, real-time maritime simulator', r'released as an open-source ROS 1/2 package',
    r'The design will be open-sourced on the project website', r'The open-source project can be found at',
    r'More information and open-source materials are available', r'we present a novel open-source continuum robot design',
    r'firmware of MVP-Tac are open-sourced', r'The full pipeline is open-source',
    r'We release an open-source ROS2 stack', r'hand models and is open-sourced',
    r'We present PropHand, an open-source', r'our open-source benchmark, CognitiveDroneBench',
    r'We release GRACE as an open-source toolkit', r'RIX has been released as a public open-source project',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'prevent their simultaneous implementation',              # control 'implementation', not code
    'enabling easy implementation and evaluation in future research',  # dataset paper (A2RL Vmax)
    'We provide implementation and evaluation for off-the-shelf',      # baseline evaluation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'http://github.com/HITSZ-NRSL/RefineNet': 'https://github.com/HITSZ-NRSL/RefineNet',  # http -> https so repo_root matches
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'jorge-a-mendez__llm-pddlstream': 'dependency',  # Drake installed through its Docker image
    'samirahuber__humembr': 'dependency',            # pgvector database container
    'TUM-AVS__chat2scenic': 'dependency',            # Milvus vector database (Docker Compose)
    'fitz0401__tasc': 'no',                          # AM_I_DOCKER environment variable only
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'edfrag__command-behavior-consistency': 'data',  # dataset recorded on a ROS 2 robot; the code does not use ROS (fulltext_code, reviewed 2026-12-14)
    'ExistentialRobotics__oren': 'optional',  # ROS 2 mapping node besides the standalone pipeline (fulltext_code, reviewed 2026-12-14)
    'kappel__qdtraj_public_source_code': 'optional',  # ROS 2 only for deployment; simulation runs without it
    'Jonathan-Twz__tensegrity-gelfoot': 'optional',   # "ROS dependencies (optional)" for the arm and F/T sensor
    'Zolkin1__robot_rl': 'optional',                  # "ROS2 is NOT a dependency"; only for hardware transfer
    'fitz0401__tasc': 'optional',                     # ROS 2 / moveit_servo only for real-robot teleoperation
    'RoboWorkshop__rl_for_curobo': 'optional',        # ROS only in the asynchronous mode and on hardware
    'Sequor-Robotics-Research__RVN-Bench': 'no',      # ROS occupancy-map file format only
    'Janus117__NeuroSymbolicLand': 'optional',  # a ROS 2 implementation in a subfolder besides the core (reviewed 2026-12-02)
    'safe-rl-qp__safe-rl-qp-mc-rtc-superbuild': 'optional',  # build variants with and without ROS (reviewed 2026-12-02)
    'CoMMALab__McVAMP': 'optional',  # an optional ROS 2 listener script (page_code repository, reviewed 2026-12-02)
    'MIT-SPARK__Hydra': 'optional',  # the ROS code moved to a separate repository (page_code repository, reviewed 2026-12-02)
    'sparolab__RadLoc': 'optional',  # ROS 1/ROS 2 SLAM applications besides the core (page_code repository, reviewed 2026-12-02)
    'Adamhu1__ColoACT_code': 'optional',  # ROS 2 nodes besides the core, installed separately (page_code repository, reviewed 2026-12-02)
    'qdigvla__Q-DIG': 'no',  # ROS only as the source of a robot description (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'ExistentialRobotics__oren': 'ROS2',  # ROS 2 node; ROS 1 only as the format of the original dataset (reviewed 2026-12-14)
    'MIT-SPARK__Hydra': 'ROS2',  # ROS 2 by default; ROS 1 archived (page_code repository, reviewed 2026-12-02)
}
