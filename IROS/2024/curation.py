"""Hand-reviewed corrections for IROS 2024, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'We make our method available in the open-source robotics toolkit, Drake',
    r'We propose, an open-source, highly integrated artificial hand', r'We release ROG-Map as an open-source ROS package',
    r'pressure control system developed in this work is open source', r'BuzzRacer is an open-source project',
    r'Webots simulation files are open-sourced', r'Our algorithms and test harnesses are open source',
    r'The framework is open source and the link to GitHub', r'This open-source system is available on GitHub',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'efficient implementation of the synthesis pipeline',      # contribution list, not a release
    'only 16-dimensional latent codes',                         # latent codes
    'rotor speed feedback available in racing drone hardware',  # someone else's software
    'version of the open-source Mini Cheetah',                  # someone else's robot
    'present the software and hardware architecture of SmartKit',  # paper outline
    'More material is available on our project webpage',        # 'code' only inside the URL
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://wuphilipp.github.io/gello/': 'https://wuphilipp.github.io/gello_site/'}  # page moved; otherwise: typo'd website URL (PDF extraction) -> corrected URL

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/ethzasl/predicate_learning': 'https://github.com/ethz-asl/predicate_learning',  # hyphen lost
    'http://github.com/raphajaner/racemop': 'https://github.com/raphajaner/racemop',  # http -> https so repo_root matches
    'https://github.com/d1024choi/ProgressiveQueryReneNet': 'https://github.com/d1024choi/ProgressiveQueryRefineNet',  # 'fi' ligature lost
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'pagand__e2etransfuser': 'no',  # whole Docker section is inside an HTML comment
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'robot-learning-freiburg__DITTO': 'no',          # only a commented 'ROS-compatible environment' conda line
    'shamilmamedov__PRB_Net': 'no',                  # 'kinetic' (energy) matched ROS Kinetic
    'robot-learning-freiburg__bopt_gmm': 'optional', # "with or without a ROS environment"; ROS for real experiments
    'PardisTaghavi__SwinMTL': 'optional',            # "Only for ROS installation (otherwise skip)"
    'wuphilipp__gello_software': 'optional',         # ROS 2 only for the Franka FR3 (separate ros2/ README)
    'vu-maple-lab__dvrk_force_estimation': 'data',   # converts rosbags to CSV
    'horychen__CuryLegWebotSimulation': 'no',  # ROS only in a link to a URDF exporter (reviewed 2026-12-02)
    'ctu-vras__monoforce': 'optional',  # optional ROS nodes for the trained models (reviewed 2026-12-02)
    'kb-pbd__kb-pbd': 'optional',  # ROS only for the data recorder (page_code repository, reviewed 2026-12-02)
    'BerkeleyAutomation__L3GS': 'optional',  # ROS messages optional (pose streaming) (page_code repository, reviewed 2026-12-02)
    'trannguyenle95__bilbo_bag': 'optional',  # a ROS driver only to record markers (page_code repository, reviewed 2026-12-02)
    'shadynasrat__picaso': 'optional',  # ROS 2 integration is a to-do item (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'multirobotplayground__Noetic-Multi-Robot-Sandbox': 'ROS1',  # 'consider using ROS 2' migration note
    'aau-cns__aaucns_rio': 'ROS1',                    # catkin_make (not matched by \bcatkin\b)
    'mkhangg__refined_panoptic_mapping': 'ROS1',      # depends on ethz-asl panoptic_mapping_ros (catkin)
    'li9i__cbgl': 'ROS2',  # this is the ROS 2 version; ROS 1 is in the kinetic-devel branch (reviewed 2026-12-02)
    'hku-mars__ROG-Map': 'ROS1',  # ROS Noetic; the ROS 2 version is in the separate SUPER repository (reviewed 2026-12-02)
}
