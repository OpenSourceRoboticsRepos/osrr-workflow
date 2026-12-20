"""ICRA 2023 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2023/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2023/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

# Hand review of the automatic picks (review.html, 2026-12-15): '' rejects a repository that is not the paper's
# code (a library or tool it uses, a dataset, an awesome list, a profile page).
URL_REVIEW = {
    'https://github.com/kev-in-ta/12e': 'https://github.com/kev-in-ta/l2e',        # 'l2e' garbled to '12e' in the IEEE abstract
    'https://github.com/IntelligentControlSystems/crs': 'https://gitlab.ethz.ch/ics/crs',  # the paper links the ETH GitLab original
    'https://github.com/bakshienator77/bakshienator77': '',          # the author's profile page
    'https://github.com/DirtyHarryLYL/Transformer-in-Vision': '',    # awesome list
    'https://github.com/zhulf0804/3D-PointCloud': '',                # awesome list
    'https://github.com/stack-of-tasks/pinocchio': '',               # library the paper uses
    'https://github.com/magicleap/SuperGluePretrainedNetwork': '',   # method the paper uses
    'https://github.com/mp4096/discrete-frechet-distance': '',       # tool the paper uses
    'https://github.com/OctoMap/octomap': '',                        # library
    'https://github.com/ntutangyun/highway-interchange-dataset-website': '',  # the dataset's web page
    'https://github.com/textiles-lab/knitout': '',                   # file format the paper uses
    'https://github.com/makezur/agenticSTAR': '',                    # a later project (2026) linked from the author's page
    'https://github.com/microsoft/airsim': '',                       # simulator
    'https://github.com/HR-zju/ZJU-Radar-Dataset': '',               # a dataset
}

# Picked by hand from the PDF candidates (review.html). Not picked: tools and baselines (py_trees, LBFGS-Lite,
# A1-QP-MPC-Controller, evo, libSGM, ...), datasets and object lists (HouseholdClothingBenchmark, UAV-Fault-Dataset,
# sobti2023-icra-data), supplementary material (Human-Robot-Dog-Tactile-Interaction), links that no longer resolve
# (skinet-release).
PICK = {
    '10.1109/ICRA48891.2023.10161150': 'https://github.com/armlabstanford/DenseTact',
    '10.1109/ICRA48891.2023.10160972': 'https://github.com/ethz-asl/bt_fsm_comparison',
    '10.1109/ICRA48891.2023.10160330': 'https://github.com/ZJU-FAST-Lab/3D2M-planner',
    '10.1109/ICRA48891.2023.10160359': 'https://github.com/hsp-iit/multi-tactile-6d-estimation',
    '10.1109/ICRA48891.2023.10161387': 'https://github.com/zkytony/genmos_object_search',
    '10.1109/ICRA48891.2023.10160595': 'https://github.com/offroad-robotics/rt-fmt-icra',
    '10.1109/ICRA48891.2023.10161014': 'https://github.com/StephenCarlson/MiniHawk-VTOL',
    '10.1109/ICRA48891.2023.10160865': 'https://github.com/aidan-curtis/movo',
    '10.1109/ICRA48891.2023.10160699': 'https://github.com/robotic-vision-lab/Virtual-Reality-Robotic-Workspace',
    '10.1109/ICRA48891.2023.10160768': 'https://github.com/UTS-CAS/gp_comet',      # cut at the line break in the PDF
    '10.1109/ICRA48891.2023.10161501': 'https://github.com/craigiedon/CarlaStuff',
    '10.1109/ICRA48891.2023.10161301': 'https://github.com/mohshahab/Tetra_Simulink',
    '10.1109/ICRA48891.2023.10160474': 'https://github.com/comp-rob2b/modelling-tools',
    '10.1109/ICRA48891.2023.10160827': 'https://github.com/YotamGurfinkel/DeepLearningOnDevice',
    '10.1109/ICRA48891.2023.10161338': 'https://github.com/Huck-KIT/ICRA2023',
    '10.1109/ICRA48891.2023.10160457': 'https://github.com/Stanford-NavLab/rover',
    '10.1109/ICRA48891.2023.10160392': 'https://github.com/kasperjo/MixedObservableRRT',
    '10.1109/ICRA48891.2023.10160639': 'https://github.com/NaokiAkai/als_ros',
    '10.1109/ICRA48891.2023.10161452': 'https://github.com/DTU-PAS/Ships-Classification',
    '10.1109/ICRA48891.2023.10161576': 'https://github.com/iHubData-Mobility/public-CueCAn',
    '10.1109/ICRA48891.2023.10160352': 'https://github.com/paradise-fi/RoFI',
    '10.1109/ICRA48891.2023.10160693': 'https://github.com/ami-iit/paper_pasandi_2023_icra-joint-limit-avoidance',  # cut in the PDF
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
    'https://github.com/StephLin/LIO-SEGMOT': 'https://github.com/StephLin/LIO-SEGMOT',   # README: official implementation of this ICRA 2023 paper; owner is author Lin
    'https://github.com/divyakraman/DIFFAR2022_DifferentiableFrequencyBasedDisentanglement': 'https://github.com/divyakraman/DIFFAR2022_DifferentiableFrequencyBasedDisentanglement',   # README names this ICRA 2023 paper; owner is author Kothandaraman; code
    'https://github.com/SensorsINI/Control_Toolkit': 'https://github.com/SensorsINI/Control_Toolkit',   # Toolkit implements RPGD and asks to cite this ICRA 2023 paper; SensorsINI, author Delbruck's lab
    'https://github.com/zarathustr/CORO': '',   # Code of a later IJRR submission with different author list; does not mention this ICRA 2023 paper
})
