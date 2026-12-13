"""Hand-reviewed corrections for RAL 2023, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we open source the GNSS/INS/Camera Integration Library', r'\(HuNavSim\), a novel open-source tool',
    r'Our method is made available in the open-source robotics toolkit Drake', r'Our method is made open source to benefit the community',
    r'we introduce a novel open source toolbox for design optimization', r'The system design and controllers have been open-sourced',
    r'we offer an open-sourced framework that readily comes with', r'describes Fields2Cover, a novel open source library',
    r'we propose the first open-source, autonomous robot for playing', r'we propose an open-sourced invariant filter-based platform',
    r'we present Overworld, a novel lightweight and open-source', r'we provide a versatile open-source platform that facilitates',
    r'Our open-source system operates faster than the sensor frame rate',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'a novel knowledge-based controller is further proposed',  # 'control implementation', not code
    'We present a prototype implementation of this robotic hand',  # hardware prototype
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'THU-VCLab__Part-Guided-3D-RL-for-Sim2Real-Articulated-Object-Manipulation': 'no',  # only a conda environment file kept in a folder named docker/
    'XiaoHan-Git__RO-MAP': 'no',  # 'Test system: ubuntu (docker)', no Docker instructions
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'KleinYuan__IMUDB': 'optional',  # promised paper: ROS only to run the Open-VINS baseline and record its rosbags
    'Fields2Cover__Fields2Cover': 'optional',  # C++/Python library; ROS 2 only through the separate opennav_coverage package
    'PRBonn__kiss-icp': 'optional',  # C++/Python core (pip install kiss-icp); ROS is a wrapper
    'chichengcn__gici-open': 'optional',  # README section "ROS. OPTIONAL": a ROS wrapper around the library
    'gira3d__gira3d-reconstruction': 'no',  # colcon only as a build tool for non-ROS workspaces (Eigen, pybind11, Open3D)
    'THU-VCLab__Part-Guided-3D-RL-for-Sim2Real-Articulated-Object-Manipulation': 'optional',  # ROS only for the real-robot experiments (xMate controller)
    'med-air__SurRoL': 'optional',  # simulator; ROS Noetic only for the dVRK real-robot part
    'MISTLab__vpr-calibration-and-uncertainty': 'data',  # ROS 2 only to extract training samples from recorded data
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'PRBonn__kiss-icp': 'ROS2',  # README: ROS 1 is deprecated and no longer supported (only in the old v0.3.0)
    'ChangwuLiu__InGVIO': 'ROS1',  # ROS Noetic/Melodic; ROS 2 only as "we may add support to ROS 2"
    'RMDLO__trackdlo': 'ROS1',  # README only says ROS; docs/RUN.md and docker/Dockerfile.noetic are ROS Noetic
    'iit-DLSLab__reactive_landing_controller': 'ROS1',  # ROS 2 named only to say Locosim does not run on Ubuntu 22
}
