"""IROS 2024 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2024/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2024/curation.py'))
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
    'https://github.com/c-patsch/HKI': '',                                   # dataset only (images + README), no code
    'https://github.com/yale-cv/avm-slam_dataset': '',                       # dataset page only, no code
    'https://github.com/ZzhYgwh/High-Speed-Motion-Dataset': '',              # dataset only, no code
    'https://github.com/CUHK-USR-Group/Defect-Dataset': '',                  # dataset only (sample images), no code
    'https://github.com/AIR-DISCOVER/Driving-Thinking-Dataset': 'https://github.com/AIR-DISCOVER/Multi-alignment-Driving-Agent',  # the dataset; the code repo of the same lab names this paper
    'https://github.com/ZikangYuan/liw_oam': 'https://github.com/ZikangYuan/sr_lio',  # LIW-OAM is another paper by the author; sr_lio is "[IROS 2024]" SR-LIO
    # A2
    'https://github.com/FQYQC/ConTranPlan': '',                              # Beautiful Jekyll theme copy, no code
    # 'https://github.com/BerkeleyAutomation/multicable-decluttering': '' removed: rule 1, the code link of the project page named in the abstract ("Code and details are available at"; in the old workflow's CSV), gone
    'https://github.com/jeguzzi/robomaster_ros': 'https://github.com/idsia-robotics/Collaborative-Monte-Carlo-Localization',  # robomaster_ros is a driver used; the paper's own repo (dash lost in the PDF)
    'https://github.com/aralab-unr/IMM': 'https://github.com/aralab-unr/IMM_LIO',      # '_LIO' cut at the line break in the PDF
    'https://github.com/SiyiLoo/SocialNavFTI': 'https://github.com/SiyiLoo/SocialNav-FTI',  # dash lost in the PDF
    # 'https://gitlab.com/tum-mirmi-handgroup/opengrasp-lite': '' removed: rules 1+4, the open-source hand's own repository (arXiv PDF fn. 1, in the old workflow's CSV), gone or private
    # 'https://github.com/mit-acl/SOS-SLAM': 'https://github.com/annika-thomas/SOS-Match-ROS' removed: rule 3, SOS-Match-ROS is a guess from the first author's account; rule 1, the project page's own link (in the old workflow's CSV) is kept though gone
    'https://github.com/security/advanced-security': '',                     # GitHub page, not a repository
    'https://github.com/OctoMap/octomap': '',                                # a library the paper uses
    'https://github.com/cloudgripper/autograsper': 'https://github.com/cloudgripper/cloudgripper-push-1k',  # the lab's repo that names this IROS 2024 paper
    'https://github.com/arplaboratory/data-driven-system-i': 'https://github.com/arplaboratory/data-driven-system-identification',  # cut at the line break
    'https://github.com/RONGSHENG0404/dominant3062': '',                     # dataset only (LICENSE + README)
    # 'https://github.com/AIRLab-POLIMI/CFEAR4': '' removed: rule 1, own code, repository gone ("we make our C++ implementation available to the community", arXiv PDF)
    'https://github.com/ntnu-arl/underwater-datasets': '',                   # dataset only
    'https://github.com/corelabuf/planar': '',                               # the full name planar_pgo_datasets holds datasets only
    'https://github.com/Chenwangxing/Review-of-PTP-Based-on-GNNs': '',       # a review/literature list, not this paper
    'https://github.com/BohemianRhapsodyz/semantic': 'https://github.com/BohemianRhapsodyz/semantic_exploration',  # '_exploration' lost in the PDF
})
PICK.update({
    '10.1109/IROS58592.2024.10801406': 'https://github.com/wvu-robotics/Stickbug_2024',          # "Stickbug ROS code repository for IROS 2024 release"
    '10.1109/IROS58592.2024.10801584': 'https://gricad-gitlab.univ-grenoble-alpes.fr/dnn-safety/bam-ood',  # authors' lab (Grenoble), BAM OoD
    '10.1109/IROS58592.2024.10802222': 'https://github.com/herolab-uga/mr-aoc',                 # authors' lab, footnote on the method
    '10.1109/IROS58592.2024.10802507': 'https://github.com/lisa-analyzer/lisa4ros2',            # "the corresponding artifacts ... are available"
    '10.1109/IROS58592.2024.10802807': 'https://github.com/ARQ-CRISP/DexSkills',                # repo named after the paper, authors' lab
    '10.1109/IROS58592.2024.10801844': 'https://github.com/SunannnSun/quaternion_ds',           # "Source code for the work is available at"
    '10.1109/IROS58592.2024.10802561': 'https://github.com/ir-lab/SiSCo',                       # repo named after the paper, authors' lab
    '10.1109/IROS58592.2024.10802048': 'https://github.com/jacketdembys/iksolver',              # "Official repository for the paper"
    '10.1109/IROS58592.2024.10802363': 'https://github.com/janisfreund/path-tree-optimization', # first author's repo, footnote on the method
    '10.1109/IROS58592.2024.10802365': 'https://github.com/open-rmf/rmf_reservation',           # authors' reservation solver (Open-RMF)
    '10.1109/IROS58592.2024.10802045': 'https://github.com/tu-darmstadt-ros-pkg/dynamic_direct_lidar_odometry',  # authors' lab, the method's repo
    '10.1109/IROS58592.2024.10802162': 'https://github.com/aralab-unr/CAIS',                    # authors' lab, repo named after the system
    '10.1109/IROS58592.2024.10802650': 'https://github.com/k1majd/SARP',                        # "code for reproducing the results is available at"
    '10.1109/IROS58592.2024.10801362': 'https://github.com/cst0/object_space_solvers',          # first author's repo ('s' cut in the PDF): object RL action spaces
    '10.1109/IROS58592.2024.10802160': 'https://github.com/gabinsane/multi-vaes-in-robotics',   # "official code for the IROS 2024 submission"
    '10.1109/IROS58592.2024.10801499': 'https://github.com/Living-With-Robots-Lab/ElevatorPanelFeatureDetection',  # authors' lab, recovery-detection training code
    '10.1109/IROS58592.2024.10802618': 'https://github.com/programminglove08/RobustnessVisualNav',  # official repository of the work (code promised)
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
    'https://github.com/RONGSHENG0404/dominant3062': '',  # the fisheye dataset only, README (rule 4)
})
PICK.update({
    '10.1109/IROS58592.2024.10802314': 'https://github.com/ZikangYuan/sr_lio',  # "We have released the source code of this work" footnote, "_" lost in the PDF
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/MohammadrezaDindarloo/ARASFactorSLAC': 'https://github.com/MohammadrezaDindarloo/ARASFactorSLAC',   # README says the project is based on this paper and cites it; first author's code.
    'https://github.com/jasonxyliu/Lang2LTL-2': 'https://github.com/jasonxyliu/Lang2LTL-2',   # Description and README: code for this Lang2LTL-2 paper; first author.
    'https://github.com/PRBonn/spatio-temporal-mapping': 'https://github.com/PRBonn/spatio-temporal-mapping',   # README cites this IROS 2024 paper; PRBonn (authors' lab) code.
    'https://github.com/ETH-PBL/SwiftEagle': 'https://github.com/ETH-PBL/SwiftEagle',   # README says official code of this paper; ETH PBL (authors) hardware and code.
    'https://github.com/jialuwang123321/wscloc': '',   # Project web page only (index.html); its code link wscloc_code is an empty repository.
    'https://github.com/Nick-Zhang1996/BuzzRacer': 'https://github.com/Nick-Zhang1996/BuzzRacer',   # BuzzRacer platform repo of first author (DCSL, Georgia Tech); README does not cite the paper.
    'https://github.com/horychen/CuryLegWebotSimulation': 'https://github.com/horychen/CuryLegWebotSimulation',   # README says it supports this IROS 2024 paper; co-author's URDF/Webots files for the leg.
    'https://github.com/mariiak2021/EmbSCU': 'https://github.com/mariiak2021/EmbSCU',   # README is this paper (accepted IROS24); first author's code.
    'https://github.com/skywoodsz/qm_control': 'https://github.com/skywoodsz/qm_control',   # README lists this IROS 2024 paper as related paper [2]; first author's controller code.
    'https://github.com/NEU-REAL/EverySync-Hardware-Suite': 'https://github.com/NEU-REAL/EverySync-Hardware-Suite',   # Official EverySync hardware suite (paper title); authors' lab, PCB and code.
})
