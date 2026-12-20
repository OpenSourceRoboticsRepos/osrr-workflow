"""RAL 2017 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2017/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2017/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/LenaShengzhen/AerialRobotics': 'https://github.com/sikang/DecompUtil',   # third-party reimplementation; the first author's DecompUtil README cites this paper (SFC); rule 3: its README names the paper's exact title
    'https://github.com/raulmur/ORB_SLAM2': '',             # ORB-SLAM2, the authors' other paper; the visual-inertial system was not released there
    'https://github.com/kyamagu/mexopencv': '',             # MATLAB-OpenCV library the paper uses
    'https://github.com/star2dust/Robotics-Toolbox': '',    # third-party toolbox extension, not the paper's code
    'https://git-amd.tuebingen.mpg.de/open-source/hand_tracking_dataset': '',   # dataset, and the URL no longer exists
    'https://github.com/lis-epfl/MAVRIC_Library': 'https://github.com/lis-epfl/SwarmSimulator',   # rule 2: MAVRIC is the lab's autopilot library (footnote: the robot's wiki); rule 1: own code, repository gone ("The swarm simulator code is available at", IEEE PDF fn. 4; the quadrotor C code, lis-epfl/myCopter, fn. 6, is gone too)
})
PICK.update({
    '10.1109/LRA.2017.2708134': 'https://github.com/quangounet/bimanual',      # "The open-source code is available at" (arXiv PDF), last author's repo
    '10.1109/LRA.2016.2635686': 'https://github.com/halismai/bpvo',           # "An open-source implementation of the algorithm is freely available" (IEEE PDF), first author
    '10.1109/LRA.2017.2658940': 'https://github.com/knmcguire/EdgeFlow_matlab',   # first author's EdgeFlow implementation, footnote in the arXiv PDF
    '10.1109/LRA.2017.2661801': 'https://bitbucket.org/ramlab/ral_2016',   # rule 1: own code, repository gone ("In the supplementary documents,[1] MATLAB code that defines the dynamics ... is included", IEEE PDF)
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
    'https://github.com/saimanoj18/3DHoPD': 'https://github.com/saimanoj18/3DHoPD',   # README asks to cite this 3DHoPD paper; first author's code.
    'https://github.com/DiODeProject/KilobotArena': 'https://github.com/DiODeProject/KilobotArena',   # README asks to cite this ARK RA-L paper; DiODe project (authors) code.
    'https://github.com/jadarve/spherepix': 'https://github.com/jadarve/spherepix',   # README cites this Spherepix RA-L paper; first author's code.
    'https://github.com/ori-drs/pronto': 'https://github.com/ori-drs/pronto',   # Pronto README lists this RA-L 2017 paper among the publications to cite; authors' lab code.
    'https://github.com/OrebroUniversity/LT-Algorithm': 'https://github.com/OrebroUniversity/LT-Algorithm',   # README says implementation of the LT algorithm of this paper; Örebro (authors) code.
})
