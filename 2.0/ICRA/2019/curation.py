"""ICRA 2019 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2019/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2019/curation.py'))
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
    'https://github.com/ethz-asl/mav_trajectory_generation': '',   # ETH library the paper modified and used, not its code
    'https://github.com/yindaz/DeepCompletionRelease': '',         # baseline [28] (Zhang & Funkhouser), another paper's code
    'https://github.com/pat-coady/trpo': '',                       # PPO baseline code the paper used
    'https://github.com/vsamy/eigen-cdd': '',                      # cdd wrapper library the paper used
    'https://github.com/stephane-caron/lipm': 'https://github.com/stephane-caron/lipm_walking_controller',  # '_' lost in the PDF
    'https://github.com/jacqu/rpit': '',                           # rule 2: the lab's Matlab toolbox, merely used
    'https://github.com/hungpham2511/toppra': 'https://github.com/hungpham2511/rapid-transport',  # "full pipeline is available as open-source" (footnote 1); toppra is the cited TOPP-RA library
    'https://github.com/haifengl/smile': '',                       # a machine-learning library the paper used
    'https://github.com/izhengfan/ORB': 'https://github.com/izhengfan/ORB_SLAM2',  # "our adaptation on ORB-SLAM2", '_' lost
    'https://bitbucket.org/opticalpcf/': '',                       # account page, no repository named
    'https://github.com/uzh-rpg/rpg': 'https://github.com/uzh-rpg/rpg_information_field',  # "Code:" link, '_' lost
    'https://github.com/DrawZeroPoint/hope': 'https://github.com/DrawZeroPoint/dgn-pytorch',  # "Codes available at" dgn-pytorch (p. 1); hope is earlier work
    'https://github.com/xinleipan/py_TORCS': '',                   # the TORCS training environment (simulator), not the method's code
    'https://github.com/libai1943/Tractor-trailer-trajectory-planni': 'https://github.com/libai1943/Tractor-trailer-trajectory-planning-case-studies-ICRA-19',  # cut at the line break
    'https://github.com/udacity/self-driving-car': '',             # the Udacity dataset/challenge
})
PICK.update({
    '10.1109/ICRA.2019.8794237': 'https://github.com/CAOR-MINESParisTech/lwoi',     # rule 1: "codes for reproducing the results ... available at" (IEEE PDF); organisation gone
    '10.1109/ICRA.2019.8794277': 'https://github.com/TAMS-Group/TeachNet_Teleoperation',  # "Code and video are available at" ('_' lost; arXiv)
    '10.1109/ICRA.2019.8794144': 'https://github.com/AIS-Bonn/planning_abstraction_net',  # "Code for the CNN ... is available online" (arXiv)
    '10.1109/ICRA.2019.8793590': 'https://github.com/pauloabelha/enzymes',          # "Code is available at .../enzymes/IROS2018/" (author P. Abelha Ferreira; arXiv)
    '10.1109/ICRA.2019.8793641': 'https://github.com/ropod-project/osm_bridge',     # "We also provide the OSM Bridge Library" (IEEE PDF)
    '10.1109/ICRA.2019.8793923': 'https://github.com/Shathe/MiniNet',               # official implementation of the paper's MiniNet (IEEE PDF)
    '10.1109/ICRA.2019.8793618': 'https://github.com/soraxas/RRdT',                 # "Code and map resources available at" (arXiv)
    '10.1109/ICRA.2019.8794057': 'https://github.com/robotics-upo/OCELLIMAV-Project',  # "source code ... released", /tree/master/data -> root (IEEE PDF)
    '10.1109/ICRA.2019.8794133': 'https://github.com/cogsys-tuebingen/gerona',      # rule 2: "the proposed method is part of the open-source GeRoNa-framework" (IEEE PDF)
    '10.1109/ICRA.2019.8794011': 'https://bitbucket.org/fafz/sgd_icp',              # "An implementation of the method ... is available online" (arXiv)
    '10.1109/ICRA.2019.8794290': 'https://github.com/xiaxx244/diver_detection',     # author's repo, description names the paper (arXiv)
    '10.1109/ICRA.2019.8793515': 'https://github.com/hiwonjoon/ICRA2019-Activity-Localize',  # first author's repo (arXiv)
    '10.1109/ICRA.2019.8794272': 'https://github.com/kskin/UWStereo',               # "See ... for further implementation" (first author; IEEE PDF)
    '10.1109/ICRA.2019.8794186': 'https://github.com/tudelft-iv/multi_sensor_calibration',  # the paper's calibration tool (IEEE PDF)
    '10.1109/ICRA.2019.8794235': 'https://github.com/ProfFan/UnrealOpticalFlowDemo',  # the paper's optical flow generation code (first author; IEEE PDF)
    '10.1109/ICRA.2019.8793551': 'https://github.com/cyberphantom/Customizing-Object-Detectors-for-Indoor-Robots',  # "Both our DUNet framework and dataset are publicly available" (arXiv)
    '10.1109/ICRA.2019.8793493': 'https://github.com/tensorflow/models',            # "Code ... made available at" tensorflow/models/tree/master/research/cognitive_planning (arXiv)
    '10.1109/ICRA.2019.8794240': 'https://github.com/BCLab-UNM/CPFA-ROS',           # "source code of the CPFA and DDSA are available" (lab's repos; DDSA-ROS the other one; IEEE PDF)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/philip-long/constrained_manipulability': 'https://github.com/philip-long/constrained_manipulability',   # README cites this ICRA 2019 paper (Long2019Optimization); owner is author Philip Long; library code
    'https://github.com/tudo-cni-atlas/atlas_rtls': 'https://github.com/tudo-cni-atlas/atlas_rtls',   # README cites this ICRA 2019 paper; tudo-cni-atlas, authors' lab; includes atlas_fast package
    'https://github.com/ShaneTransue/generative_deformation': 'https://github.com/ShaneTransue/generative_deformation',   # README: implementation of this paper's method; owner is author Transue
    'https://github.com/pamela-project/slambench': 'https://github.com/pamela-project/slambench',   # README cites SLAMBench 3.0 (this paper); pamela-project, authors' project org
})
