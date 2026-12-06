"""Hand-reviewed corrections for RAM 2015, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'This article presents the open-source point cloud library',  # PCL, the authors' own library (like Drake at RA-L)
    r'The toolbox is freely available at',  # SynGrasp toolbox (http://syngrasp.dii.unisi.it)
    r'JOpenShowVar is a Java open-source',  # JOpenShowVar, the paper's own interface
    r'Ach is\s+available at',  # Ach library (golems.org)
    r'a public repository for human activity recognition',  # WHARF: recordings and a MATLAB library
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'commercial software tools for practical',  # commercial tools as motivation, not a release
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {}
