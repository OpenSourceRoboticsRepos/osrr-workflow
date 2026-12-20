"""ICRA 2017 hand corrections for workflow 2.0 (reviewed 2026-12-15)."""

# Picks that are not the paper's own code -> '' (rejected) or the right repository.
URL_REVIEW = {
    # PDF scans (arXiv or IEEE)
    'https://github.com/mp3guy/ElasticFusion': '',        # SemanticFusion: a library the authors build on
    'https://github.com/OctoMap/octomap': '',             # octree occupancy maps paper: the library it improves on
    'https://github.com/coal-library/coal': '',           # crossed-foliation paper: a dependency on the HPP docs page
    'https://github.com/spillai/pybot': 'https://github.com/dehann/Caesar.jl',  # SLAMinDB: the PDF gives Caesar.jl
                                                          # (and CloudGraphs.jl) as the experiment code; Pybot is a tool
    # GitHub search ('match': title and an author's surname in the README)
    'https://github.com/ICRA2017/ICRA2017.github.io': '', # the conference's own list of papers
    'https://github.com/RoboticsIIITH/mobile-robotics-2019': '',  # Duckietown: a course that uses it
    'https://github.com/ChiWeiHsiao/DeepVO-pytorch': '',  # DeepVO: someone else's reimplementation
    'https://github.com/IMRCLab/motion_capture_tracking': '',     # Crazyswarm: a later spin-off
    'https://github.com/zbqq/aicp_mapping': '',           # AICP: a copy by an unrelated account
}

# Rows for the old steps 5-6 (same repositories, same reasons as in ../../../ICRA/2017/curation.py)
ROS_MANUAL = {'young-geng__gps_superball_public': 'no'}

# Picked by hand from the PDF candidates (review.html), for papers the automatic rule left without one.
# Not picked: tools the authors used (chilitags, OpenCV, libgp, GTSAM, ORB-SLAM2, libpointmatcher, OKVIS,
# nbvplanner, OpenNI, caffe, pdollar/edges, pychetlabeller), and gpmp2 in two papers of its own group
# that cite it as a library (the old workflow left them out too); HPP's documentation page for the
# crossed-foliation paper links no single repository for it.
PICK = {
    '10.1109/ICRA.2017.7989196': 'https://github.com/daobilige-su/SSM_LinearArray',      # 'SSM LinearArray': the PDF breaks the name
    '10.1109/ICRA.2017.7989323': 'https://github.com/jayyoung/lwAnn',                    # the authors' own; viper and SOMA are tools
    '10.1109/ICRA.2017.7989321': 'https://github.com/EmaroLab/smartwatches_apps',        # the first of the three own repositories
    '10.1109/ICRA.2017.7989545': 'https://github.com/amazon-picking-challenge/team_acrv',# 'The baseline system's source code is publicly available at'
    '10.1109/ICRA.2017.7989594': 'https://bitbucket.org/planc509/optical-distance',
    '10.1109/ICRA.2017.7989373': 'https://github.com/AutonomyLab/autonomy_hri',
    '10.1109/ICRA.2017.7989355': 'https://github.com/ucberkeley-vip/atom_mapping',
    '10.1109/ICRA.2017.7989017': 'https://bitbucket.org/castacks/kite_optimizer',       # 'We have open-sourced a MATLAB implementation'
    '10.1109/ICRA.2017.7989244': 'https://github.com/raaslab/Self-triggered-mechanism',
}

# The old workflow's hand-made lists for this folder (../../../ICRA/2017/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2017/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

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
    'https://github.com/jaehak/rrd_slam': 'https://github.com/jaehak/rrd_slam',   # README: RRD-SLAM program (this paper's method, extension of RSD-SLAM); owner is author Jae-Hak Kim
    'https://github.com/MarianoJT88/Joint-VO-SF': 'https://github.com/MarianoJT88/Joint-VO-SF',   # README: cite this ICRA 2017 paper; owner is author Jaimez; full code
    'https://github.com/ethz-asl/segmap': 'https://github.com/ethz-asl/segmap',   # SegMap repo lists this SegMatch ICRA 2017 paper and contains segmatch module; ethz-asl, authors' lab
    'https://github.com/daniilidis-group/penncosyvio': 'https://github.com/daniilidis-group/penncosyvio',   # PennCOSYVIO benchmark repo with data tools (cpp, matlab, calibration); daniilidis-group, authors' lab; benchmark paper
    'https://github.com/ntnu-arl/rhem_planner': 'https://github.com/ntnu-arl/rhem_planner',   # README: cite this ICRA 2017 paper; ntnu-arl, author Alexis' lab
    'https://github.com/v4rl-ucy/ccm_slam': 'https://github.com/v4rl-ucy/ccm_slam',   # README cites this ICRA 2017 paper as [1]; Chli's lab (v4rl-ucy, ex VIS4ROB-lab)
    'https://github.com/MARSLab-UMN/MARS-VINS': '',   # doubtful, see review_doubtful.md: README cites this paper, authors' lab MARSLab, but it is a binary release (prebuilt libs + example), no estimator source
    'https://github.com/warehouse-picking-automation-challenges/nimbro_picking': 'https://github.com/warehouse-picking-automation-challenges/nimbro_picking',   # README: NimbRo APC 2016 code, cites this ICRA 2017 paper; code by the authors (archived org)
    'https://github.com/robotology/superquadric-model': 'https://github.com/robotology/superquadric-model',   # README: 'our ICRA paper [1]' = this paper; robotology, authors' (IIT) org
})
