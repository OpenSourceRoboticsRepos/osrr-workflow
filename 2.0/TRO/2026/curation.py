"""TRO 2026 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2026/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2026/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/infantone/nhdmp_data': '',                      # experimental data only (.mat and zip files)
    'https://github.com/NAIL-HNU/eAP_dataset': '',   # rule 4: the dataset's repository (README, assets, a release visualizer), no code of the method
    # rule 2 checked: quimortiz/dynoplan kept for 2025.3637148 ("For optimization, we extend dynoplan", the co-author's planner, IEEE PDF fn 1); doubtful
    'https://github.com/BaiShuanghao/Awesome-Robotics-Manipulation': '',   # awesome list for the survey
    'https://github.com/hgupt3/g2a': '',                                # does not exist; the PDF only names others' meshes (Text2Touch)
    'https://github.com/Kinovarobotics/kinova-ros': '',                 # robot driver used
    'https://github.com/fthdrsn/NBV': 'https://github.com/fthdrsn/NBV_object_recontruction',   # underscores lost
    'https://github.com/sixuli97/Optimal-Spherical-ConvexifiedReeds-Shepp-Paths': 'https://github.com/sixuli97/Optimal-Spherical-Convexified-Reeds-Shepp-Paths',   # hyphen lost
    # 'https://github.com/RViMLab/TRO2026_6D_Tip_Wrench_Estimation': '' removed: rule 1, own code (contribution 4: "an open-source software repository and dataset[1]", IEEE PDF), well-formed URL, not found; doubtful, may not be public yet
    'https://github.com/tesseract-robotics/tesseract_planning': '',     # a framework whose example is used
    'https://github.com/dazinovic/neural-rgbd-surface-reconstruction': '',   # another paper's code cited by the survey
    'https://github.com/just-the-docs/just-the-docs': '',               # project-page theme
    'https://github.com/lcm-proj/lcm': '',                              # communication library used
    'https://github.com/user-attachments/assets': '',                   # GitHub image attachments, not a repository
    'https://github.com/IanYangChina/DDBot': 'https://github.com/IanYangChina/DDBot-IEEE-TRO-2025',   # name cut; first author's repo with code and data
    'https://github.com/SSMRobotTeam/SSM-MPCExperiments': 'https://github.com/SSMRobotTeam/SSM-MPC-Experiments',   # hyphen lost
})
PICK.update({
    '10.1109/TRO.2026.3710426': 'https://github.com/Anonymous-0205/MA-APD',   # "Available:" with simulation code (anonymous account from review)
    '10.1109/TRO.2026.3686265': 'https://github.com/neonpaw/hmrtp',     # the paper's RL code (train.py, run.py)
    '10.1109/TRO.2026.3686255': 'https://github.com/cyclops-double-blind/cyclops',   # "our open-source repository" (cyclops_playground holds the comparison scripts)
    '10.1109/TRO.2026.3663976': 'https://github.com/tichakornw/planning',   # first author; "motion planning with additive rulebooks"
    '10.1109/TRO.2026.3653775': 'https://github.com/xu-yang16/rl_wbc',   # first author; project page rl_wbc_project (cp_solver is the QP solver part)
    '10.1109/TRO.2025.3641865': 'https://github.com/hannahjmlee/constraint-mapf-analysis',   # first author's analysis code and data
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
    'https://github.com/Kinovarobotics/kinova-ros': '',  # Kinova driver the paper uses
    'https://github.com/infantone/nhdmp_data': '',  # experiment data only (rule 4)
    'https://github.com/NAIL-HNU/eAP_dataset': '',  # dataset with visualization scripts only (rule 4); old link was a GitHub search
})
PICK.update({  # user-attachments/assets stays rejected (line above in the earlier block); the paper's own repository instead:
    '10.1109/TRO.2026.3653854': 'https://github.com/bitcats/DRT-VI-OSTC',  # "We release our code on GitHub", project page bitcats.github.io/DRT-VI-OSTC (IEEE PDF fn 1); repo description is the exact title
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/Xiongtao-Shi/PD-MRAC': '',   # Project page only (index.html, figures, videos); no code.
    'https://github.com/fengyu1993/DMH': 'https://github.com/fengyu1993/DMH',   # DMH library; README cites this exact T-RO paper.
    'https://github.com/stack-of-tasks/pinocchio': '',   # doubtful, see review_doubtful.md: Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.
})
