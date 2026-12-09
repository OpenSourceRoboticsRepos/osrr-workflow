"""Hand-reviewed corrections for ICRA 2024, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we have released Colmap-PCD3, an open-source tool', r'Our open-source approach, CoFRIDA',
    r'is available open-source 1', r'We introduce OpenBot-Fleet, a comprehensive open-source',
    r'We open source all sensor-related resources', r'introduces the open-source framework, GIRA',
    r'As an open-source initiative, RobotPerf', r'OpenAnnotate3D, an open-source',
    r'We open-source our backend', r'We present CloudGripper, an open source',
    r'The simulation pipeline, named Stark .* is made open-source', r'Our method will be open-sourced on GitHub',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'We provide a two-module implementation', 'overall design and implementation of the system',
    'lack of available standardized software frameworks', 'to code up reward functions',
    'real hardware implementations on a quadrupedal robot', 'advancements in hardware and software',
    'open-source autopilot software', 'Ardupilot community', 'distributed implementation of Control Barrier',
    'provide an implementation of information-theoretic', 'can be provided under request',  # code on request only
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}  # typo'd website URL (PDF extraction) -> corrected URL

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/PerceptionRobotique/libPeRbase': 'https://github.com/PerceptionRobotique/libPeR_base',  # underscore lost
    'https://github.com/daniellawson9999/merging-decision-transformer': 'https://github.com/daniellawson9999/merging-decision-transformers',  # final "s" lost
    'https://github.com/PengYu-team/Co-LRIO': 'https://github.com/zhongshp/Co-LRIO',  # the linked repository holds only a README pointing here, where the code is (2026-12-09; cited in Reproducibility of Robotics Research Papers With ROS 2, ref [13])
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'auniquesun__PPT': 'dependency',                 # Docker only to run a local wandb server
    'SamuelSchmidgall__SurgicalGym': 'dependency',   # Isaac Sim container
    'AntoineRichard__OmniLRS': 'no',                 # user Docker image removed; Docker only for CI
    'robokudo__robokudo': 'no',                      # passing mention (external processes in containers)
    'newdexterity__Open-Biomanual-Manipulation-System': 'no',  # README only lists a Docker folder for one device interface (reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'tedhuang96__nirrt_star': 'no',              # ROS deployment is in a separate repo (PNGNav)
    'PerceptionRobotique__libPeR_base': 'no',    # link to a separate ROS repo
    'PhilippAuss__ZS6D': 'optional',             # optional ROS wrapper
    'ApdowJN__Stereo-NEC': 'optional',           # "ROS (optional)" examples
    'leggedrobotics__viplanner': 'optional',     # ROS node for ANYmal deployment
    'force-sight__forcesight': 'optional',       # "Run with ROS" only on the robot
    'rail-berkeley__serl': 'optional',           # ROS only in the robot server
    'robokudo__robokudo': 'optional',            # ROS integration via py_trees / ROS actions
    'AntoineRichard__OmniLRS': 'optional',       # ROS 2 is one of several pixi environments
    'AronCao49__MoPA': 'no',  # promised paper: "ROs" means rare objects
    'nvidia-isaac__nvblox': 'optional',  # core library; ROS 2 through the separate Isaac ROS nvblox (reviewed 2026-12-02)
    'FARAZLOTFI__offroad_autonomous_navigation': 'optional',  # ROS node only to extract the dataset, and a ROS branch (reviewed 2026-12-02)
    'EmilioOlivastri__IPC': 'optional',  # "ROS was used for visualization of the obtained trajectories" (reviewed 2026-12-02)
    'Rory-WeiCheng__dairlib': 'optional',  # an optional ROS integration (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'force-sight__forcesight': 'ROS1',         # rospy/roslaunch; 'ros 2' matched across a line break
}
