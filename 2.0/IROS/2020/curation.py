"""IROS 2020 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2020/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2020/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/SURA23/Sinus-Surgery-Endoscopic-Image-Datasets': '',   # dataset only (README and images)
    'https://github.com/Ricelll/AiSketcher': '',                   # result images and web assets only, no code
    'https://github.com/dexrob/fast_texture_recognition': '',      # dataset README only; "we cannot release the code"
    'https://github.com/gogojjh/M-LOAM': '',                       # M-LOAM, another paper by the same first author
    'https://github.com/KumarRobotics/conformal': 'https://github.com/KumarRobotics/conformal_lattice_planner',   # '_' lost in the PDF ("conformal lattice planner")
    'https://github.com/camel-clarkson/Indoor': '',                # "Our dataset is available at": data only (Indoor_Mapping holds bags and txt files)
    'https://github.com/hku-mars/lidar_car_platfrom': 'https://github.com/hku-mars/decentralized_loam',   # the platform repo is hardware; decentralized_loam (footnote 1) is the paper's method
    'https://github.com/Liusisi644/syndeia': '',                   # a list of IROS 2020 papers
    'https://github.com/hhase/sacrum': 'https://github.com/hhase/spinal-navigation-rl',   # "sacrum data-set" is the data; spinal-navigation-rl is the first author's code
    'https://github.com/ai4r/AIR-Action-': 'https://github.com/ai4r/AIR-Action-Recognition',   # cut at the line break in the PDF
})
PICK.update({
    '10.1109/IROS45743.2020.9341653': 'https://github.com/rosflight/rosflight_firmware',   # the ROSflight autopilot firmware, the paper's subject (redirect from rosflight/firmware)
    '10.1109/IROS45743.2020.9341595': 'https://github.com/vision4robotics/AMCF-tracker',   # "Tracking code ... can be seen"
    '10.1109/IROS45743.2020.9341784': 'https://github.com/vision4robotics/TACF-Tracker',   # "Related source code ... available in"
    '10.1109/IROS45743.2020.9341479': 'https://github.com/CenekAlbl/mvus',                 # "the software pipeline are publicly available at" (the other link is the dataset)
    '10.1109/IROS45743.2020.9341020': 'https://github.com/cjy1992/detect-loc-map',         # first author's; description is the paper title
    '10.1109/IROS45743.2020.9341615': 'https://github.com/AdelaideAuto-IDLab/TrackerBots', # "Complete system code release ... available from"
    '10.1109/IROS45743.2020.9341552': 'https://github.com/halajun/multimot_track',         # first author's multi-motion VO, linked from the title footnote
    '10.1109/IROS45743.2020.9341783': 'https://github.com/RGring/drl_local_planner_ros_stable_baselines',   # "The project is publically available at" (name broken at '_')
    '10.1109/IROS45743.2020.9340954': 'https://github.com/vision4robotics/CPCF-Tracker',   # "Code and the UAV tracking video are"
    '10.1109/IROS45743.2020.9341214': 'https://github.com/againerju/tcg_recognition',      # first author's training and evaluation kit (name broken at '_')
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_IROS.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/camel-clarkson/Indoor': '',  # "our dataset" (real name Indoor_Mapping) holds only the LiDAR-sonar dataset (rule 4)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/fevrem/TROPIC': 'https://github.com/fevrem/TROPIC',   # TROPIC repo by first author includes the IROS 2020 paper PDF; MATLAB code.
    'https://github.com/duaisha/DGAZE': 'https://github.com/duaisha/DGAZE',   # DGAZE repo by first author links this paper; holds code (Codes folder) and dataset links.
    'https://github.com/sangukbo/qsrnet': 'https://github.com/sangukbo/qsrnet',   # README names this QSRNet IROS 2020 paper; first author's code.
})
