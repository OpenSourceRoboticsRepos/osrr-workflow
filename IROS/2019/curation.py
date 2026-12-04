"""Hand-reviewed corrections for IROS 2019, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'By using our open-source uavAP autopilot', r'C-FROST, an open-source C\+\+ interface for FROST',
    r'The framework has been made publicly available together with the simulation environment',
    r'we introduce low-cost and open-source motion capture architecture',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    "performance of the model’s partial implementation",             # implementation, not a release
    'The provided software supports off-the-shelf FITPix',           # describes the software; no release stated
    'customized hardware and software system demonstrates',          # experiments, not a release
    'We provide a proof-of-concept implementation',                  # implementation, not a release
    'transferable to real data implementations',                    # 'implementations' in another sense
    'not enough attention is given to the implementation details',   # motivation
    'A custom-made visualization software was developed',            # no release stated
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
    'https://llgithub.com': 'https://github.com/MoonBlvd/tad-IROS2019',  # 'https:llgithub.comlMoonBtvdltad-IROS2019' ('/' read as 'l')
    'https://github.com': 'https://github.com/AnshanTJU/FILD',            # 'github.comlAnshanTJU/FILD' ('/' read as 'l')
    'http://flightgoggles.mit.edu': 'https://github.com/mit-aera/FlightGoggles',  # site is down; the project's repository
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'anwesanpal__DEDUCE': 'data',                 # rosbag recordings from the robot
    'jhu-lcsr__costar_plan': 'optional',  # ROS only for the robot experiments; the learning examples need none (reviewed 2026-12-02)
    'PRBonn__refusion': 'no',  # catkin only as a build tool (installed with apt), no ROS (reviewed 2026-12-02)
    'aashi7__NearCollision': 'optional',  # an optional "Implementing in ROS" section (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'mit-aera__FlightGoggles': 'ROS1',            # README just says 'ROS'; catkin packages
}
