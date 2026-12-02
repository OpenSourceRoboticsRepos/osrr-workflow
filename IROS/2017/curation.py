"""Hand-reviewed corrections for IROS 2017, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'The system is available open source and easy-to-run demonstrations', r'voxblox, is available as open source',
    r'is released as an open-source tool \[2\]', r'MTF - a modular, extensible and highly efficient open source framework',
    r'The algorithm is ready to use for the general public in the open-source Paparazzi autopilot',
    r'we released our work as open-source in order to provide',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'passively and software-controlled active compliant',               # hardware paper
    'FROST is to provide a unified software environment',               # describes the toolkit, no release statement
    'implementation of a standing posture control system',              # control 'implementation'
    'We provide details on the hardware and software used',             # details, not code
    'has an implementation issue of executing the square-root',         # someone else's implementation
    'useful for implementation in torque-controlled robots',            # control 'implementation'
    'fully actuated UAV implementation of the adaptive super twisting',  # control 'implementation'
    'Existing solutions in commercial planning software',               # commercial software
    'machine ethics tools for implementation in robots',                # no release
    'continuously developing open source software for robot audition called HARK',  # HARK predates the paper; the UAV system is not released
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://stanfordvl.github.io/ARPL': 'https://github.com/StanfordVL/ARPL'}  # the page is the GitHub Pages site of the code repo, which it doesn't link

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'HKUST-Aerial-Robotics__VINS-Mobile': 'no',  # iOS app; ROS only in the mention of VINS-Mono (reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
}
