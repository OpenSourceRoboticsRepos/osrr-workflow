"""Hand-reviewed corrections for TRO 2025, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'The framework is open-sourced and suitable for both single-agent',  # SlideSLAM
    r'incorporates an open-accessible simulation toolbox',  # soft continuum robot simulation toolbox
    r'we develop and open-source, for the first time, a robust and efficient square-root filter',  # sqrt-VINS
    r'We implement a fully differentiable solution in the open-source robotics toolkit, Drake',  # released as part of Drake
    r'The TacFlex simulator is open-sourced to the community',  # TacFlex
    r'will make the simulator open-source to advance future research',  # ACSim (promised)
    r'The proposed system will be made open-source for the community',  # AQUA-SLAM (promised)
    r'open-source packages are provided for future developments',  # narrow-tunnel flights
    r'All these algorithms have been implemented inside the open-source framework Pinocchio',  # released as part of Pinocchio
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'we argue that the implementation of depth-vision-driven',  # 'implementation' as use of the method
    'contribute to the future implementation of autonomous control',  # future work, not a release
    'which lack contemporary open-source implementations',  # related work (their own release is the next sentence)
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'rpng__sqrtVINS': 'optional',  # built on OpenVINS: ROS 1, ROS 2 or ROS-free builds (OpenVINS is optional in ICRA 2020 too)
    'stack-of-tasks__pinocchio': 'optional',  # a C++/Python library; ROS packages are one install option
    'UTNuclearRoboticsPublic__closed-chain-affordance': 'optional',  # C++ library; its ROS 2 interface is a wrapper in a separate repository
    'grvcPerception__prob_mesh_mapping': 'data',  # plain CMake code; only the flight datasets are ROS bags
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'HKUST-Aerial-Robotics__FALCON': 'ROS1',  # ROS Noetic; ROS 2 is only an unchecked to-do item in the README
}
