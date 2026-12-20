"""IROS 2026 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2026/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2026/curation.py'))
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
    'https://github.com/Ngochuy2137/DIPP_dataset': '',                       # trajectory dataset only, no code
    'https://github.com/keoneleao/kleao-coolprojects': '',                  # a personal portfolio (an unrelated HRI project), not the utensil paper
    'https://github.com/HuajianUP/Photo-SLAM-eval': '',                      # Photo-SLAM's evaluation toolkit, another paper's code
    'https://github.com/imishani/srmp-docs': '',                             # documentation only
    'https://github.com/yellowon0103/yellowon0103': '',                      # a user profile page; all-st3r-slam there is a project page only
    'https://github.com/SparseWorld/SparseWorld': '',                        # project-page template, no code
    'https://github.com/ZEISS/PIXIE-dataset': '',                            # dataset only
    'https://github.com/CMUxilinzhang/prophand': '',                 # prophand is only the project page (its Code button is still CODE_REPO_LINK_HERE); rule 3: prophand-demo, the earlier correction, is not named by the paper or the page and its README does not name the title
    'https://github.com/Thu-WangMX/phaforce': '',                            # static project page only
    'https://github.com/laurayuzheng/polysona': '',                           # project page only
    'https://github.com/Taeyoung96/mtd_map': '',                             # project page only
    'https://github.com/prakharmishra27/TransCurriculum': '',               # project page only
    'https://github.com/Simonlinsx/CAMoE': '',                               # supplementary video page only
    'https://github.com/Tengbo-Yu/PRISM': '',                                # project page only
    'https://github.com/wenyuqing/llada-vla': '',                            # project page only
    # A2
    'https://github.com/gianni0907/crowdnav': '',                            # another paper by the author (crowd navigation MPC)
    'https://github.com/cold-young/2024_KISTI_Intern': '',                  # an internship tutorial repo, not this paper
    'https://github.com/lifelong-robotic-vision/openloris-scene-tools': '', # another dataset's tools
    'https://huggingface.co/collections/Beegbrain': '',                      # a Hugging Face collection, not a code repository
    # 'https://github.com/p-xiexin/MetaTune': '' removed: rule 1, own code, repository gone ("The source code is available at", arXiv PDF)
    'https://github.com/open-h/data-collection': '',                         # a data-contribution guide of another initiative
    # 'https://github.com/ZTX2021/LIBERO_openvla': '' removed: rule 1, the Code link of the project page named in the abstract ("Code and videos are available on the project page"; in the old workflow's CSV), gone
    'https://github.com/evahuman/EVA': 'https://github.com/evahuman/EVA_Official',  # README: code released in EVA_Official
    # 'https://github.com/jiajun344/TrajPred-Trajectory-Conditioned-Joint-Embedding-Prediction-for-Surgical-Instrument-Tissue-Interacti': '' removed: rule 1, the project page's code link (abstract: "Code is available at" the page; in the old workflow's CSV), gone; the name is at GitHub's length limit, not cut by the PDF
    # 'https://github.com/flowtouch/flowtouch': '' removed: rule 1, the project page's code link (abstract: "Our code, datasets and videos are available at" the page; in the old workflow's CSV), gone
    # 'https://github.com/cviss-lab/GS-CPE': '' removed: rule 1, own code, repository gone ("Code is released at GS-CPE", hyperlink, arXiv PDF)
    # 'https://github.com/aniruddhsikdar1/CoLoRA': '' removed: rule 1, the project page's code link (abstract: "The source code is available at" the page; in the old workflow's CSV), gone
    'https://github.com/hustvl/VAD': '',                                     # a baseline's code
    'https://github.com/castacks/visafe': '',                                # another paper's website (ViSafe)
    'https://github.com/security/advanced-security': '',                     # GitHub page, not a repository
    'https://github.com/XDEI-Group/Group-Meetings': '',                      # group-meeting slides list
    'https://github.com/pages/auth': '',                                     # GitHub page, not a repository
    'https://github.com/chen-dylan-liang/wasp-differentiated-mujoco': 'https://github.com/chen-dylan-liang/mujoco_wasp_mpc',  # the PDF's footnote 1 main project; this one is its support library
    'https://github.com/hello-robot/stretch_ai': '',                         # the robot platform's software
    'https://github.com/intelligent-control-lab/spark': '',          # rule 2: the lab's SPARK framework, used as the simulator for labelling ("conducted in the SPARK simulator [8]", arXiv PDF)
    'https://github.com/betray12138/Unified-Model-Shift-and-Model-Bias-Policy-Optimization': '',  # another paper (NeurIPS 2023)
})
PICK.update({
    '10.1109/IROS61738.2026.11776618': 'https://github.com/sycamore-lab-EPFL/HSAC',             # "Code necessary to reproduce the paper" (description)
    '10.1109/IROS61738.2026.11776536': 'https://github.com/memory009/VIA',                     # "The code is publicly available at"
    '10.1109/IROS61738.2026.11776357': 'https://github.com/convince-project/congestion-coverage-plan',  # "our approach can be found on Github"
    '10.1109/IROS61738.2026.11776437': 'https://github.com/CollaborativeRoboticsLab/gpsfsm-2026',  # the paper's experiments, prompts and plans
    '10.1109/IROS61738.2026.11776938': 'https://github.com/aralab-unr/MS_AIS',                 # authors' lab, repo named after the system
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
    'https://github.com/hustvl/VAD': '',  # VAD, other authors' baseline
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/Multi-Agent-Robotics-and-Autonomy-Lab/DM3_Nav': 'https://github.com/Multi-Agent-Robotics-and-Autonomy-Lab/DM3_Nav',   # README: IROS2026 branch reproducing this paper; authors' lab code.
    'https://github.com/ZhehuYuan/RobotFD': 'https://github.com/ZhehuYuan/RobotFD',   # README describes this RobotFD system; first author's CUDA code.
    'https://github.com/TeleHuman/MoRE': 'https://github.com/TeleHuman/MoRE',   # Official code of MoRE by the same authors (arXiv 2506.08840, retitled preprint of this paper).
    'https://github.com/ZuoSibo/EPANav': '',   # Empty placeholder (size 0, README only).
})
