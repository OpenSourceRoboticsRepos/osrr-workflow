"""RAL 2019 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2019/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2019/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/SignalImageCV/scancontext': '',              # third-party copy of Scan Context (the authors' IROS 2018 paper), not this paper's code
    'https://github.com/onlytailei/carla_cil_pytorch': '',           # first author's code for another paper (uncertainty-aware driving), not VR-Goggles
    'https://bitbucket.org/account/user': '',                        # Bitbucket account page (cut from a projects URL), no repository
    'https://github.com/openai/baselines': '',                       # RL baselines the paper uses
    'https://github.com/dqrobotics/learning-dqrobotics-in-matlab': '',   # DQ Robotics tutorials, not the paper's code
    'https://github.com/leggedrobotics/SimBenchmark': '',            # others' physics-engine benchmark
    'https://github.com/google/cluster-data': '',                    # Google trace dataset the paper uses
    'https://github.com/PhilippeMorere/learning-toplan-hierarchically': 'https://github.com/PhilippeMorere/learning-to-plan-hierarchically',   # '-' lost at a line break ("Python code available at")
    'https://github.com/security/advanced-security': 'https://github.com/ethz-asl/voxblox-plusplus',   # GitHub page picked from the project site; rule 3: kept, the abstract names it ("Code is available at https://github.com/ ethz-asl/voxblox-plusplus")
    # 'https://bitbucket.org/pchorak/contact_models': '' removed: rule 1, own code, repository gone ("The code for the experiments is available at", IEEE PDF)
    'https://github.com/JakobEngel/dso': '',                         # DSO, others' code the paper builds on
    # 'https://bitbucket.org/tsandy/confusion': '' removed: rule 1, own code, repository gone (local clone in repos/)
    'https://github.com/inria-larsen/activity-recognitionprediction-wearable': 'https://github.com/inria-larsen/activity-recognition-prediction-wearable',   # '-' lost at a line break
    'https://github.com/BerkeleyAutomation/fcgqcnn': 'https://github.com/BerkeleyAutomation/gqcnn',   # fcgqcnn is only the gh-pages project page; the FC-GQ-CNN code is in the lab's gqcnn (rule 2/3: the project page's Code section says it is an extension of GQ-CNN)
    'https://github.com/aspek1/JointCurvatureOptimisation': '',      # another paper's repo, cited as an example of reuse problems
    'https://github.com/tzutalin/labelImg': '',                      # annotation tool the paper uses
})
PICK.update({
    '10.1109/LRA.2019.2926680': 'https://github.com/dsaldana/modquad-firmware',   # "The ModQuad firmware is available at" (IEEE PDF), first author
    '10.1109/LRA.2019.2928780': 'https://github.com/dledr/edr_daml',             # "has been open sourced and made publicly available" (IEEE PDF)
    '10.1109/LRA.2019.2927953': 'https://github.com/CUHK-BRME/dvrk_gravity_comp_icra_ws',   # authors' lab (CUHK), dVRK gravity compensation (arXiv PDF link)
    '10.1109/LRA.2019.2930425': 'https://github.com/wangyida/VO-handpose',       # co-author's repo named after the method (IEEE PDF footnote)
    '10.1109/LRA.2019.2932570': 'https://github.com/AIRCAP/AIRCAP',              # authors' project repo; README describes this RA-L 2019 active-perception formation planner
    '10.1109/LRA.2019.2923949': 'https://github.com/ctu-mrs/vns-prm-pop',        # "Method implementation ... available at" (IEEE PDF)
    '10.1109/LRA.2019.2924846': 'https://github.com/yasinalm/DRL-CapsuleEndoscopeControl',   # "The project source code is available at" (IEEE PDF); '-' lost in the PDF
    '10.1109/LRA.2019.2891432': 'https://github.com/dlr1516/grd',               # first author's repo named after the method (GRD, IEEE PDF footnote)
    '10.1109/LRA.2019.2900840': 'https://github.com/UCTMechatronics/orthogonal-collocation-with-contacts',   # first author's lab (UCT), the paper's method (arXiv PDF)
    '10.1109/LRA.2018.2881296': 'https://github.com/raaslab/resilient_target_tracking',   # last author's lab, named after the paper (arXiv PDF footnote)
    '10.1109/LRA.2019.2932610': 'https://gitlab.idiap.ch/rli/pbdlib-python',   # rule 1: own code, repository gone; rule 2: the paper says its code is in the lab's library ("Accompanying Python codes and videos are available at", arXiv PDF)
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
    'https://github.com/HamlynRobotics/WSRender_V0.0': 'https://github.com/HamlynRobotics/WSRender_V0.0',   # README gives this paper's exact title and abstract; authors' MATLAB toolbox.
    'https://github.com/NaokiAkai/als_ros': 'https://github.com/NaokiAkai/als_ros',   # Author's als_ros implements the misalignment recognition method and cites this paper as ref [4] (main citation is a later JFR paper).
    'https://github.com/marcocognetti/FrankaEmikaPandaDynModel': 'https://github.com/marcocognetti/FrankaEmikaPandaDynModel',   # README says it holds the code of this paper; authors' code.
    'https://github.com/uzh-rpg/vimo': 'https://github.com/uzh-rpg/vimo',   # README cites this VIMO paper; authors' lab (uzh-rpg) code.
    'https://github.com/JS-RML/dexterous_ungrasping': 'https://github.com/JS-RML/dexterous_ungrasping',   # README says the package also implements Shallow-Depth Insertion; authors' lab (JS-RML).
    'https://github.com/yang3kui/triangulation_IRMP': 'https://github.com/yang3kui/triangulation_IRMP',   # README cites this paper with DOI; first author's C++ code.
    'https://github.com/jsvacha/observability_analysis': 'https://github.com/jsvacha/observability_analysis',   # Description names this paper; author's Mathematica observability notebooks (ObsAnalysis1).
    'https://github.com/HKUST-Aerial-Robotics/Teach-Repeat-Replan': 'https://github.com/HKUST-Aerial-Robotics/Teach-Repeat-Replan',   # README lists this RA-L paper; authors' lab system containing its global spatial-temporal planner.
    'https://github.com/d-vo/collab_orb_slam2': 'https://github.com/d-vo/collab_orb_slam2',   # Description and README cite this paper; first author's code.
})
