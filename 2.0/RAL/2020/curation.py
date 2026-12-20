"""RAL 2020 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2020/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2020/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/fmfn/BayesianOptimization': '',              # library the paper uses
    'https://github.com/balakumar-s/bih_dataset': '',                # benchmark dataset only (spreadsheets), no code
    'https://github.com/vikshree/QA_PersonSearchLanguageData': '',   # QA dataset only, no code
    # 'https://github.com/sollynoay/Sonar-simulator-blender': 'https://github.com/sollynoay/ACMarker' removed: rule 3, the paper does not name ACMarker and its README does not name the title; Sonar-simulator-blender's README names the paper's exact title, so the automatic pick stays
    'https://github.com/tysik/obstacle': '',                         # others' obstacle detector the paper uses
    'https://github.com/allen-adastra/algebraic': 'https://github.com/allen-adastra/algebraic_moments',   # "_moments" lost at a line break ("The source code with examples can be found at")
    'https://github.com/Huizerd/tinysnn': 'https://github.com/Huizerd/evolutionary',   # tinysnn is the first author's SNN library; evolutionary is the paper's evolution code (footnote 2)
    'https://github.com/alapkshisagar/handover-gaze-annotations': '',   # annotations (data) only, and the URL is misspelt
    'https://github.com/Aerial-Robotics-Laboratory/TiltDrone': '',   # does not exist, not found under the lab's repositories (rule 1 not applied: the PDF says "detailed diagrams are provided on our GitHub page", not code)
    'https://github.com/micheleantonazzi/intelligent-systems': '',   # student paper summaries, unrelated
    'https://bitbucket.org/wvufarolab/vector-fieldlanding': 'https://bitbucket.org/wvufarolab/vector-field-landing',   # '-' lost at a line break ("MATLAB and Python implementations of our method")
    'https://github.com/GeorgeDu/vision-based-robotic-grasping': '',   # awesome list
    'https://github.com/isarlab-departmentengineering/DRL-VLN': 'https://github.com/isarlab-department-engineering/DRL-VLN',   # rule 1 check: not gone, '-' lost at a line break ("the code at", IEEE PDF); the corrected URL exists
    'https://github.com/OpenSLAM-org/openslam_gmapping': '',         # others' SLAM package
    'https://github.com/cschoeller/constant': 'https://github.com/cschoeller/constant_velocity_pedestrian_motion',   # name cut at a space in the PDF ("Code at")
    'https://gitlab.cs.washington.edu/bolingy/rubikscube-benchmark': 'https://gitlab.cs.washington.edu/bolingy/rubiks-cube-benchmark',   # "The source code and instructions": '-' lost in the PDF
    'https://github.com/dsaldana/modquad-simulator': '',             # the lab's earlier ModQuad simulator, adapted by the paper, not its code
    'https://gitlab.com/wanweiwei07/wrs': 'https://github.com/wanweiwei07/wrs',   # moved to GitHub; the co-author's WRS framework holding the planner
    'https://github.com/DartEnv/dart-env': '',                       # simulation environment the paper uses
    'https://github.com/cpezzato/active': 'https://github.com/cpezzato/active_inference',   # name cut at '_' in the PDF; first author's controller code
    'https://github.com/rospix/rospix3': '',                         # Timepix detector driver of the lab, not the localization method
    'https://bitbucket.org/AlbertoDallaLibera/gip': 'https://bitbucket.org/AlbertoDallaLibera/gip_kernel',   # "gip kernel" split in the PDF; first author's kernel code
    'https://github.com/janinethoma/geometrically_mappable': '',     # does not exist; not among the first author's repositories (rule 1 not applied: only in the arXiv metadata, no "our code" sentence, no clone or earlier record)
    'https://github.com/huangjiancong1/gym_baxter': '',              # rule 2: a co-author's Baxter MuJoCo environment the paper uses for an appendix experiment, not the ITER code
})
PICK.update({
    '10.1109/LRA.2020.3010720': 'https://github.com/swchui/VTFSA',             # "source code at" (IEEE PDF)
    '10.1109/LRA.2020.3010462': 'https://github.com/MarcToussaint/20-IROS-ForceBased',   # first author's repo for this paper (arXiv PDF footnote)
    '10.1109/LRA.2020.3011351': 'https://github.com/hithmh/Actor-critic-with-stability-guarantee',   # first author's repo named after the paper (arXiv PDF link)
    '10.1109/LRA.2020.3015449': 'https://github.com/utiasSTARS/robust-latent-srl',   # "See ... for code and supplementary material" (arXiv PDF)
    '10.1109/LRA.2020.2983699': 'https://github.com/apsabelhaus/tiso',          # first author's tensegrity inverse statics optimization code (arXiv PDF)
    '10.1109/LRA.2020.2967659': 'https://github.com/utiasSTARS/matchable-image-transforms',   # authors' lab, named after the paper (arXiv PDF)
    '10.1109/LRA.2020.2970619': 'https://github.com/ori-goals/lfd-min-human-effort',   # authors' group, named after the paper (arXiv PDF)
    '10.1109/LRA.2020.2970987': 'https://github.com/smithjoshua001/ARDL',       # first author's repo (arXiv PDF footnote)
    '10.1109/LRA.2020.2970665': 'https://github.com/cyb1212/SM-RAL',            # first author's repo with the broadcast communication code (zipped) (IEEE PDF)
    '10.1109/LRA.2020.2970944': 'https://bitbucket.org/RoboticsControlLab/davincimtmforcesensor',   # "we have made all of our work (software, CAD, etc.) available" (IEEE PDF)
    '10.1109/LRA.2020.2972893': 'https://github.com/teguhSL/memmo_for_trajopt_codes',   # "The codes to run the experiments are provided in" (arXiv PDF), first author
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
    'https://github.com/sollynoay/Sonar-simulator-blender': '',   # doubtful, see review_doubtful.md: Authors' sonar simulator cites ACMarker among several papers, but it is a simulation tool, not the marker system itself.
    'https://github.com/leggedrobotics/perceptive_mpc': 'https://github.com/leggedrobotics/perceptive_mpc',   # README gives this paper with DOI; authors' lab code.
    'https://github.com/leggedrobotics/vitruvio': 'https://github.com/leggedrobotics/vitruvio',   # Repository is the Vitruvio leg design toolbox named in the title; authors' lab (leggedrobotics), MATLAB code (paper not cited in README).
    'https://github.com/UnknownFreeOccupied/ufomap': 'https://github.com/UnknownFreeOccupied/ufomap',   # README cites this paper with DOI; authors' code.
    'https://github.com/ahandsomeperson/LiPMatch': 'https://github.com/ahandsomeperson/LiPMatch',   # README cites this paper; first author's code.
    'https://github.com/jsvacha/observability_analysis': 'https://github.com/jsvacha/observability_analysis',   # README lists this paper for ObsAnalysis2.nb; author's Mathematica notebook.
    'https://github.com/paul007pl/ECG': 'https://github.com/paul007pl/ECG',   # README says it is based on this paper; sole author's code.
    'https://github.com/menandro/vfs': 'https://github.com/menandro/vfs',   # README: implementation of this RA-L paper; first author's code.
    'https://github.com/BoomFan/PPLP': 'https://github.com/BoomFan/PPLP',   # README cites this paper with DOI; first author's code.
    'https://github.com/CORSMAL/Benchmark': 'https://github.com/CORSMAL/Benchmark',   # Benchmark repository linking this paper's DOI; authors' project (CORSMAL) with protocol and baseline code.
    'https://github.com/MubarizZaffar/CoHOG_Results_RAL2019': 'https://github.com/MubarizZaffar/CoHOG_Results_RAL2019',   # README cites this paper; first author's results plus Python implementation.
    'https://github.com/GreamDesu/VibeRo-Unity3D': 'https://github.com/GreamDesu/VibeRo-Unity3D',   # README has this paper's title; Unity project by co-authors Yelenov and Adilkhanov.
    'https://github.com/ori-arg/gaitmesh': 'https://github.com/ori-arg/gaitmesh',   # README asks to cite this paper; authors' lab (Oxford ORI) code.
})
