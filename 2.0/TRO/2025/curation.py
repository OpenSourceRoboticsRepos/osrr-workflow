"""TRO 2025 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2025/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2025/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/stephane-caron/proxqp_balancer': 'https://github.com/Simple-Robotics/proxsuite',   # an example application; ProxQP itself is in ProxSuite (the authors')
    'https://github.com/souljaboy764/human_robot_interaction_data': 'https://github.com/souljaboy764/mild-hri',   # data of an earlier paper; MILD (this paper) code is mild-hri by the same author
    'https://github.com/MetaSLAM/GPRS': '',                             # a list of place-recognition papers
    'https://github.com/MI-BioLab/continual-learning-': 'https://github.com/MI-BioLab/continual-learning-regions',   # name cut at a line break
    'https://github.com/hmf21/AerialVL': '',                            # dataset repo of an earlier paper (rosbags for GeoVINS); no GeoVINS code
    'https://github.com/XushengLuo92/Hierarchical-LTLSTAP': 'https://github.com/XushengLuo92/Hierarchical-LTL-STAP',   # hyphen lost
    'https://github.com/Ho-labjaist/protac': 'https://github.com/Ho-lab-jaist/protac',   # hyphen lost
    'https://github.com/ROAM-Lab-ND/generalized': 'https://github.com/ROAM-Lab-ND/generalized_rbda',   # underscore lost ("generalized rbda")
    'https://github.com/ouster-lidar/ouster_example': 'https://github.com/SenseRoboticsLab/CURL-SLAM',   # sensor SDK; the paper's own code is CURL-SLAM (footnote 1)
    'https://github.com/HKUST-Aerial-Robotics/GSLIVO': 'https://github.com/HKUST-Aerial-Robotics/GS-LIVO',   # hyphen lost
    'https://github.com/HITSZ-NRSL/terrain-aware-': 'https://github.com/HITSZ-NRSL/terrain-aware-planning',   # name cut ("planning.git" on another line)
    'https://github.com/zefew6/LearnOpt_Motion_Planning': '',           # unrelated GitHub search hit
    'https://github.com/autodiff/autodiff': '',                         # a library the paper uses
    'https://github.com/IbrahimSquared/accelerated-RSplanner': 'https://github.com/IbrahimSquared/accelerated-RS-planner',   # hyphen lost
    'https://github.com/isri-aist/MOVPR_downloader': 'https://github.com/PerceptionRobotique/VisualGyroscope',   # dataset downloader; "Our open-source implementation ... VisualGyroscope repository" (footnote 5)
    'https://github.com/abonzini/': '',   # rule 3: the PDF names only the user page; GPUtil (the earlier correction) was chosen from the account and its README does not name the title
    'https://github.com/jrl-umi3218/mc_rtc': '',   # rule 2: the lab framework the experiments run on ("Whole-body control is achieved using the mc_rtc ... framework", IEEE PDF), not the paper's code
    'https://github.com/NPU-RCIR/GPO-Preint': '',   # rule 3 (and 4): a GitHub-search hit, the repository of a later paper by the same lab, which only releases AsynEIO's raw trajectory results; README does not name this title
    'https://github.com/jlaserna/CliReg-Matcher': '',                   # does not exist; was the dataset link anyway
    'https://github.com/HuangShifengHUST/AnaAp.PhyConst': 'https://github.com/HuangShifengHUST/AnaAp.PhyConst.ExcitOptimi.DynIDen',   # name cut at a line break
    'https://gitlab.com/roboticsNU/Teleoperation_haptic_': 'https://gitlab.com/roboticsNU/Teleoperation_haptic_AR',   # name cut ("AR" on another line)
    'https://github.com/tud-amr/mpc': 'https://github.com/tud-amr/mpc_planner',   # underscore lost ("mpc planner"); first author's planner
    'https://github.com/dexin-wang/Hierarchical': 'https://github.com/dexin-wang/Hierarchical-Diffusion-Policy',   # name cut; first author's repo
})
PICK.update({
    '10.1109/TRO.2025.3626619': 'https://github.com/SYSU-HILAB/am-planner',   # authors' lab (X. Lyu), the paper's planner
    '10.1109/TRO.2025.3595674': 'https://github.com/machines-in-motion/mim_solvers',   # "The optimization software ... available open-source"
    '10.1109/TRO.2025.3582816': 'https://github.com/aslali/lead-follow-cobot-simulation',   # first author's simulation code (the other link is data)
    '10.1109/TRO.2025.3582836': 'https://github.com/EduardoSebastianRodriguez/phMARL',   # first author's code
    '10.1109/TRO.2025.3582812': 'https://github.com/grvcPerception/prob_mesh_mapping',   # "C++ implementations & experimental flight datasets"
    '10.1109/TRO.2025.3577030': 'https://github.com/DLR-RM/PK-ROKED',   # authors' lab (DLR); repository still empty
    '10.1109/TRO.2025.3548528': 'https://github.com/CRL-Technion/IRIS-UU',   # "The implementation IRIS-U2 algorithm is available at"
    '10.1109/TRO.2025.3539192': 'https://github.com/Data-Science-in-Mechanical-Engineering/hci-gibo',   # "The code of HCI-GIBO and S-HCI-GIBO ... available at"
    '10.1109/TRO.2024.3508053': 'https://github.com/QVPR/VPRSNN',       # authors' lab; "Code for our IEEE TRO + ... papers"
    '10.1109/TRO.2024.3508141': 'https://github.com/ffi-no/Paper-ptz-subpix-accuracy',   # authors' (FFI) code for the paper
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_TRO.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/jrl-umi3218/mc_rtc': '',  # the paper uses the mc_rtc framework, does not say its code is in it (rule 2)
    'https://github.com/autodiff/autodiff': '',  # automatic differentiation library the paper uses
    'https://github.com/jlaserna/CliReg-Matcher': '',  # the PDF says "the 540 instance dataset is publicly available in GitHub" (rule 4); repo gone
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/Simple-Robotics/aligator': 'https://github.com/Simple-Robotics/aligator',   # Aligator (formerly Simple-Robotics/proxddp) is the ProxDDP implementation; README cites this paper.
    'https://github.com/stack-of-tasks/pinocchio': '',   # doubtful, see review_doubtful.md: Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.
})
