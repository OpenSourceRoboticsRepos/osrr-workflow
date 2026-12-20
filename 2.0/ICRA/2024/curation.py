"""ICRA 2024 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2024/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2024/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

# Hand review of the automatic picks (review.html, 2026-12-15): a corrected URL for names broken by the PDF or
# IEEE text, '' for a repository that is not the paper's code (dataset, tool it uses, awesome list, another paper).
URL_REVIEW = {
    'https://github.com/PerceptionRobotique/libPeRbase': 'https://github.com/PerceptionRobotique/libPeR_base',  # '_' lost in the abstract
    'https://github.com/oguzhanilter/Semantically-Guided-Feature-Matchingfor-Visual-SLAM': 'https://github.com/oguzhanilter/Semantically-Guided-Feature-Matching-for-Visual-SLAM',
    'https://github.com/daniellawson9999/merging-decision-transformer': 'https://github.com/daniellawson9999/merging-decision-transformers',
    'https://github.com/ryrobotics/air': 'https://github.com/ryrobotics/air_bumper',            # cut at the line break
    'https://github.com/mattivahs/pfcbf': 'https://github.com/mattivahs/pfcbf_ros2',             # cut at the line break
    'https://github.com/IbrahimSquared/visibility-heuristicpath-planner': 'https://github.com/IbrahimSquared/visibility-heuristic-path-planner',
    'https://github.com/ros-acceleration/community': 'https://github.com/robotperf/benchmarks',  # the paper links the benchmarks
    'https://github.com/ntnu-arl/underwater-datasets': '',          # a dataset
    'https://github.com/kubelvla/mine-and-forest-radar-dataset': '', # a dataset
    'https://github.com/jackyzengl/THUD_Dataset_Overview': '',      # a dataset
    'https://github.com/Dingrui-Wang/ESP-Dataset': '',              # a dataset
    'http://github.com/KumarRobotics/MOCHA': 'https://github.com/KumarRobotics/MOCHA',  # http link in the arXiv metadata
    'https://github.com/igncresearch/HabitatDyn-2.0': '',           # a dataset
    'https://github.com/timscargill/VIP-Datasets': '',              # a dataset
    'https://github.com/hila-chefer/Transformer-Explainability': '', # method the paper uses
    'https://github.com/just-the-docs/just-the-docs': '',           # the project page's theme
    'https://github.com/gira3d/gira3d-docs': '',                    # documentation only
    'https://github.com/minaek/reward_design_with_llms': '',        # another paper by the same author
    'https://github.com/DirtyHarryLYL/LLM-in-Vision': '',           # awesome list
    'https://github.com/mbreuss/diffusion-literature-for-robotics': '',  # awesome list
}

# Picked by hand from the PDF candidates (review.html), and the old workflow's GitHub search matches that 2.0's
# search missed (checked by hand then). Not picked: tools the papers use (pybullet-gym, stable-baselines3, spaCy,
# cartographer) and links that no longer resolve (cvas-ug/telesim).
PICK = {
    '10.1109/ICRA57147.2024.10611143': 'https://gitlab.com/rahm-lab/robogrind-surfacetreatment',
    '10.1109/ICRA57147.2024.10611045': 'https://github.com/mit-biomimetics/ORCAgym',
    '10.1109/ICRA57147.2024.10611413': 'https://github.com/unl-nimbus-lab/phys',
    '10.1109/ICRA57147.2024.10610399': 'https://github.com/adamseew/rb5',
    '10.1109/ICRA57147.2024.10611147': 'https://github.com/multirobot-use/task_planner',
    '10.1109/ICRA57147.2024.10611247': 'https://github.com/zw199502/LSTM_EGO',
    '10.1109/ICRA57147.2024.10611156': 'https://github.com/machines-in-motion/force_observer',
    '10.1109/ICRA57147.2024.10610951': 'https://github.com/ami-iit/paper_sorrentino_2024_icra_robot-dynamics-estimation',
    '10.1109/ICRA57147.2024.10610572': 'https://github.com/ntnu-arl/colpred_nmpc',
    '10.1109/ICRA57147.2024.10610689': 'https://github.com/KochdumperNiklas/MotionPlanner',
    '10.1109/ICRA57147.2024.10611150': 'https://github.com/jiangpin-legend/T-TDT',
    '10.1109/ICRA57147.2024.10611005': 'https://github.com/boschresearch/remroc',
    '10.1109/ICRA57147.2024.10609993': 'https://github.com/sydney-machine-learning/pedestrianpathprediction',
    '10.1109/ICRA57147.2024.10611008': 'https://github.com/RongguangWu/OTD',
    '10.1109/ICRA57147.2024.10611277': 'https://github.com/andvg3/Grasp-Anything',   # linked from the project page
    '10.1109/ICRA57147.2024.10610343': 'https://github.com/newdexterity/Open-Biomanual-Manipulation-System',  # old GitHub search
}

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
    'https://github.com/Robotics-STAR-Lab/REMANI-Planner': 'https://github.com/Robotics-STAR-Lab/REMANI-Planner',   # README: this ICRA'24 paper; authors' lab org
    'https://github.com/RobotFormAndFunction/Springtail_microrobot': 'https://github.com/RobotFormAndFunction/Springtail_microrobot',   # README cites this ICRA 2024 paper; hardware (PCB, mechanical) and firmware; author St. Pierre's lab
    'https://github.com/NaivPhys4RP/naivphys4rp': '',   # doubtful, see review_doubtful.md: NaivPhys4RP system repo (first author's project org) lists this paper among several publications; main cited paper is Humanoids 2022
    'https://github.com/Pyxel0524/SeqLGPR': 'https://github.com/Pyxel0524/SeqLGPR',   # README: implementation, cite this ICRA 2024 paper; owner is author Pengyu Zhang
    'https://github.com/ignc-research/HabitatDyn': '',   # Earlier HabitatDyn (v1, 2023) dataset repo, not HabitatDyn 2.0; mostly dataset with eval scripts
    'https://github.com/terzakig/RRP': 'https://github.com/terzakig/RRP',   # README: implementation of this ICRA24 paper; owner is author Terzakis
    'https://github.com/AdityaNG/TrajNet': 'https://github.com/AdityaNG/TrajNet',   # README: this ICRA 2024 paper; owner is author Aditya NG; code
    'https://github.com/InteractiveComputerGraphics/stark': 'https://github.com/InteractiveComputerGraphics/stark',   # README links this ICRA'24 STARK paper; InteractiveComputerGraphics, author Bender's group
})
