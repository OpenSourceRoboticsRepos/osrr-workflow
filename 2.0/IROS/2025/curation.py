"""IROS 2025 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2025/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2025/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    # A1
    'https://github.com/Zoeric80/Surgical_Thread_PCB': '',                   # dataset only (a zip), no code
    'https://github.com/shengqingxia/RSSS-dataset': '',                      # dataset page only, no code
    'https://github.com/Kantor-Lab/fruit_associator': '',                    # hosts the project website only
    'https://github.com/Luca-Pozzi/Luca-Pozzi': '',                          # a user profile page, no repo
    'https://github.com/stephenjschaefer/MMCd': '',                          # unrelated Mitsubishi datalogger (name clash with MMCD)
    'https://github.com/SJTU-ViSYS/Ground-Fusion': 'https://github.com/sjtuyinjie/Ground-Fusion2',  # Ground-Fusion is the ICRA 2024 paper; Ground-Fusion++ "(IROS2025)" is this one (rule 3: kept, its README links this paper's arXiv version 2507.08364, under an earlier title)
    'https://github.com/alejandrofontan/VSLAM-LAB': 'https://github.com/VSLAM-LAB/VSLAM-LAB',  # the repository has moved there (README)
    'https://github.com/Irbaaz-Patel-13/MSC': '',                            # a student's reproduction, not the authors' code
    'https://github.com/USVTrack/USVTrack': '',                              # dataset page only (images + README)
    'https://github.com/Bingurrr/Bingurrr': '',                              # a user profile page; the NLoS repo there is a project page only
    # A2
    'https://github.com/GreatenAnoymous/MonoDPT': 'https://github.com/GreatenAnoymous/MonoDPT_grasp',  # '_grasp' cut at the line break
    'https://github.com/ivanacollg/sonar': 'https://github.com/ivanacollg/sonar_camera_reconstruction',  # cut at the line break
    'https://github.com/ZikangYuan/dynamic': 'https://github.com/ZikangYuan/dynamic_lio',  # '_lio' cut at the line break
    'https://github.com/security/advanced-security': '',                     # GitHub page, not a repository
    'https://github.com/Cao-DUT/MVSC': '',                                   # empty placeholder announced for the dataset only
    'https://github.com/UoACARES/autonomous_f1tenth': 'https://github.com/UoA-CARES/autonomous_f1tenth',  # dash lost in the PDF
    'https://github.com/uiuc-iml/memory-efficient-3dsemantic-mapping': 'https://github.com/uiuc-iml/memory-efficient-3d-semantic-mapping',  # dash lost in the PDF
    'https://github.com/freiberg-roman/research-project-page': '',          # project-page template
    'https://github.com/linchangyi1/9DTact': '',                            # another group's sensor (9DTact), not this paper's code
    'https://github.com/kristanhilby/Linkage-AirfoilOptimization': 'https://github.com/kristanhilby/Linkage-Airfoil-Optimization',  # dash lost in the PDF
    'https://github.com/Arena-Rosnav/.github': 'https://github.com/Arena-Rosnav/arena-rosnav',  # .github holds docs only; arena-rosnav is the benchmark platform
    'https://github.com/mbreuss/diffusion-literature-for-robotics': '',     # a literature list
    'https://github.com/trustworthy-engineered-autonomylab/generalizable-image-repair': 'https://github.com/Trustworthy-Engineered-Autonomy-Lab/generalizable-image-repair',  # dashes lost in the PDF
    'https://github.com/tud-amr/website': '',                                # the lab website
    'https://github.com/SKBT-lab/UVINS-Ultra-Widebandassisted-VIO-Correction-System': 'https://github.com/SKBT-lab/UVINS-Ultra-Wideband-assisted-VIO-Correction-System',  # dash lost in the PDF
    'https://github.com/marcomusy/vedo': '',                                 # a library the paper uses
    'https://github.com/rainingcater/DynamicFastFly': '',                    # not found, nothing similar in the user's repos
    'https://github.com/ForzaETH/notavailableyet': '',               # rule 3: placeholder URL in the paper; multiopponent-pspliner (the earlier correction) was chosen by name, not named by the paper
    'https://github.com/HumanoidsBonn/evidential': 'https://github.com/HumanoidsBonn/evidential_mapping',  # '_mapping' cut at the line break
    'https://github.com/BIT-DYN/OpenGraph': '',                              # another paper by the same authors
    'https://github.com/requirejs/requirejs': '',                            # a JavaScript library of the website
    'https://github.com/qj25/rotatingchain': 'https://github.com/qj25/rotatingchain_wbef',  # '_wbef' cut at the line break
    # 'https://github.com/AerialRoboticsGroup/tendon-driven-tree-perching': '' removed: rules 1+4, the hardware paper's own repository linked from its project page (in the old workflow's CSV), gone
    'https://github.com/castacks/tartanairpy': '',                   # rule 4: the TartanAir/TartanGround dataset toolkit (download and loading), not code of a method
})
PICK.update({
    '10.1109/IROS60139.2025.11247631': 'https://github.com/alexnavtt/place_net',                 # "Code for this project is publicly available at" ('_' lost)
    '10.1109/IROS60139.2025.11247461': 'https://github.com/YeungYuiii/legged_hunt',              # first-page footnote; quadruped hunting project
    '10.1109/IROS60139.2025.11246437': 'https://github.com/djumpstre/Qbit',                      # first-page footnote naming QBIT
    '10.1109/IROS60139.2025.11246833': 'https://github.com/CYDXYYJ/IMPC-MD',                     # "The source code is available at"
    '10.1109/IROS60139.2025.11247156': 'https://github.com/Kyushudy/restorquelimitedpencontrol', # "The code and data for all simulations are available at"
    '10.1109/IROS60139.2025.11247342': 'https://github.com/xuxiaomei92/IROS2025',                # "official implementation for the paper" (README)
    '10.1109/IROS60139.2025.11247590': 'https://github.com/haoxinnihao/LiDAR_camera_calibration',  # first-page footnote; code promised in README
    '10.1109/IROS60139.2025.11247286': 'https://github.com/cxxacxx/Safe_Corridor_based_MPC',     # supplementary materials of the paper (README)
    '10.1109/IROS60139.2025.11246882': 'https://gitlab.iit.it/cognitiveInteraction/yoga-teacher-llm',  # the authors' IIT repository (rule 3 checked: not inferred, the arXiv PDF names it as "the GitHub repository[6]")
    '10.1109/IROS60139.2025.11247146': 'https://github.com/thomasbi1/cyberrunner',               # "The updated source code will be released at"
    '10.1109/IROS60139.2025.11247081': 'https://github.com/Fudan-MAGIC-Lab/Interactive-Traj-Opt',  # first-page footnote, authors' lab
    '10.1109/IROS60139.2025.11247538': 'https://github.com/rap-lab-org/public_MICP_MAMP',        # authors' lab, reproduce-experiments repo for MICP
    '10.1109/IROS60139.2025.11246902': 'https://github.com/tunglm2203/plare',                    # "The code is available at"
    '10.1109/IROS60139.2025.11247469': 'https://github.com/SDU-Robotics/wilson-score-kde',      # "implementations of the multivariate WSKDE ... are provided at"
    '10.1109/IROS60139.2025.11247535': 'https://github.com/hit618/LCBiRRT-LPO',                 # "The code of the algorithms is available at"
    '10.1109/IROS60139.2025.11247619': 'https://github.com/DLARlab/16WaystoGallop',             # repo named after the paper, authors' lab
    '10.1109/IROS60139.2025.11247355': 'https://github.com/convince-project/CGM-IROS2025',      # the paper's experiments repo (the others are tools)
    '10.1109/IROS60139.2025.11245907': 'https://github.com/narsimlukemsaram/ContactlessTransport',  # repo named after the paper
    '10.1109/IROS60139.2025.11247434': 'https://github.com/GelSight-lab/TactileEstimateModulus',   # first-page hyperlink, authors' lab
    '10.1109/IROS60139.2025.11246443': 'https://github.com/MISTLab/PEACE',                       # first-page footnote, repo named after the method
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_IROS.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/Zoeric80/Surgical_Thread_PCB': '',  # annotated dataset zip only (rule 4)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/Kimsure/TCNet': '',   # Code of another paper (TCSVT 2023 video super-resolution TCNet).
    'https://github.com/abulalarabi/FABRIC': 'https://github.com/abulalarabi/FABRIC',   # README cites this FABRIC paper; first author's design files and firmware.
    'https://github.com/swanbeck/hyla_slam': 'https://github.com/swanbeck/hyla_slam',   # README links this paper; first author's code.
    'https://github.com/jacketdembys/miksolver': 'https://github.com/jacketdembys/miksolver',   # README headed by this LBE-DDIK paper; first author's code.
    'https://github.com/sjtu-mvasl-robotics/AnyBipe': 'https://github.com/sjtu-mvasl-robotics/AnyBipe',   # README names this AnyBipe paper (arXiv preprint); authors' lab code.
    'https://github.com/9woods123/online_motion_planner': 'https://github.com/9woods123/online_motion_planner',   # README cites this IROS 2025 paper; author's code.
    'https://github.com/part-grasp/partgrasp': '',   # Project web page source only, no code.
})
