"""RAL 2018 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2018/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2018/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/urbste/pyHBST': 'https://gitlab.com/srrg-software/srrg_hbst',   # third-party Python bindings; the authors' HBST C++ code
    'https://github.com/The77Lab/SugarcaneBilletsDataset': '',   # image dataset only, no code
    'https://github.com/PointCloudLibrary/pcl': '',              # library the paper compares with
    'https://github.com/SimoneNardi/game-theoreticcoordination-protocol': 'https://github.com/SimoneNardi/game-theoretic-coordination-protocol',   # '-' lost at a line break in the PDF
    'https://github.com/ethz-asl/voxblox': '',                   # mapping library the paper builds on (the authors' earlier paper)
    'https://github.com/orgs/MultiRobotUPenn': '',               # organisation dashboard, no repository
    'https://github.com/torrvision/ELAS': 'https://github.com/torrvision/ELAS_SoC',   # "Source code available at .../ELAS SoC": '_SoC' lost in the PDF
    'https://github.com/ganlumomo/VisualInertialOdometry': '',   # unrelated student VIO project, not the dataset paper's code
    'https://github.com/codeiai/iai_shapelets': 'https://github.com/code-iai/iai_shapelets',   # '-' lost in the PDF ("we released our source code")
    'https://github.com/uzh-rpg/rpg': 'https://github.com/uzh-rpg/rpg_quadrotor_control',   # truncated URL; rpg_quadrotor_control's README cites this rotor-drag paper
})
PICK.update({
    '10.1109/LRA.2018.2833142': 'https://github.com/sinamr66/CoDs_SDK',         # "The source code in C++ is available on-line" (IEEE PDF), first author
    '10.1109/LRA.2018.2852786': 'https://github.com/hiddenmaze/InteractivePickup',   # "The implementation of IT2P is publicly available at" (IEEE PDF)
    '10.1109/LRA.2018.2852788': 'https://github.com/mrsp/serow',                # SEROW, the paper's estimator, first author's lab (IEEE PDF link)
    '10.1109/LRA.2018.2868866': 'https://github.com/genemerewether/torq',       # co-author's repo, planner comparison code (/tree/dev/planner_comparison in the IEEE PDF)
    '10.1109/LRA.2018.2809700': 'https://github.com/mancinimassimiliano/caffe',  # first author's Caffe fork with the paper's layers (arXiv PDF footnote)
    '10.1109/LRA.2018.2792152': 'https://gitlab.cs.washington.edu/xkcd/re3-tensorflow',   # "The Tensorflow code ... available at" (arXiv PDF)
    '10.1109/LRA.2018.2792694': 'https://gitlab.com/Simox/simox-cgal',          # authors' Simox extension with the mean-curvature-skeleton grasp planner (arXiv PDF footnote)
    '10.1109/LRA.2018.2794608': 'https://bitbucket.org/brentsc/infoplanner',    # first author's planner repo (IEEE PDF footnote)
    '10.1109/LRA.2018.2794626': 'https://github.com/asilx/openease_robot_interface',   # first author's openEASE robot interface (IEEE PDF footnote)
    '10.1109/LRA.2018.2794578': 'https://github.com/lounick/lwga',             # first author's repo, README says it holds the code of this paper (IEEE PDF footnote)
    '10.1109/LRA.2018.2806439': 'https://github.com/saeedghsh/Map-Alignment-Nonrigid-Optimization-2D',   # PDF names the authors' map dataset; this first-author repo's README cites the paper (DOI)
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
    'https://github.com/v4rl-ucy/vi_rpe': 'https://github.com/v4rl-ucy/vi_rpe',   # README says code of this VI-RPE RA-L 2018 paper; authors' lab code.
    'https://github.com/avishais/CKCplanning': 'https://github.com/avishais/CKCplanning',   # README names this paper; first author's code.
    'https://github.com/ANYbotics/elevation_mapping': 'https://github.com/ANYbotics/elevation_mapping',   # README cites this RA-L paper as the main paper; authors' code.
    'https://github.com/MRDLab/mis-tool-characterization': 'https://github.com/MRDLab/mis-tool-characterization',   # Dataset plus the full code used for this RA-L paper; authors' lab.
    'https://github.com/ialzugaray/arc_star_ros': 'https://github.com/ialzugaray/arc_star_ros',   # Description and README: reference implementation of this paper; first author.
    'https://github.com/ivalab/grasp_multiObject_multiGrasp': 'https://github.com/ivalab/grasp_multiObject_multiGrasp',   # README says implementation of this RA-L work; authors' lab code.
    'https://github.com/ethz-adrl/towr': 'https://github.com/ethz-adrl/towr',   # README cites this RA-L paper; authors' TOWR library.
    'https://github.com/Enri2077/realtime-manifold-mesh-reconstructor': 'https://github.com/Enri2077/realtime-manifold-mesh-reconstructor',   # README says it implements this paper (Piazza et al. RA-L 2018) and cites it; author's code.
    'https://github.com/SunggooJung/ADR_TX1': 'https://github.com/SunggooJung/ADR_TX1',   # README cites this paper; first author's ROS code.
    'https://github.com/kanezaki/goselo_caffe': 'https://github.com/kanezaki/goselo_caffe',   # README names this paper with DOI; first author's demo code and models.
    'https://github.com/KavehFathian/QuEst': 'https://github.com/KavehFathian/QuEst',   # Description and README name QuEst paper; first author's C++ code.
    'https://github.com/seunghyunhan/deep-characterization-soft-sensor': 'https://github.com/seunghyunhan/deep-characterization-soft-sensor',   # Description: implementation of this paper; first author's code.
    'https://github.com/uzh-rpg/rpg_public_dronet': 'https://github.com/uzh-rpg/rpg_public_dronet',   # Code for DroNet, cites this paper's DOI; authors' lab (uzh-rpg).
})
