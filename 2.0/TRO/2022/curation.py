"""TRO 2022 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2022/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2022/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/gbionics/hippopt': 'https://github.com/ami-iit/dynamical-planner',   # "The code of this project is available at" (arXiv, Sec. VIII); hippopt is a later framework
    'https://github.com/CMU-RASL/quori_rpe': '',   # fatigue-estimation project, not the Quori design paper
    'https://github.com/HKUST-Aerial-Robotics/Omniswarm': 'https://github.com/HKUST-Aerial-Robotics/Omni-swarm',   # '-' lost
    'https://github.com/acado/acado': '',   # toolkit the paper uses
    'https://github.com/Toblerity/Shapely': 'https://github.com/epfl-lasa/dynamic_obstacle_avoidance',   # Shapely is a library used; "The source code of the implementation is available on" (arXiv fn 5)
    'https://github.com/raaslab/distributed_resilient_': 'https://github.com/raaslab/distributed_resilient_target_tracking',   # cut at a line break
    'https://github.com/RainerKuemmerle/g2o': 'https://github.com/zarathustr/LibQPEP',   # g2o is a library used; LibQPEP is the first author's implementation of QPEP (IEEE PDF)
    'https://github.com/scikit-optimize/scikit-optimize': '',   # library the paper uses
    'https://github.com/tsangkai/multirobot': 'https://github.com/tsangkai/multirobot_localization',   # '_' lost
    'https://github.com/mbrossar/gtsam': 'https://github.com/mbrossar/SE2-3-',   # gtsam fork; SE2-3- holds the paper's scripts and points to the fork (arXiv)
    'https://github.com/britsknguyen/airsim': '',   # rule 4: airsim_pathplanner is "The software packages needed to reconstruct the datasets" (arXiv PDF), data tooling, not VIRAL-Fusion's code
})
PICK.update({
    '10.1109/TRO.2022.3185831': 'https://github.com/thucyw/RPDNet',   # RPDNet, the paper's network (IEEE PDF fn 1)
    '10.1109/TRO.2022.3170281': 'https://github.com/ami-iit/mystica',   # "approach is available at" (arXiv), authors' lab
    '10.1109/TRO.2022.3158548': 'https://github.com/guanfengliu/closechain',   # "Please refer to ... for the codes" (first author)
    '10.1109/TRO.2021.3140147': 'https://github.com/HKUST-RML/rockwalk',   # authors' lab repo named after the method (IEEE PDF)
    '10.1109/TRO.2021.3125863': 'https://github.com/miccol/TRO2021-code',   # "Both implementations are available at" (arXiv, first author)
    '10.1109/TRO.2021.3106832': 'https://github.com/malteschilling/cognitiveWalker',   # first author's cognitive system for the hexapod (IEEE PDF fn 2)
})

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


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/adrianomcr/vectorfield_stack': 'https://github.com/adrianomcr/vectorfield_stack',   # Vector field stack; README cites this paper; first author.
})
