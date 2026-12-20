"""IROS 2015 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2015/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2015/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/centaurresearchgroup/HOOD': '',            # dataset only (the paper is a dataset paper)
    'https://github.com/3rdHand-project/Data': '',                 # recorded data repository ("Repository of recorded data")
    'https://github.com/rock-simulation/mars': '',                 # the DFKI simulator the paper uses, not its own code
})
PICK.update({
    '10.1109/IROS.2015.7353407': 'https://github.com/aabecker/SwarmControlSandbox',      # authors' own code cited as "BlockPushingIROS2015" (ref. [27])
    '10.1109/IROS.2015.7353450': 'https://github.com/ipa-josh/cob_environment_perception', # first author's (J. Hampp) fork; name cut at spaces in the PDF
    '10.1109/IROS.2015.7353633': 'https://github.com/smARTLab-liv/sdf_slam_2d',          # the paper's SDF-SLAM frontend, authors' lab
    '10.1109/IROS.2015.7353731': 'https://github.com/yc5629/ReFrESH',                    # first author's ReFrESH framework (renamed from cuiyanzhe/ReFrESH)
    '10.1109/IROS.2015.7353848': 'https://github.com/iron76/bnt_time_varying',           # MAP dynamic estimation, the paper's method (footnote 3)
    '10.1109/IROS.2015.7354021': 'https://github.com/RobotWebTools/rosbridge_suite',     # the paper's system (Robot Web Tools / rosbridge)
    '10.1109/IROS.2015.7354195': 'https://github.com/at-wat/trajectory_tracker',         # first author's tracker used in the system, "source code ... available at"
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
    'https://github.com/3rdHand-project/Data': '',  # repository of recorded data only (rule 4)
    'https://github.com/rock-simulation/mars': '',  # MARS simulator the paper uses (footnote), found via its website
    'https://github.com/centaurresearchgroup/HOOD': '',  # the HOOD dataset only (rule 4)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/kanezaki/selective_search_3d': 'https://github.com/kanezaki/selective_search_3d',   # README: cite this IROS 2015 paper; owner is author Kanezaki
    'https://github.com/gestom/CosPhi': 'https://github.com/gestom/CosPhi',   # README reference 1 is this IROS 2015 paper; owner gestom is author Krajník
    'https://github.com/dimatura/voxnet': 'https://github.com/dimatura/voxnet',   # README cites this IROS 2015 paper; owner is author Maturana
    'https://github.com/lrse/sptam': 'https://github.com/lrse/sptam',   # README lists this IROS 2015 paper as related publication; lrse, authors' lab
    'https://github.com/OntoBREP/ontobrep': '',   # doubtful, see review_doubtful.md: README cites this paper and org is authors' (OntoBREP), but holds only OWL ontology files, no code
    'https://github.com/tmhoward/h2sl': 'https://github.com/tmhoward/h2sl',   # README cites this IROS 2015 paper; owner is author Howard; H2SL code
    'https://github.com/sjentzsch/mopl': 'https://github.com/sjentzsch/mopl',   # README: MOPL planner, scenarios 'from our MOPL-paper'; owner is author Jentzsch
})
