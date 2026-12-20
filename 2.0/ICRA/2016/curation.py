"""ICRA 2016 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2016/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2016/curation.py'))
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
    'https://github.com/lvdmaaten/bhtsne': '',   # t-SNE library by others, not named by the paper
    'https://github.com/tum-vision/lsd': '',   # LSD-SLAM (tum-vision/lsd_slam), other authors' code the paper compares with
    'https://github.com/emiliofidalgo/obindex': 'https://github.com/emiliofidalgo/bimos',   # the PDF names both; bimos is the mosaicing system of the paper, obindex the index library it uses
    'https://github.com/dartsim/dart': '',   # DART simulator the paper uses
    'https://github.com/team-vigir/flexbe': 'https://github.com/team-vigir/flexbe_behavior_engine',   # "Source code at: .../flexbe behavior engine", '_' lost in the PDF
})
PICK.update({
    '10.1109/ICRA.2016.7487259': 'https://github.com/LRMPUT/PUTSLAM',   # "Source code is at https://github.com/LRMPUT/PUTSLAM/tree/release" (IEEE PDF footnote), repo root
    '10.1109/ICRA.2016.7487280': 'https://github.com/StanfordASL/UASEncounter',   # "The Julia code used for these experiments is available at" (arXiv)
    '10.1109/ICRA.2016.7487282': 'https://github.com/blandry/crazyflie-tools',   # "we distribute the entirety of our software online" (footnote; first author's repo)
    '10.1109/ICRA.2016.7487297': 'https://github.com/AIS-Bonn/vismotcoord',   # "The software, which is available from https://github.com/AISBonn/vismotcoord"; the organisation is now AIS-Bonn (same repo)
    '10.1109/ICRA.2016.7487305': 'https://github.com/colincsl/LCTM',   # "We publicly released our model code, features, and scripts" (footnote; first author's repo)
    '10.1109/ICRA.2016.7487382': 'https://github.com/bunelr/utc-caltech',   # rule 1: own code, repository gone ("Codes are available at the authors website" + footnote; first author bunelr)
    '10.1109/ICRA.2016.7487399': 'https://bitbucket.org/kevinlisun/multi-class-gpc',   # rule 1: own code, repository gone ("we implemented our own toolbox for multi-class GP classification" + footnote)
    '10.1109/ICRA.2016.7487613': 'https://github.com/team-vigir/vigir_behavior_synthesis',   # "We implemented all aspects of our approach in vigir behavior synthesis" (IEEE PDF footnote 8)
    '10.1109/ICRA.2016.7487632': 'https://github.com/Humhu/calotypes',   # "Source code is available at" (IEEE PDF)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/GeorgeDu/vision-based-robotic-grasping': '',   # Awesome-style list of grasping papers and codes
    'https://github.com/ipa320/ipa_coverage_planning': 'https://github.com/ipa320/ipa_coverage_planning',   # README cites this ICRA 2016 paper as its main paper; authors' org ipa320 (room segmentation package)
    'https://github.com/DAIRLab/dairlib': '',   # doubtful, see review_doubtful.md: Posa lab's large dairlib library has a DIRCON reimplementation citing this paper, 'under construction'; README says the paper's examples are in mposa/drake branch hybrid-merge
    'https://github.com/yulin-luo/RoboBench': '',   # Different RoboBench (ECCV 2026 MLLM benchmark), unrelated authors
    'https://github.com/uzh-rpg/rpg_ig_active_reconstruction': 'https://github.com/uzh-rpg/rpg_ig_active_reconstruction',   # README: code presented in this ICRA 2016 paper (Isler et al.); uzh-rpg, authors' lab
    'https://github.com/MAPIRlab/rf2o_laser_odometry': 'https://github.com/MAPIRlab/rf2o_laser_odometry',   # Description/README: refer to this ICRA 2016 paper; MAPIRlab, authors' lab
    'https://github.com/robofit/but_velodyne_lib': 'https://github.com/robofit/but_velodyne_lib',   # README: Collar Line Segments algorithm of this ICRA 2016 paper; robofit (authors' group at BUT)
    'https://github.com/spencer-project/spencer_people_tracking': 'https://github.com/spencer-project/spencer_people_tracking',   # README cites this ICRA 2016 paper and its dataset; authors Linder/Breuers' SPENCER project org
})
