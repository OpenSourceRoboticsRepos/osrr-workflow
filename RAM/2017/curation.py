"""Hand-reviewed corrections for RAM 2017, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = []

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'differentiate open-source hardware from open-source software',  # Thymio: open hardware vs software as a topic
    'design files, multimedia fabrication instructions, and software tutorials',  # Soft Robotics Toolkit: a website of tutorials and hardware designs
    'challenges to open-sourcing software and hardware',  # WoodenHaptics: hardware blueprints; software as a topic
    'control software is made more intelligent',  # guest editorial
    'In comparison with open-source software efforts',  # guest editorial
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}
