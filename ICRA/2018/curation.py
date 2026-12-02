"""Hand-reviewed corrections for ICRA 2018, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we present ProSLAM, a lightweight open-source',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'the high coupling between the different software modules',                 # software modules in the motivation
    'foster the development of software for BCI',                               # software development in general, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'nqanh__affordance-net': 'optional',           # ROS Indigo/rospy only for the live depth-camera demo
    'andyzeng__arc-robot-vision': 'no',  # ROS only in the full system, "outside the scope of this repository" (reviewed 2026-12-02)
    'PRBonn__fast_change_detection': 'no',  # catkin only as a build tool (installed with apt), no ROS (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'HKUST-Aerial-Robotics__VINS-Mono': 'ROS1',    # ROS Kinetic; 'rolling shutter' matched the ROS 2 distro 'rolling'
    'nqanh__affordance-net': 'ROS1',               # ROS Indigo
    'crigroup__robotsp': 'ROS1',  # catkin package; README names no version
}
