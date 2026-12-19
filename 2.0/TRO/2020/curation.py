"""TRO 2020 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2020/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2020/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/RViMLab/TRO2020-CTRModel-Predictive-Control': 'https://github.com/RViMLab/TRO2020-CTR-Model-Predictive-Control',   # '-' lost at a line break
    'https://github.com/loco-3d/multicontact-locomotionplanning': 'https://github.com/loco-3d/multicontact-locomotion-planning',   # '-' lost at a line break
    'https://github.com/ivalab/gf': 'https://github.com/ivalab/GF_ORB_SLAM',   # "github.com/ivalab/GF ORB SLAM", '_' lost
    'https://github.com/FWen/OUTLR': 'https://github.com/FWen/emc',   # OUTLR is the authors' earlier SfM paper; emc's description is this paper's title
    'https://github.com/Askarpour/SAFER-HRCgithub.com': 'https://github.com/Askarpour/SAFER-HRC',   # URL run together twice in the PDF text
})
PICK.update({
    '10.1109/TRO.2020.2992987': 'https://github.com/stoutheo/HybridManip',   # "An open-source repository with our HOLM implementation" (IEEE PDF, /tree/HOLMprimitives)
    '10.1109/TRO.2020.3001674': 'https://github.com/isarlab-department-engineering/UA-VO',   # "The code and the dataset are made available at" (IEEE PDF)
    '10.1109/TRO.2020.2994002': 'https://github.com/isarlab-department-engineering/DRL4TargetDrivenVN',   # "The source code is publicly available" (IEEE PDF)
    '10.1109/TRO.2020.2974094': 'https://github.com/ucsdarclab/fastron',   # Fastron, the paper's method, by the authors' lab (arXiv fn 1)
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
