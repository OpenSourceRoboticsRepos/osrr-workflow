"""IROS 2021 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2021/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2021/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/chauncygu/Safe-Reinforcement-Learning-Baselines': '',   # a third party's list of safe RL baselines
    'https://github.com/zpliulab/DigNet': '',                      # unrelated gene regulatory network project with a similar name
    'https://github.com/distillpub/template': '',                  # Distill web template of the project page
    'https://github.com/IEEE-ITSS-OpenHub/Resource---Emerging-Mixed-Traffic-of-AV-and-HDV': '',   # resource list
    # 'https://github.com/gtrll/gpmp2': '' removed: rule 2, the paper's project page (sites.google.com/view/jistplanner) links its Code to gpmp2/tree/main/projects/jist
    'https://github.com/weihaosky/MFuseNet': 'https://github.com/weihaosky/SMVmatching',   # MFuseNet is the first author's ICRA 2020 paper; SMVmatching is this paper's official code
    'https://github.com/yale-sean/social': 'https://github.com/yale-sean/social_sim_web',   # '_' lost in the PDF ("social sim web")
    'https://github.com/tzanis-anevlavis/cis2m': '',               # co-author's library from an earlier paper (controlled invariant sets), not this paper's code (rules 2/3: found by the GitHub search, not named by the paper)
})
PICK.update({
    '10.1109/IROS51168.2021.9636039': 'https://github.com/ignc-research/arena-rosnav',    # "We made the code publicly available under" ('-' lost in the PDF)
    '10.1109/IROS51168.2021.9636795': 'https://github.com/ApolloAuto/apollo',             # "The implementation has been released in Apollo 6.0" (authors' platform, modules/planning); rule 2: kept, the paper says so
    '10.1109/IROS51168.2021.9636444': 'https://github.com/monimoyb/LeadFollowRobots',     # "The source codes are in"
    '10.1109/IROS51168.2021.9635851': 'https://github.com/TAMS-Group/tams_tactile_sensor_array',   # "Software: ... tams tactile sensor array" (name broken at '_')
    '10.1109/IROS51168.2021.9636493': 'https://github.com/HIRO-group/ros_robotic_skin',   # authors' lab ROS package for the robotic skin
    '10.1109/IROS51168.2021.9636020': 'https://github.com/hiwonjoon/IROS2021_SORS',       # "Code:" (co-author W. Goo; the PDF hyperlink gives IROS2021_SORS)
    '10.1109/IROS51168.2021.9636040': 'https://github.com/93won/mmp',                     # "open-sourcing of proposed SLAM algorithm (available at"
    '10.1109/IROS51168.2021.9636345': 'https://github.com/newdexterity/FMGinterface',     # authors' lab, the open-source armband interface
    '10.1109/IROS51168.2021.9636414': 'https://github.com/safoex/aoc',                    # first author's repository (active object classification)
    '10.1109/IROS51168.2021.9636753': 'https://github.com/ZJU-FAST-Lab/visPlanner',       # authors' lab, visibility-aware planner
    '10.1109/IROS51168.2021.9636206': 'https://github.com/tntek/GKD',                     # "The code is available on"
    '10.1109/IROS51168.2021.9636463': 'https://github.com/xupei0610/KDMA',                # first author's, "[IROS2021]"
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
    'https://github.com/arindamrc/DDPFF': 'https://github.com/arindamrc/DDPFF',   # README says accompanying code for this IROS 2021 paper; first author.
    'https://github.com/GrauleM/somo': 'https://github.com/GrauleM/somo',   # SoMo framework by the first author (Graule); README does not cite the paper but is the named tool.
    'https://github.com/CASIA-RoboticFish/FBUS-EKF': 'https://github.com/CASIA-RoboticFish/FBUS-EKF',   # Repo title/description is the paper title; authors' lab (CASIA RoboticFish) code.
    'https://github.com/HongbiaoZ/dsv_planner': 'https://github.com/HongbiaoZ/dsv_planner',   # README cites this DSVP IROS 2021 paper; first author's code.
    'https://github.com/zju3dv/coxgraph': 'https://github.com/zju3dv/coxgraph',   # Description says code for this Coxgraph IROS 2021 paper; ZJU authors' lab.
    'https://github.com/cursi36/Kalibrot': 'https://github.com/cursi36/Kalibrot',   # README cites this Kalibrot IROS 2021 paper; first author's code.
})
