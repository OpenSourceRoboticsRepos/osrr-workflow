"""IROS 2018 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2018/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2018/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/litecoin-project/lips': '',                # Litecoin improvement proposals, unrelated to LIPS SLAM
    'https://github.com/jorisguerin/SemanticViewSelection_dataset': '',   # dataset only (README with download link)
    'https://github.com/VladyslavUsenko/basalt': '',               # a later paper by the same authors; TUM VI is a dataset paper
    'https://github.com/GeorgeDu/vision-based-robotic-grasping': '',   # literature list
    'https://github.com/NTNU-CPS-Lab/listening-through-ego-noise-review': '',   # another group's review code that uses DREGON
    'https://github.com/3dperceptionlab/therobotrix': '',          # dataset access repo (one conversion script), the paper is a dataset
    'https://gitlab.com/srrg-software/srrg': 'https://gitlab.com/srrg-software/srrg_mapper2d',   # name cut at '_' in the PDF ("srrg mapper2d")
    'https://github.com/sermanet/home': '',                        # not found; a project page, not a repository
    'https://github.com/mpi/deepunsupervised-endovo': '',          # not found ("will be made available"), no copy elsewhere (rule 1 not applied: only promised)
    # 'https://github.com/RM-Lab/CKC_Framework': '' removed: rule 1, own code, repository gone ("The framework is available at", IEEE PDF)
    'https://github.com/larsimmisch/pyalsaaudio': '',              # Python ALSA library the system uses
    # 'https://github.com/TathagataChakraborti/ppap': '' removed: rule 1, own code, repository gone ("The code base for the projection-aware plan generation and execution algorithms are available at", IEEE PDF)
    'https://github.com/gisbi-kim/SC-LIO-SAM': 'https://github.com/gisbi-kim/scancontext',   # SC-LIO-SAM is a later use case; scancontext is the paper's code
    'https://github.com/Aizierjiang/mr': '',                       # unrelated literature review of mixed reality
    'https://github.com/rbgirshick/py-faster-rcnn': '',            # Faster R-CNN code the paper uses
    'https://github.com/adihayat/Gen-LSNE-Supplementary': '',      # supplementary PDF only, no code
    # 'https://github.com/ygling2008/probabilistic_mapping': '' removed: rule 1, own code, repository gone ("Open-source implementations available at", arXiv PDF)
    'https://github.com/introlab/find-object': '',                 # unrelated tool; XBotCloud code not found
    'https://github.com/johannesgraeter/limo': 'https://github.com/johannes-graeter/limo',   # '-' lost in the PDF
    # 'https://github.com/ethz-asl/voxblox': 'https://github.com/ethz-asl/mav_voxblox_planning' removed: rule 2, "Both the map construction and planning methods are made available open-source as part of voxblox[1]" (arXiv PDF); rule 3, mav_voxblox_planning is not named by the paper
})
PICK.update({
    '10.1109/IROS.2018.8593545': 'https://github.com/gt-ros-pkg/hrl-assistive',          # "Code release" (authors' lab, branch indigo-devel)
    '10.1109/IROS.2018.8593435': 'https://github.com/Mengmi/Egocentric-Spatial-Memory',  # first author's repository named after the paper
    '10.1109/IROS.2018.8594017': 'https://github.com/InsectRobotics/DynamicSynapseSimplifiedPublic',   # "source code of the model and experiment are available"
    '10.1109/IROS.2018.8593942': 'https://github.com/ScazLab/human_robot_collaboration', # authors' lab collaboration system (name broken at '_')
    '10.1109/IROS.2018.8593858': 'https://github.com/ScazLab/HRC-model-set',            # rule 4: the paper is the HRC Model Set; HRC-model-set "hosts both STL and SolidWorks" files of it (arXiv PDF fn. 1); was human_robot_collaboration, the lab's software (fn. 2)
    '10.1109/IROS.2018.8593593': 'https://github.com/henferch/BAR-F',                    # "Sources are available at", first author
    '10.1109/IROS.2018.8594105': 'https://github.com/fetchrobotics/fetch_grasp_suggestion',   # "We provide our approach as an open-source ROS package"
    '10.1109/IROS.2018.8594241': 'https://github.com/rubanraj54/research-and-developement',   # first author's database evaluation workbench
    '10.1109/IROS.2018.8594027': 'https://github.com/zi-w/Kitchen2D',                    # "We will make the code ... public at"
    '10.1109/IROS.2018.8594133': 'https://github.com/cairo-robotics/cairo-lfd',          # PDF gives only the lab organisation for the CC-LfD reference implementation; rule 3: kept, its README names this paper ("Roboust Robot Learning from Demosntration and Skill Repair Using Conceptual Constraints", sic)
    '10.1109/IROS.2018.8593510': 'https://github.com/microsoft/Frigatebird',             # authors' (Microsoft) autonomous soaring project repository
    '10.1109/IROS.2018.8593947': 'https://github.com/ylkuo/derrt',                       # "Source code is available at"
    '10.1109/IROS.2018.8594519': 'https://github.com/robotology/visuomotor-learning',    # "All code is available on our GitHub repository"
    '10.1109/IROS.2018.8594189': 'https://github.com/AIRLab-POLIMI/predictivebenchmarking',   # authors' lab, SLAM evaluation code
    '10.1109/IROS.2018.8594462': 'https://github.com/ruffsl/PPAC_ROS2',                  # first author's repository named after the paper
    '10.1109/IROS.2018.8594059': 'https://github.com/DolphinDSL/dolphin',                # the Dolphin language (project page DolphinDSL.github.io)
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
    'https://github.com/larsimmisch/pyalsaaudio': '',  # audio library the paper uses
    'https://github.com/introlab/find-object': '',  # object detection tool the paper uses (XBotCore, also cited, is the base framework, not said to hold XBotCloud: rule 2)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/lagadic/visp': 'https://github.com/lagadic/visp',   # ViSP README: cite this IROS'18 paper for the model-based tracker; lagadic, authors' team
    'https://github.com/iago-suarez/FSG': 'https://github.com/iago-suarez/FSG',   # README: source code of this IROS 2018 paper; owner is author Suárez
    'https://github.com/yuriautsumi/CultureNet-Autism': 'https://github.com/yuriautsumi/CultureNet-Autism',   # README cites this IROS 2018 paper; owner is author Utsumi; code
    'https://github.com/DrGabor/MiNoM': 'https://github.com/DrGabor/MiNoM',   # README: MiNoM toolbox based on this IROS 2018 paper [1]; owner DrGabor is author Di Wang
    'https://github.com/cogsys-tuebingen/cslibs_ndt': 'https://github.com/cogsys-tuebingen/cslibs_ndt',   # README cites this IROS 2018 paper (bibtex); authors' lab repo with code.
    'https://github.com/NaokiAkai/als_ros': 'https://github.com/NaokiAkai/als_ros',   # README lists this paper as ref [2] for the robust localization component; first author's repo with code.
    'https://github.com/HKUST-Aerial-Robotics/Pinhole-Fisheye-Mapping': 'https://github.com/HKUST-Aerial-Robotics/Pinhole-Fisheye-Mapping',   # README names this IROS 2018 paper by Wang and Shen; code in the pinhole_mapping/fisheye_mapping branches.
    'https://github.com/zhudelong/elevator_button_recognition': 'https://github.com/zhudelong/elevator_button_recognition',   # README title and bibtex match the paper; first author's repo with code.
    'https://github.com/jacoban/rdcm': 'https://github.com/jacoban/rdcm',   # README says it is the code accompanying this IROS 2018 paper; author's repo.
    'https://github.com/HKUST-Aerial-Robotics/TimeOptimizer': 'https://github.com/HKUST-Aerial-Robotics/TimeOptimizer',   # README cites this IROS 2018 paper; HKUST Aerial Robotics (authors' lab) code.
    'https://github.com/laas/fire-rs-saop': 'https://github.com/laas/fire-rs-saop',   # README lists this IROS 2018 paper with its DOI; LAAS authors' code.
    'https://github.com/RobustFieldAutonomyLab/LeGO-LOAM': 'https://github.com/RobustFieldAutonomyLab/LeGO-LOAM',   # Official LeGO-LOAM code by the authors; includes the IROS 2018 preprint.
    'https://github.com/uzh-rpg/rpg_trajectory_evaluation': 'https://github.com/uzh-rpg/rpg_trajectory_evaluation',   # README asks to cite this IROS 2018 paper; UZH RPG code.
    'https://github.com/qcr/openseqslam2': 'https://github.com/qcr/openseqslam2',   # README bibtex cites OpenSeqSLAM2.0 paper; QCR (authors' lab) toolbox code.
    'https://github.com/ANRGUSC/iris-testbed': 'https://github.com/ANRGUSC/iris-testbed',   # Official IRIS testbed repo of the authors' lab with PCB designs and links to its code repositories.
    'https://github.com/humanoid-path-planner/hpp-bezier-com-traj': 'https://github.com/humanoid-path-planner/hpp-bezier-com-traj',   # README cites the CROC preprint (Fernbach et al.); LAAS authors' library implementing it.
})
