"""RAM 2026 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAM/2026/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAM/2026/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/mrpt-ros-pkg/mrpt_navigation': '',  # GitHub search match: a navigation library, not the challenge report's code
    'https://github.com/libigl/libigl': '',  # a library the paper uses
    'https://github.com/jrl-umi3218/mc_rtc': '',  # rule 2: mc_rtc is the control framework used; GLUE (the earlier correction) is ref. [19] for the RACK simulator "developed by Algoryx", which the paper uses; neither holds the paper's own code by its own account
    'https://github.com/jimmyyhwu/tidybot2': '',  # another paper's robot, compared in a table
    'https://github.com/cra-ros-pkg/robot_localization': '',  # a ROS package the paper uses
})
PICK.update({
    '10.1109/MRA.2025.3543957': 'https://github.com/laiyuzhi/NMM-HRI',  # first author's repository, the only one in the PDF
    '10.1109/MRA.2025.3577169': 'https://github.com/ielmakri/PhysioSense',  # the open-source framework of the paper (first author El Makrini)
    '10.1109/MRA.2025.3584350': 'https://github.com/yilmazabdurrah/synthetic_laser_measurement_MATLAB',  # first author's code used in the experiments (IEEE PDF)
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
