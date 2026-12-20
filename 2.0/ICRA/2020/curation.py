"""ICRA 2020 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2020/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2020/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Docker/ROS hand overrides of the old workflow, by repo folder (old_manual.json, 2026-12-19); this folder's own win
import json as _jm, os as _om
_M = _jm.load(open(_om.path.join(_om.path.dirname(_om.path.abspath(__file__)), '../../old_manual.json')))
DOCKER_MANUAL = {**_M['DOCKER_MANUAL'], **globals().get('DOCKER_MANUAL', {})}
ROS_MANUAL = {**_M['ROS_MANUAL'], **globals().get('ROS_MANUAL', {})}
ROS_VERSION = {**_M['ROS_VERSION'], **globals().get('ROS_VERSION', {})}
# Docker/ROS review of the repositories new in 2.0 (new_manual.json, docker_ros_review_result.csv, 2026-12-19)
_N = _jm.load(open(_om.path.join(_om.path.dirname(_om.path.abspath(__file__)), '../../new_manual.json')))
DOCKER_MANUAL = {**_N['DOCKER_MANUAL'], **DOCKER_MANUAL}
ROS_MANUAL = {**_N['ROS_MANUAL'], **ROS_MANUAL}
ROS_VERSION = {**_N['ROS_VERSION'], **ROS_VERSION}

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/raaslab/distributed': 'https://github.com/raaslab/distributed_resilient_target_tracking',  # space for '_' in the PDF
    'https://github.com/antoniopradom/Gait': 'https://github.com/antoniopradom/Gait_Cycle_Percentage',  # spaces for '_' in the PDF
    'https://github.com/sergiokopplin/indigo': '',                 # the project page's Jekyll theme
    'https://github.com/ShreyasSkandanS/pst900': 'https://github.com/ShreyasSkandanS/pst900_thermal_rgb',  # '_' lost; holds PSTNet code too
    'https://github.com/pczhao/TA': 'https://github.com/pczhao/TA_GaitDesign',     # '_' lost; the paper's gait design code
    'https://github.com/ARSekkat/OmniScape': '',                   # rule 4: dataset only (tools folder empty)
    'https://github.com/AgarwalSaurav/LineCoverage-dataset': '',   # rule 4: "The dataset is available at", road networks only
    'https://github.com/lifelong-robotic-vision/OpenLORIS-Scene': '',  # rule 4: dataset issue tracker only
    'https://github.com/irapkaist/file_player_mulran': '',         # rule 4: a file player for the dataset
})
PICK.update({
    '10.1109/ICRA40945.2020.9196943': 'https://github.com/vision4robotics/KAOT-tracker',  # "Code and UAV tracking video are" (arXiv)
    '10.1109/ICRA40945.2020.9197213': 'https://github.com/xahidbuffon/srdrm',       # "The model and associated training pipelines are available at" (arXiv)
    '10.1109/ICRA40945.2020.9197302': 'https://github.com/HKUST-Aerial-Robotics/eudm_planner',  # "A real-time and open-source implementation" (footnote 1, arXiv)
    '10.1109/ICRA40945.2020.9197097': 'https://github.com/miccol/ICRA2020Experiments',  # "We made the source code available online" (footnote 1, arXiv)
    '10.1109/ICRA40945.2020.9196802': 'https://github.com/wualbert/r3t',            # "All scripts are available on GitHub" (footnote 2, IEEE PDF)
    '10.1109/ICRA40945.2020.9196681': 'https://github.com/caelan/SS-Replan',        # "See ... for our open-source Python" (arXiv)
    '10.1109/ICRA40945.2020.9196874': 'https://gitlab.oit.duke.edu/cpsl/mp_hyper',  # "The source code is available at [39]" (arXiv)
    '10.1109/ICRA40945.2020.9196928': 'https://github.com/iitkcpslab/TStar',        # "C++ implementations of T* ... are available" (IEEE PDF)
    '10.1109/ICRA40945.2020.9196592': 'https://github.com/sportdeath/range_mi',     # "The software is available open-source at" (IEEE PDF)
    '10.1109/ICRA40945.2020.9197052': 'https://github.com/raide-project/ctf_public',  # "CtF Code:" pipeline presented in the paper (IEEE PDF)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/zhouyong1234/open_vins_GPS': '',   # OpenVINS+GPS fork-like project by non-author citing the paper as reference
    'https://github.com/gisbi-kim/navtech-radar-slam': '',   # Radar SLAM (ORORA + ScanContext) by author Kim, not the MulRan dataset paper's code
    'https://github.com/Forrest-Z/LIRS-WCT': 'https://gitlab.com/LIRS_Projects_archives/LIRS-WCT',   # Copy by non-author Forrest-Z; README names this paper and points to authors' LIRS GitLab (moved to LIRS_Projects_archives)
})
