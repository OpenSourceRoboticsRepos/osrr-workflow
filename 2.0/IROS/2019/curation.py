"""IROS 2019 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2019/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2019/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/icaros-usc/human_adversarial_grasping_data': '',   # "Log files for paper": data only
    'https://github.com/liuxinren456852/eigen-factors': 'https://gitlab.com/gferrer/eigen-factors-iros2019',   # rule 1: a third party's copy; the authors' original ("Code has been made publicly available", in the old workflow's CSV, cloned there) is on GitLab and still exists
    'https://github.com/shanpenghui/dataset': '',                  # a third party's list of SLAM datasets
    'https://github.com/mil-tokyo/coaxials': '',                   # dataset only (README and an example image)
    'https://github.com/thowell/IterativeLQR.jl': 'https://github.com/RoboticExplorationLab/TrajectoryOptimization.jl',   # later package of the first author; ALTRO was released in TrajectoryOptimization.jl (rules 2/3: its README says the ALTRO solver "used to be included" there and links the IROS 2019 paper)
    'https://github.com/jakobengel/dso': '',                       # DSO, a tool the paper uses
    # 'https://github.com/StanfordVL/vices': '' removed: rule 1, own code linked from the paper's project page (abstract: stanfordvl.github.io/vices), repository gone; in the old workflow's CSV
    'https://github.com/rospix/rospix3': '',                       # rule 3: rospix (the earlier correction) is not named by the paper and its README cites another paper; rule 2: rospix3 is the lab's driver for the later Timepix3 detector, the paper is not shown to put its code there
    'https://github.com/cogsys-tuebingen/muse_mcl_2d': '',         # rule 2: "For global localization, we used our particle filter localization framework[2]" (IEEE PDF): the lab's framework, used
    'https://github.com/BerkeleyAutomation/gqcnn': 'https://github.com/jhu-lcsr/costar_plan',   # gqcnn is another lab's library; costar_plan README: "Code for the paper The CoSTAR Block Stacking Dataset"
    'https://github.com/shurans/SUNCGtoolbox': '',                 # not found; another group's toolbox
    'https://github.com/compas-dev/compas': '',                    # COMPAS framework, not the paper's system
    'https://github.com/samarth-robo/contactdb_website': '',       # website code of the ContactDB dataset (another paper)
    'https://github.com/GeorgeDu/vision-based-robotic-grasping': '',   # literature list
    'https://github.com/arpg/calibu': '',                          # calibration library; the paper is a benchmark dataset
    'https://github.com/machine-perception-robotics-group/MC2ARCdataset_evaluate': '',   # evaluation scripts for the lab's earlier ARC dataset, not this paper's method
    'https://github.com/IoT-LabMinden/pepper-handover-pose-dataset': '',   # not found; collected data only
})
PICK.update({
    '10.1109/IROS40897.2019.8967682': 'https://github.com/Mohamedgalil/plug-and-bench',   # "Tool available on", co-author M. El-Shamouly
    '10.1109/IROS40897.2019.8968596': 'https://github.com/gamleksi/affordance_gym',       # first author's repository named after the paper (renamed from affordancegym)
    '10.1109/IROS40897.2019.8967568': 'https://github.com/zkytony/deep-semantic-mapping-iros19',   # first author's code for this paper (the PDF cites his earlier graphspn)
    '10.1109/IROS40897.2019.8968147': 'https://bitbucket.org/brentsc/infoplanner',        # "implemented with open source C++ and Python bindings at" (branch iros_2019)
    '10.1109/IROS40897.2019.8968535': 'https://github.com/pclucas14/lidar_generation',    # first author's code for the paper
    '10.1109/IROS40897.2019.8968065': 'https://github.com/gengshan-y/monodepth-uncertainty',   # first author's, "IROS 2019"
    '10.1109/IROS40897.2019.8968272': 'https://github.com/jiawei-mo/scale_optimization',  # first author's; "Extend DSO to a stereo system by scale optimization"
    '10.1109/IROS40897.2019.8968146': 'https://github.com/vincent341/T2FGAN',             # "Implementation of T2FGAN", the paper's model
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
    'https://github.com/jakobengel/dso': '',  # DSO, other authors' code the paper uses
    'https://github.com/mil-tokyo/coaxials': '',  # "our dataset" only, README and an image (rule 4)
    'https://github.com/IoT-LabMinden/pepper-handover-pose-dataset': '',  # collected handover data only (rule 4); repo gone
    'https://github.com/cogsys-tuebingen/muse_mcl_2d': '',  # the lab's localization package used in the experiments, not this paper's code (rule 2)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/mrsp/serow': 'https://github.com/mrsp/serow',   # SEROW by first author lists this IROS 2019 paper among its relevant papers; code.
    'https://github.com/joao-borrego/tf-shape-detection': 'https://github.com/joao-borrego/tf-shape-detection',   # README bibtex cites this exact paper (IROS); co-author's code.
    'https://github.com/caslabuiowa/BeBOT': 'https://github.com/caslabuiowa/BeBOT',   # README points to this IROS 2019 paper (DOI); authors' lab toolkit.
    'https://github.com/binbli/Virtual-Lane-Boundary-Generation': 'https://github.com/binbli/Virtual-Lane-Boundary-Generation',   # README bibtex cites this IROS 2019 paper; first author's code.
    'https://github.com/tuw-robotics/tuw_multi_robot': 'https://github.com/tuw-robotics/tuw_multi_robot',   # README cites this MRRP paper as ref [1]; TU Wien authors' lab code.
    'https://github.com/rpng/calc2.0': 'https://github.com/rpng/calc2.0',   # README bibtex cites this paper; first author's code.
    'https://github.com/azaganidis/se_ndt': 'https://github.com/azaganidis/se_ndt',   # README cites this paper (bibtex); first author's se_ndt code.
    'https://github.com/manuellange/DLD': 'https://github.com/manuellange/DLD',   # README says it implements this DLD paper; first author's code.
    'https://github.com/zju3dv/vig-init': 'https://github.com/zju3dv/vig-init',   # README says it implements this paper; ZJU authors' lab code.
    'https://github.com/cogsys-tuebingen/muse_armcl': 'https://github.com/cogsys-tuebingen/muse_armcl',   # README bibtex cites ARMCL IROS 2019; authors' lab code.
})
