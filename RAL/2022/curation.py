"""Hand-reviewed corrections for RAL 2022, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We release LOCUS 2.0 as an open-source library',
    r'This letter presents CapSense, a real-time open-source',
    r'we build an open-source testbed and provide a benchmark',
    r'We present SEAN 2.0, an open-source system',
    r'The method is available in open source as part of Drake',
    r'The Soft Compiler is a web-based design tool',
    r'an open-source simulated benchmark to learn long-horizon',
    # removed 2026-12-14: 'a novel flapping-oriented open-source solver' is Ptera Software, not the
    # authors' own code (its maintainer, on PR camUrban/PteraSoftware#384, 2026-12-12)
    r'The complete framework is open-sourced to accelerate',
    r'We present MotionBenchMaker, an open-source tool',
    r'The top-level contribution is the open-source release',
    r'we present TACTO .{1,3} a fast, flexible, and open-source simulator',
    r'evaluated via the simulation we make open-source',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'We plan to develop this software into an open-source package',  # plan, not a release
    'CPU-based implementations struggle',                # related work
    'controllers implemented in procedural code',        # 'code' in the method description
    'layered implementation of a controller',            # control 'implementation'
    'Compared to the previous open-source Pinocchio implementation',  # someone else's library
    'high-fidelity ROS-Gazebo implementation',           # simulation, not a release
    'The performance of a software component implementing',  # 'software' as the topic
    'statistical model of the software component performance',  # 'software' as the topic
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://georgegu1997.github.io/OSSID/': 'https://github.com/r-pad/OSSID_code'}  # page gone (404); the author's homepage links this repo

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/javieryu/nn_distributed_training.': 'https://github.com/javieryu/nn_distributed_training',  # sentence's full stop glued to the URL
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'url-kaist__TRAVEL': 'no',                         # ROS Docker images only used in CI
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'ARQ-CRISP__tactile_object_recognition': 'optional',  # ROS Kinetic only to read the original rosbags (PDF link, 2026-12-07)
    'url-kaist__TRAVEL': 'optional',                   # header-only core without ROS; ROS 2 wrapper in ros/
    'WangShaoSUN__grasp-transformer': 'no',            # ROS implementation is in a separate repo (SimGrasp)
    'SJTU-ViSYS__M2DGR': 'data',                       # dataset distributed as rosbags
    'CMURoboTouch__Taxim': 'data',                     # optional ROS usb-cam driver to collect tactile images
    'robot-perception-group__AirPose': 'optional',     # ROS only for the client-server synchronization test
    'tianchenji__PAAD': 'optional',                    # ROS workspace only for the real-time test
    'SLAMWang__fasterGICP': 'no',                      # 'Non-ROS' build heading
    'lukasvst__dm-vio': 'optional',  # the ROS wrapper is a separate repository (dm-vio-ros) (reviewed 2026-12-02)
    'uzh-rpg__rpg_vision-based_slam': 'data',  # ROS only to extract the EuRoC rosbags (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'url-kaist__TRAVEL': 'ROS2',                       # ROS 1 wrapper only at the old v0.1 tag
}
