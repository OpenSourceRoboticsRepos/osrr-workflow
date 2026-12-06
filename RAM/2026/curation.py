"""Hand-reviewed corrections for RAM 2026, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'PhysioSense, an open-source framework',  # PhysioSense, the paper's own framework
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'By analyzing adaptability through the lenses of implementation',  # survey; implementation of adaptability
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/caomuqing/caric_docker': 'https://github.com/ntu-aris/caric_mission',  # step 2 picked the Docker helper; the page's first 'git clone' is the CARIC simulation itself
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'uiuckimlab__PAPRLE': 'optional',  # reviewed 2026-12-06: runs in MuJoCo or Isaac Gym, or with ROS 1/ROS 2
    'ielmakri__PhysioSense': 'optional',  # reviewed 2026-12-06: streams over LSL; ROS named only as one possible output ("in ROS, LSL, ...")
    'snt-arg__iMarker_detector_standalone': 'optional',  # reviewed 2026-12-06: a Python GUI; ROS only in the separate iMarker_detector_ros repository
}
