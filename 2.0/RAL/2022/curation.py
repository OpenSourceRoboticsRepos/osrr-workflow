"""RAL 2022 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2022/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2022/curation.py'))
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
    'https://github.com/Jianing-Qiu/TISS': '',                                  # data repository only (README: "data repository of our work")
    'https://github.com/rpng/R-VIO': 'https://github.com/rpng/R-VIO2',          # R-VIO is the earlier paper; R-VIO2's description is this paper's title
    'https://github.com/HiLab-git/SSL4MIS': '',                                 # collection of semi-supervised methods by others, not this paper's
    'https://github.com/Lizhibing1490183152/HSR-RobotCali': '',                 # one spreadsheet of position data, no code
    'https://github.com/leggedrobotics/rsl_heap': '',                           # excavator URDF and docs only, not the paper's RL code
    'https://github.com/machinevision-seoultech/evci': 'https://github.com/HappyBang-ai/EnTGAN',   # dataset page; its README points to the code at EnTGAN
    'https://github.com/UNCCharlotte-CS-Robotics/AreaCoverage-dataset': '',     # datasets and results only
    'https://github.com/larics/synthetic-UAV': '',                              # dataset only
    # A2
    'https://github.com/NGCLAB/multi-spectral-dataset': '',                     # a dataset
    'https://github.com/NVlabs/contact_graspnet': '',                           # another paper's code
    'https://github.com/NOSALRO/robot_dart': 'https://github.com/resibots/d-reflex',   # robot_dart is a simulator the paper uses; d-reflex (D-Reflex experiments) is linked in the PDF
    'https://github.com/OctoMap/octomap': '',                                   # a library (2 papers)
    'https://gitlab.com/ArmarX/skills': 'https://gitlab.com/ArmarX/skills/navigation',   # PDF fn 3 names the navigation repository
    'https://github.com/SeanR-stack/mitec-hack-exowatt-comms': '',              # unrelated hackathon project
    'https://github.com/ethz-asl/mav_voxblox_planning': '',                     # simulation environments of others
    'https://gitlab.com/h2t/software': 'https://gitlab.com/h2t/software/bimanualcategoryclassification',   # cut at the '/' in the PDF
    'https://github.com/AttackonMuggle/DaB': 'https://github.com/AttackonMuggle/DaB_NET0',   # '_' lost
    'https://github.com/distillpub/template': '',                               # web page template
    'https://github.com/TobiasFischer/sparse-event-vpr': 'https://github.com/Tobias-Fischer/sparse-event-vpr',   # '-' lost in the user name
    'https://github.com/JiajiaLi04/Label-efficient-in-Agriculture': '',         # awesome list
    'https://github.com/borglab/gtsam': '',                                     # a library
    'https://github.com/zinuok/line_depth_completion': 'https://github.com/url-kaist/Struct-MDC',   # the repository says it moved there
    'https://github.com/leggedrobotics/SimBenchmark': '',                       # another paper's benchmark
    'https://github.com/thowell/optimization': 'https://github.com/thowell/optimization_dynamics',   # '_' lost at a line break
    'https://github.com/vsislab/RoboTamer4Qmini': '',                           # a later project of the lab, not this paper's code
    'https://github.com/HKUST-Aerial-Robotics/A-LOAM': '',                      # a baseline
    'https://github.com/yg19930918mp/Multiphase_perception_framework_with_ensemble_learning': 'https://github.com/yg19930918mp/Multi-phase_perception_framework_with_ensemble_learning',   # '-' lost at a line break
    'https://github.com/just-the-docs/just-the-docs': '',                       # project page theme
    'https://github.com/zhulf0804/3D-PointCloud': '',                           # paper list
    'https://github.com/magicleap/SuperPointPretrainedNetwork': '',             # pretrained model of others
    'https://github.com/sachiel321/Efficient-SpatioTemporal-Transformer': 'https://github.com/sachiel321/Efficient-Spatio-Temporal-Transformer',   # '-' lost at a line break
    'https://github.com/JanEGerken/HEAL-SWIN': '',                              # another paper's code
    # 'https://github.com/Huck-KIT/Robot-Hazard-Analysis-Simulation': '' removed: rule 1, own code, repository gone ("a second example ... is available on GitHub[8]", arXiv PDF)
    'https://github.com/utiasASRL/deep': 'https://github.com/utiasASRL/deep_learned_visual_features',   # spaces for '_' in the PDF
    # 'https://github.com/ai4ce/DeepGPS': '' removed: rule 1, own code, repository gone (abstract: "Our code is avaible at" the project page, which links it; in the old workflow's CSV)
    'https://github.com/YangSONG-SLAM/RIEKF': 'https://github.com/YangSONG-SLAM/RIEKF_objectSLAM',   # "RIEKF objectSLAM", '_' lost
    'https://github.com/wang-chen/AirCode': 'https://github.com/sair-lab/AirCode',   # moved to the lab's organization ("[RA-L 2022] AirCode")
    'https://github.com/uzh-rpg/rpg': '',                                       # two papers, each picked below (rpg_vision-based_slam, rpg_ev-transfer)
    'https://github.com/BerkeleyAutomation/gqcnn': '',                          # another group's package
    # 'https://github.com/petercorke/robotics-toolbox-python': '' removed: rule 2, the authors' library; the abstract's page jhavl.github.io/holistic says the controller is provided through it (jhavl/holistic holds only a README)
    'https://github.com/osrf/subt': 'https://github.com/tpet/rpz_planning',     # SubT simulator; rpz_planning is the second author's planner (IEEE PDF fn 4)
    # 'https://github.com/CMaloneJupiter/SimilarPlaces': '' removed: rule 1, own code, repository gone ("Source code is publicly available at", arXiv PDF)
    'https://github.com/maxshep/exobootml-gait-state-estimator': 'https://github.com/maxshep/exoboot-ml-gait-state-estimator',   # '-' lost at a line break
    'https://github.com/charm-lab/interactionexpectation': 'https://github.com/charm-lab/interaction-expectation',   # '-' lost at a line break
    'https://github.com/sybrenstuvel/Python-RVO2': 'https://github.com/tud-amr/scl',   # RVO2 is a simulator used; "Code: github.com/tud-amr/scl" (arXiv p. 1)
    # 'https://bitbucket.org/fafz/stein_particle_filter': '' removed: rule 1, own code, repository gone ("A Python implementation of the proposed method is publicly available[1]", arXiv PDF)
    'https://github.com/Runepx4/stein-icp': 'https://bitbucket.org/fafz/stein-icp',   # rule 1: Stein ICP's own repository (gone, "A python implementation of the method is publicly available[1]", arXiv PDF fn: .../stein-icp/src/master/), not someone else's copy
    'https://github.com/boranzhao/robust': 'https://github.com/boranzhao/robust_ccm_tube',   # "robust ccm tube", '_' lost
    'https://github.com/lhbuaa2009/RGBDVO-Results': '',                         # supplementary results and raw data, not code
    'https://github.com/hikashi/TM-RRT': 'https://github.com/hikashi/TM-RRT_exploration',   # "TM-RRT exploration", '_' lost
    'https://github.com/dimitymiller/openset': 'https://github.com/dimitymiller/openset_detection',   # "openset detection", '_' lost
})
PICK.update({
    '10.1109/LRA.2022.3143303': 'https://github.com/uzh-rpg/rpg_vision-based_slam',   # "The code can be found here" (arXiv)
    '10.1109/LRA.2022.3145053': 'https://github.com/uzh-rpg/rpg_ev-transfer',          # "The code of this project is available at" (arXiv)
    '10.1109/LRA.2022.3187536': 'https://github.com/AXINLETTER/FTTG',                 # first author's repository for the FTTG data pairs (IEEE PDF fn 1)
    '10.1109/LRA.2022.3188901': 'https://github.com/ethz-asl/active_learning_for_segmentation',   # README cites this paper
    '10.1109/LRA.2022.3188904': 'https://github.com/YoZo-X/PD-FAC',                   # "Source code is available at"
    '10.1109/LRA.2022.3189166': 'https://github.com/leggedrobotics/swerve_steering',  # README: "Code for the RA-L ... publication"
    '10.1109/LRA.2022.3189786': 'https://github.com/MarineRoboticsGroup/nsfg',        # "All implementations and experiments ... made freely available"
    '10.1109/LRA.2022.3191037': 'https://github.com/ZJU-FAST-Lab/EDG-TEAM',           # the paper's method, authors' lab (arXiv fn 1)
    '10.1109/LRA.2022.3191795': 'https://gitlab.ciirc.cvut.cz/imr/expro/tiledyn2',    # "tools and code available in our public GitLab repository"
    '10.1109/LRA.2022.3191183': 'https://github.com/antoalli/L2G',                    # "The code, pre-trained models, and data are available at"
    '10.1109/LRA.2022.3191234': 'https://github.com/CORE-SNU/MPC-PEARL',              # "Implementation of MPC-PEARL", authors' lab
    '10.1109/LRA.2022.3191944': 'https://github.com/cambyse/po-rrt',                  # first author's implementation (arXiv fn 1)
    '10.1109/LRA.2022.3190076': 'https://github.com/ivalab/mmf',                      # README is the SGL paper
    '10.1109/LRA.2022.3196886': 'https://github.com/MisterMap/pytorch-motion-planner',   # README: "code for Neural field optimal path planner"
    '10.1109/LRA.2022.3210298': 'https://github.com/xjixzz/vadepth-net',              # "The source code and models are available at"
    '10.1109/LRA.2022.3219306': 'https://github.com/spaceuma/MarsSampleLocalization', # authors' lab repository named after the paper
    '10.1109/LRA.2022.3160237': 'https://github.com/JiazhengLUO/CorrDGM',            # "The code is available at"
    '10.1109/LRA.2022.3158725': 'https://github.com/NVlabs/DefGraspSim',              # the paper's simulator
    '10.1109/LRA.2022.3176087': 'https://github.com/utiasSTARS/tightly-coupled-SfM',  # README: code for this paper (learned_scale_recovery is the earlier one)
    '10.1109/LRA.2022.3186495': 'https://github.com/goldleaf3i/declutter-reconstruct',   # README is this paper's title
    '10.1109/LRA.2022.3187270': 'https://github.com/wonderren/public_mosipp',         # first author's MO-SIPP implementation
    '10.1109/LRA.2022.3187249': 'https://github.com/ethz-msrl/mCR_simulator',         # the paper's simulation framework
    '10.1109/LRA.2021.3132059': 'https://github.com/sj-li/MINet',                     # "The source code is available at"
    '10.1109/LRA.2021.3133932': 'https://github.com/incsl/adaptive-IGE-ardupilot',    # "The source code is available at"; '-' lost in the text
    '10.1109/LRA.2021.3135930': 'https://github.com/biorobotics/PRD',                 # "The code used to perform all experiments is available"
    '10.1109/LRA.2021.3137555': 'https://gitlab.com/BRAIN_Lab/public/grab',           # "The GRAB code is available at"
    '10.1109/LRA.2021.3140127': 'https://github.com/quintus0505/Lappland-Data-Collection',   # demonstration collection and simulated environments of this paper
    '10.1109/LRA.2021.3139145': 'https://github.com/ZiyuanMa/DCC',                    # "Code available at"
    '10.1109/LRA.2022.3140794': 'https://github.com/SamuelYale/RSLO',                 # "Code is available at"
    '10.1109/LRA.2022.3146609': 'https://github.com/Stanford-NavLab/uwb-firmware',    # "The open source implementation"
    '10.1109/LRA.2022.3151396': 'https://github.com/karlji1021/Cheetah-Software',     # fork whose README is this paper ("our implementation code on the Mini cheetah")
    '10.1109/LRA.2022.3151404': 'https://gitlab.iri.upc.edu/mobile_robotics/wolf_projects/wolf_lib/wolf',   # the WOLF library itself; the PDF links its project group
    '10.1109/LRA.2022.3153699': 'https://github.com/LiuXuSIA/RamdomMappingMethod',    # first author's RMM implementation
    '10.1109/LRA.2022.3155822': 'https://github.com/mukhe027/catkin_ws',              # "Code:" (arXiv), first author
    '10.1109/LRA.2022.3156656': 'https://github.com/cuizhenxi8/RALMatlab',            # "Matlab code:" (IEEE PDF fn 2)
    '10.1109/LRA.2021.3118087': 'https://github.com/eranbTAU/Robust-MUO',             # first author's repository named after the method
    '10.1109/LRA.2021.3123375': 'https://github.com/nhoyh/hysteresis_compensation_ROS',   # second author's repository, "co-worked with Dong-Hoon Baek" (first author)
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_RAL.md, 2026-12-19)
PICK.update({
    '10.1109/LRA.2022.3185768': 'https://github.com/anshan-ar/DTT',   # "[Online]. Available:" (IEEE PDF fn 1), first author's repo, description is the paper title
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/ignaciotb/UWExploration': 'https://github.com/ignaciotb/UWExploration',   # README cites this paper first; first author's ROS packages including GP maps.
    'https://github.com/lar-unibo/fastdlo': 'https://github.com/lar-unibo/fastdlo',   # Description: implementation of this paper; authors' lab (lar-unibo).
    'https://github.com/TipeaTapei/sDTW-Neural-Network': 'https://github.com/TipeaTapei/sDTW-Neural-Network',   # README cites this paper; MATLAB code by the authors.
    'https://github.com/omron-sinicx/PSIPP-CTC': 'https://github.com/omron-sinicx/PSIPP-CTC',   # README: repository for this paper; authors' lab (omron-sinicx).
    'https://github.com/Zuka98/eGPIS': 'https://github.com/Zuka98/eGPIS',   # README: code for this paper, cites it with DOI; first author.
    'https://github.com/lab-sun/S2G2': 'https://github.com/lab-sun/S2G2',   # README: official implementation of this paper; authors' lab (lab-sun).
    'https://github.com/zhangzhehong/VB-MAPF': 'https://github.com/zhangzhehong/VB-MAPF',   # Description is the paper's near-exact title; first author's Python code (paper not cited explicitly).
    'https://github.com/MAPIRlab/Sigma-FP': 'https://github.com/MAPIRlab/Sigma-FP',   # README has this paper's title and authors; authors' lab (MAPIRlab).
    'https://github.com/xieyuser/A4LidarTag': 'https://github.com/xieyuser/A4LidarTag',   # A4LidarTag calibration framework named in the title; owner is first author Yusen Xie (paper not cited in README).
    'https://github.com/ros2/ros2_tracing': 'https://github.com/ros2/ros2_tracing',   # README asks to cite this paper; ros2_tracing maintained by the first author.
    'https://github.com/miguelcastillon/lnrr': 'https://github.com/miguelcastillon/lnrr',   # README implements the method of this paper with DOI; first author's code.
    'https://github.com/roahmlab/sel_map': 'https://github.com/roahmlab/sel_map',   # README cites this paper; authors' lab (roahmlab).
    'https://github.com/ErnestF22/smdd_rimlab': '',   # Co-author's Single Measurement Degeneracy Detection code (2025), a different work that cites this paper as related.
    'https://github.com/roahmlab/swing_hip_trip_prediction': 'https://github.com/roahmlab/swing_hip_trip_prediction',   # README names this paper; authors' lab (roahmlab) model-fitting code.
    'https://github.com/ShuoYangRobotics/Cerberus': 'https://github.com/ShuoYangRobotics/Cerberus',   # README lists this paper among the works it implements; first author's Cerberus VILO.
    'https://github.com/PRBonn/make_it_dense': 'https://github.com/PRBonn/make_it_dense',   # README: implementation of this paper; authors' lab (PRBonn).
    'https://github.com/chengxiZhong/AcousNet-code': 'https://github.com/chengxiZhong/AcousNet-code',   # README asks to cite this paper; first author's code.
    'https://github.com/Pf0001/Disco-SLAM': 'https://github.com/RobustFieldAutonomyLab/DiSCo-SLAM',   # Third-party modified LIO-SAM (owner not an author); the official DiSCo-SLAM code is in the authors' lab repository.
    'https://github.com/StephLin/KCP': 'https://github.com/StephLin/KCP',   # Description: official implementation of this RA-L 2022 paper; first author.
    'https://github.com/PRBonn/contrastive_association': 'https://github.com/PRBonn/contrastive_association',   # README: implementation of this paper; authors' lab (PRBonn).
    'https://github.com/PRBonn/segcontrast': 'https://github.com/PRBonn/segcontrast',   # SegContrast code linking this paper (nunes2022ral); authors' lab (PRBonn).
    'https://github.com/ami-iit/paper_viceconte_2021_ral_adherent': 'https://github.com/ami-iit/paper_viceconte_2021_ral_adherent',   # README cites this paper with DOI; authors' lab (ami-iit).
    'https://github.com/JS-RML/dexterous_ungrasping': 'https://github.com/JS-RML/dexterous_ungrasping',   # README: Dexterous Ungrasping implementation; authors' lab (JS-RML).
    'https://github.com/surgical-robotics-ai/surgical_robotics_challenge': 'https://github.com/surgical-robotics-ai/surgical_robotics_challenge',   # README asks to cite this paper; first author's simulation environment.
    'https://github.com/WangHanfu/Multi-Robot-Path-Planning-with-Due-Times': 'https://github.com/WangHanfu/Multi-Robot-Path-Planning-with-Due-Times',   # Description: MATLAB code for this RA-L paper; first author.
    'https://github.com/gaoxiang12/faster-lio': 'https://github.com/gaoxiang12/faster-lio',   # README: code repository of FasterLIO by the paper's authors.
    'https://github.com/UNCCharlotte-CS-Robotics/Gas-Leak-Estimation': 'https://github.com/UNCCharlotte-CS-Robotics/Gas-Leak-Estimation',   # README has this paper's title; authors' lab code and data.
})
