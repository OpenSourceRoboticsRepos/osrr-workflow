"""RAL 2021 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2021/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2021/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/hku-mars/r3live': 'https://github.com/hku-mars/r2live',   # R3LIVE is the authors' later paper; R2LIVE has its own repo
    'https://github.com/graspnet/graspnet-baseline': 'https://github.com/graspnet/suctionnet-baseline',   # GraspNet-1Billion baseline (other paper); the SuctionNet baseline is this paper's code
    'https://github.com/koide3/gtsam_points': '',                    # third-party GTSAM factors citing the paper, not the authors' code
    'https://github.com/humans-to-robots-motion/mogaze': '',         # dataset only (7z archive), no code
    'https://github.com/vikshree/DISC-L.git': '',                    # image-description dataset only, no code
    'https://github.com/zhangty019/MultiAxis': 'https://github.com/zhangty019/MultiAxis_3DP_MotionPlanning',   # name cut at a line break ("code of our implementation is released")
    'https://github.com/pulver22/nbs': 'https://github.com/pulver22/nbs_ros',   # "The implementation of our TPF framework" is nbs_ros (/tree/topologicalMap); nbs is an earlier paper's code
    'https://bitbucket.org/account/user': '',                        # Bitbucket account page, no repository
    'https://github.com/FreeCAD/FreeCAD-library': 'https://github.com/martcram/hrc_pomdp',   # FreeCAD parts library; hrc_pomdp is the first author's POMDP planner (footnote 2)
    'https://github.com/romb-technologies/path': 'https://github.com/romb-technologies/path_continuity',   # name cut at a space in the PDF
    'https://github.com/hku-mars/livox': 'https://github.com/hku-mars/livox_camera_calib',   # name cut at a space in the PDF
    # 'https://github.com/George-Chia/SelComm_Webots': '' removed: rule 1, own code, repository gone ("The code and the video demo can be found at", IEEE PDF)
    'https://github.com/ZJU-FAST-Lab/forces': 'https://github.com/ZJU-FAST-Lab/forces_resilient_planner',   # "The source code is available at": name cut at a space
    'https://github.com/AlexeyAB/darknet': '',                       # YOLO model the paper uses
    'https://github.com/zyWang-Power/ANA-SYN': '',                   # does not exist, not among the author's repositories; rule 4: "The synthetic dataset is available at" (data, not code)
    # 'https://github.com/nrkumar93/insat': '' removed: rule 1, own code, repository gone ("The code used in this work is open-sourced at", arXiv PDF)
    'https://github.com/engcang/BIEVR-SuperOdometry-DataExploitation': '',   # unrelated LiDAR odometry project
    'https://github.com/Liu-Yinlong/Globally-Optimal-ConsensusMaximization-for-Relative-Pose-Estimation-with-Known-Gravity-Direction': 'https://github.com/Liu-Yinlong/Globally-Optimal-Consensus-Maximization-for-Relative-Pose-Estimation-with-Known-Gravity-Direction',   # '-' lost at a line break
    'https://github.com/tudelft-iv/Visual-Localization-withSpatial-Prior': 'https://github.com/tudelft-iv/Visual-Localization-with-Spatial-Prior',   # '-' lost ("Our data ... and code is available at")
    'https://github.com/BehaviorTree/Groot': 'https://github.com/hsp-iit/behavior-stack-example',   # Groot is a BT editor the paper uses; the authors' (IIT) behavior stack example, among the PDF's candidates, is the paper's example
    'https://github.com/stack-of-tasks/pinocchio': '',               # rigid-body dynamics library the paper uses
    # 'https://gitlab.com/polimi-pathplanning/pbd-neurosurgical-simulator': '' removed: rule 1, own code, repository gone ("we make our simulator publicly available on GitLab", hyperlink, arXiv PDF)
    'https://github.com/dzunigan/imu': 'https://github.com/dzunigan/imu_initialization',   # "The reference implementation ... is publicly available at": name cut at a space
    'https://github.com/hyye/lio-mapping': '',                       # baseline the paper compares with
    'https://github.com/vincekurtz/valkyrie': 'https://github.com/vincekurtz/valkyrie_drake',   # "Code:" name cut at a space
    'https://github.com/uulm-mrm/motion': 'https://github.com/uulm-mrm/motion_based_calibration',   # name cut at a space
    'https://github.com/jackal/jackal': '',                          # robot packages the paper uses (baseline parameters)
    'https://github.com/libigl/libigl': '',                          # geometry library the paper uses
    'https://github.com/HuguesTHOMAS/KPConvPyTorch': '',             # KPConv, another paper's code the method builds on
    'https://github.com/bencentra/centrarium': '',                   # Jekyll theme of the project page
    'https://github.com/albindgit/TC_DMP_': 'https://github.com/albindgit/TC_DMP_constrainedVelAcc',   # "Code can be found ... constrainedVelAcc.git": name split in the PDF
    'https://github.com/OctoMap/octomap': '',                        # baseline mapping library
    'https://github.com/hitersyw/surgicalinstrument-semantic-segmentation': '',   # promised ("will be made available"), never published under that name
    'https://github.com/teguhSL/learning': 'https://github.com/teguhSL/learning_distribution_gan',   # "The implementation codes are available at": name cut at spaces
    'https://github.com/bpriviere/decision': 'https://github.com/bpriviere/decision_making',   # truncated; decision_making's README cites this paper
    'https://github.com/weigao95/kPAM': '',                          # rule 3: kPAM 1.0 code found by the GitHub search; neither the kPAM 2.0 paper nor its project page names it, and its README does not name the title
    'https://github.com/epfl-lasa/crowdbot-evaluation-tools': '',   # rule 3/4: found by the GitHub search, not named by the paper, README does not name the title; crowd dataset tools
    'https://github.com/junyang224/ROBI_Toolkit': '',               # rule 4: scripts to load the ROBI dataset, not the fusion method's code
})
PICK.update({
    '10.1109/LRA.2021.3096745': 'https://github.com/mingu6/TopometricLoc',        # first author's repo named after the method (arXiv PDF)
    '10.1109/LRA.2021.3095925': 'https://github.com/shaoyuca/Visual-Tactile-Data-Generation',   # first author's code, "... are available at" (arXiv PDF)
    '10.1109/LRA.2021.3101544': 'https://github.com/mingyucai/Modular_Deep_RL_E-LDGBA',   # first author's repo named after the method (arXiv PDF)
    '10.1109/LRA.2021.3105996': 'https://github.com/tbs-ualberta/RAL_NN_CPG_Control_Lower-limb_Exoskeleton',   # authors' lab, named after the paper (IEEE PDF)
    '10.1109/LRA.2021.3068708': 'https://github.com/njhetherington/commbot',       # first author's robot cue system (arXiv PDF)
    '10.1109/LRA.2021.3076962': 'https://github.com/NESTLab/SwarmMeshLibrary',     # last author's lab, SwarmMesh is the paper's method (arXiv PDF)
    '10.1109/LRA.2021.3052431': 'https://github.com/RoboticExplorationLab/PlanningWithAttitude',   # authors' lab, named after the paper (IEEE PDF)
    '10.1109/LRA.2021.3084877': 'https://github.com/dli-sys/Pynamics_demo_for_compliant_fin_ral',   # named after the paper (arXiv PDF link)
    '10.1109/LRA.2021.3091016': 'https://github.com/miche-sr/DistributedFleets',   # first author's repo (IEEE PDF footnote)
    '10.1109/LRA.2020.3040134': 'https://github.com/mingu6/ProbFiltersVPR',      # first author's repo named after the method (arXiv PDF)
    '10.1109/LRA.2020.3045646': 'https://github.com/KITrobotics/rll_sdk',        # "Source code and documentation are available at" (IEEE PDF)
    '10.1109/LRA.2020.3045925': 'https://github.com/ApolloAuto/apollo',          # authors' (Baidu) platform: "planners ... integrated in the Apollo Autonomous Driving Platform" (IEEE PDF); rule 2: kept, the paper says its code is in it
    '10.1109/LRA.2020.3047775': 'https://github.com/ris-lab/dvio-homo',          # authors' lab, the paper's direct VIO with homography (IEEE PDF)
    '10.1109/LRA.2021.3056347': 'https://github.com/alelab-upenn/ros-net-sim',   # ROS-NetSim, the paper's framework (arXiv PDF)
    '10.1109/LRA.2021.3056069': 'https://github.com/hamcruise/MRTA_FJSP',        # "MIP/CP source codes ... are located at" (IEEE PDF)
    '10.1109/LRA.2021.3057290': 'https://github.com/MAPIRlab/Gas-Source-Localization',   # authors' lab, the paper's method (IEEE PDF)
    '10.1109/LRA.2021.3061361': 'https://github.com/VibRoLab-Group/IORAC_Exo',   # "The MATLAB codes for both simulations are available online" (IEEE PDF)
    '10.1109/LRA.2021.3061380': 'https://github.com/swarmslab/modquad-vi-sims',  # "Code for both simulations is available at" (IEEE PDF)
    '10.1109/LRA.2021.3061073': 'https://github.com/tud-amr/mrca-mav',           # "Code:" (arXiv PDF)
    '10.1109/LRA.2021.3061377': 'https://github.com/gestom/mbzirc_husky',        # co-author T. Krajnik's repo with the robot's system (arXiv PDF link)
    '10.1109/LRA.2021.3062597': 'https://github.com/lucabonali/Incr-VAE',        # "Incr-VAE (code is publicly available)" (IEEE PDF)
    '10.1109/LRA.2021.3056355': 'https://github.com/jordan-bird/Generational-Loop-GPT2',   # "Example code can be found" (IEEE PDF link), first author's GPT-2 generation code
    '10.1109/LRA.2021.3066965': 'https://github.com/SaeidSamadi/Multi-sliding-Contacts',   # first author's repo for the paper (arXiv PDF)
    '10.1109/LRA.2021.3068679': 'https://github.com/ctu-mrs/space_filling_forest_star',   # authors' lab, the paper's planner (arXiv PDF "At ...")
    '10.1109/LRA.2020.3036597': 'https://github.com/wqynew/Enhanced-NeoNav',     # first author's repo (arXiv PDF)
    '10.1109/LRA.2021.3068951': 'https://github.com/machines-in-motion/risk_sensitive_control',   # authors' lab, named after the method (arXiv PDF)
    '10.1109/LRA.2021.3061996': 'https://github.com/suzhidong/medication_reminder',   # rule 1: own code, repository gone ("We also open sourced the code.[1]", IEEE PDF)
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
    'https://github.com/nubot-nudt/MDGAT-matcher': 'https://github.com/nubot-nudt/MDGAT-matcher',   # README: code for this RA-L 2021 paper; authors' lab code.
    'https://github.com/Kguo-cs/vr-orca': 'https://github.com/Kguo-cs/vr-orca',   # README cites this paper; first author's code.
    'https://github.com/robot-motion/bench-mr': 'https://github.com/robot-motion/bench-mr',   # README asks to cite this Bench-MR paper; authors' code.
    'https://github.com/chstetco/virtualradar': 'https://github.com/chstetco/virtualradar',   # README cites this RA-L paper; first author's ViRa framework.
    'https://github.com/manishsaroya/GNG': 'https://github.com/manishsaroya/GNG',   # README cites this paper; first author's code.
    'https://github.com/byu-magicc/vtol': '',   # BYU MAGICC VTOL research index with only a README; paper authors are ETH Zurich, not BYU.
    'https://github.com/aau-cns/mars_lib': 'https://github.com/aau-cns/mars_lib',   # README links this paper's DOI; authors' lab (aau-cns) MaRS library.
    'https://github.com/sollynoay/Sonar-simulator-blender': '',   # doubtful, see review_doubtful.md: Authors' sonar simulator cites this paper among several, but it is the simulator, not the elevation estimation method.
    'https://github.com/ozakiryota/dnn_attitude_estimation': 'https://github.com/ozakiryota/dnn_attitude_estimation',   # README cites this paper; first author's ROS code.
    'https://github.com/PRBonn/deep-point-map-compression': 'https://github.com/PRBonn/deep-point-map-compression',   # README: implements the algorithms of this paper; authors' lab (PRBonn).
    'https://github.com/koide3/interactive_slam': 'https://github.com/koide3/interactive_slam',   # README lists this paper with DOI; first author's interactive_slam.
})
