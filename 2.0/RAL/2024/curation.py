"""RAL 2024 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2024/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2024/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {
    # 10.1109/LRA.2024.3478569: the PDF text runs two URLs together; its hyperlink is the lab's organization
    # (github.com/hiros-unipd), whose skeleton_* and opensim_ik_solver repositories (Oct 2024) are the system;
    # opensim_ik_solver is the paper's contribution (IK on a musculoskeletal model)
    'https://github.com/hiros-unipdgithub.com/hirosunipd': 'https://github.com/hiros-unipd/opensim_ik_solver',
}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    # A1
    'https://github.com/KevinGalassi/KevinGalassi': '',                    # the author's profile page, no DLO Perceiver repo
    'https://github.com/mit-acl/murp-datasets': '',                        # data only, no code
    'https://github.com/fabianescobar12/CHERRY_CO_PD1': '',                # someone else's YOLO project that uses the dataset
    'https://github.com/nasa/astrobee_media': '',                          # Astrobee meshes and media, not the dataset paper's code
    'https://github.com/jianzhang96/GoodsAD': '',                          # dataset only (README and an image)
    'https://github.com/demiurge-project/Results-Transferability': '',     # README with videos only, no code
    'https://github.com/Planner-dx/vector-uav-proximity-dataset': '',      # another paper (proprioceptive proximity perception), found by the GitHub search
    # A2
    'https://github.com/ntu-aris/viral_eval': '',                          # evaluation scripts of the NTU VIRAL dataset the paper uses
    'https://github.com/pariaspe/cf': 'https://github.com/pariaspe/cf_exploration',   # name cut at the space
    'https://github.com/thisparticle/rosbag_extractor': '',                # a bag extractor for another dataset (GEODE)
    'https://github.com/jrl-umi3218/mc_rtc': '',                           # the control framework the papers use (rule 2: the balance-force controller is only "written in C++ using the mc_rtc framework"; the end-effector changer paper is picked below)
    'https://github.com/0707yiliu/MPC-Puncture-Robot': '',                 # rule 3: picked from the first author's homepage, not named by the paper; its README is another project (a parallel surgical robot in MATLAB)
    'https://github.com/ShuoYangRobotics/A1-QP-MPC-Controller': 'https://github.com/YinghaoJia98/pplanner_released',   # A1 controller is cited; first author's "portable planner" repo (PDF candidate)
    'https://github.com/DarioDiDomenico/Incr': 'https://github.com/DarioDiDomenico/Incr_HDsEMG',   # name cut at the space
    'https://github.com/Xioeng/Xioeng': '',                                # an author's profile page
    'https://github.com/fishbotics/robometrics': '',                       # a benchmark framework the paper uses
    'https://github.com/DLARlab/EnergyOptimal': 'https://github.com/DLARlab/EnergyOptimalGaitSelection',   # name split by the PDF layout
    'https://github.com/maximeadjigble/grasplocomo': '',                   # GraspLoCoMo, a co-author's earlier grasping method used here
    'https://github.com/srl-ethz/residual': 'https://github.com/srl-ethz/residual_physics_sim2real',   # name cut at the spaces
    'https://github.com/ExistentialRobotics/distributed': 'https://github.com/ExistentialRobotics/distributed_msckf',   # name cut at the space; its description names this paper
    'https://github.com/mgaoling/mpl_dataset_toolbox': '',                 # toolbox of another dataset (VECtor)
    'https://github.com/nachocz/Taxonomy-of-deformable-object-shapecontrol': 'https://github.com/nachocz/Taxonomy-of-deformable-object-shape-control',   # '-' lost at the line break
    'https://github.com/ZJU-FAST-Lab/LBFGS-Lite': '',                      # an optimization library the papers use
    'https://github.com/bairuofei/Graph-Based': 'https://github.com/bairuofei/Graph-Based_SLAM-Aware_Exploration',   # name cut at the space
    'https://github.com/Sission/On-Efficient-and-Flexible-AutonomousRobotic-Assembly-in-the-Presence-of-Uncertainty': '',   # does not exist, nor with '-' restored; not among the author's repos
    'https://github.com/TCMCZ/mmPlace': 'https://github.com/TC-MCZ/mmPlace',   # '-' lost in the PDF ("dataset and its related code")
    'https://github.com/szkLaszlo/PrefVec.gitGitHub': 'https://github.com/szkLaszlo/PrefVec',   # link text run into the URL
    'https://github.com/just-the-docs/just-the-docs': 'https://github.com/tlhabich/sponge',   # the website theme; the SPONGE site repo holds the designs and code
    'https://github.com/shariqiqbal2810/MAAChere': '',                     # the MAAC baseline's code ("the original algorithm")
    'https://github.com/Ikhyeon-Cho/FastDEM': 'https://github.com/Ikhyeon-Cho/LeSTA',   # FastDEM is a later tool; LeSTA is the first author's RA-L '24 traversability repo
    'https://github.com/Doraemon321/Dataset-ofprior-information-assisted-network': '',   # "The datasets are available at": dataset only
    'https://github.com/tolstoys19/Friction-MeasurementsBetween-PLA-and-Silicone': '',   # measurement dataset only
    'https://github.com/PRX-Kinodynamic/ML4KP': '',                        # a planning library the paper uses
    'https://github.com/Daniella1/urdf': 'https://github.com/Daniella1/urdf_files_dataset',   # name cut; the authors' URDF dataset with its analysis scripts (rule 4: kept, its scripts/ produce the paper's analysis results, more than loading scripts)
    'https://github.com/isarlab-department-engineering/UE4-environment-randomization': '',   # the lab's UE4 environment blueprint used for data, not the localization method
    'https://github.com/UTS-RI/VDB_GPDF': '',                              # another paper (VDB-GPDF, RA-L 2025)
    'https://github.com/q546163199/experiment': '',                        # a repo holding the experiment video
    'https://github.com/SYSU-CPNTLab/LBL-AQUALOC-Dataset': '',             # dataset only
    'https://github.com/RobustFieldAutonomyLab/Mission-Oriented-GP-': 'https://github.com/RobustFieldAutonomyLab/Mission-Oriented-GP-Motion-Planning',   # name cut at the line break
    'https://github.com/uestc-icsp/VoxelMapPlus': 'https://github.com/uestc-icsp/VoxelMapPlus_Public',   # name cut at the space
    'https://github.com/KCL-Planning/ROSPlan': 'https://github.com/aosbgu/AOS-WebAPI',   # ROSPlan is a baseline; AOS-WebAPI is the authors' AOS system (PDF hyperlink)
    'https://github.com/Zhefan-Xu/onboard': 'https://github.com/Zhefan-Xu/onboard_detector',   # name cut at the space
    'https://github.com/cattaneod/CMRNet': '',                             # a cited method's code (CMRNet)
})
PICK.update({
    '10.1109/LRA.2024.3444690': 'https://github.com/KTH-DHSG/epic',   # "The algorithms were implemented in the EpiC library, available at" (IEEE PDF); rule 2: kept
    '10.1109/LRA.2024.3496334': 'https://github.com/rpl-cmu/rose',   # first author's lab repo, "Available at" (IEEE PDF)
    '10.1109/LRA.2024.3468088': 'https://gitlab.com/AIR-TEAM/closed-loop-state-sensitivity-clss',   # authors' team repo named after the method (IEEE PDF)
    '10.1109/LRA.2024.3466070': 'https://github.com/meaten/HMRinCloseProximity',   # "The code is publicly available at" (arXiv)
    '10.1109/LRA.2024.3475013': 'https://github.com/IDEAS-Lab-Purdue/GATAR',   # authors' lab repo named after the method (arXiv)
    '10.1109/LRA.2024.3436334': 'https://github.com/armyhand/gelsight_mini_insertion',   # "The corresponding code can be seen in" (IEEE PDF)
    '10.1109/LRA.2024.3445817': 'https://gitlab.ciirc.cvut.cz/imr/TSPSD',   # "All source codes are available at" (arXiv)
    '10.1109/LRA.2024.3455848': 'https://github.com/ChuweiW/st_om',   # "All codes are available at" (arXiv)
    '10.1109/LRA.2024.3447476': 'https://github.com/paragkhanna1/STLHandovers',   # first author's repo with the experiments (IEEE PDF)
    '10.1109/LRA.2024.3430709': 'https://github.com/ADVRHumanoids/nn_laser_spot_tracking',   # "The laser spot detection stack is available at" (arXiv)
    '10.1109/LRA.2024.3433748': 'https://github.com/visionbike/FANet',   # "The source code and data" (IEEE PDF)
    '10.1109/LRA.2024.3438039': 'https://github.com/LorisR/OrientationControl',   # "The related code is also available" (IEEE PDF)
    '10.1109/LRA.2024.3416070': 'https://github.com/HMCL-UNIST/ActiveMotionPlanning',   # experiment video and parameters on GitHub ('-' lost in the text; PDF hyperlink)
    '10.1109/LRA.2024.3401128': 'https://github.com/SunannnSun/damm',   # "DAMM is implemented in C++ ... available online" (arXiv)
    '10.1109/LRA.2024.3387109': 'https://github.com/tsender/bacre_2D',   # "Code and implementation details at" (IEEE PDF; also the ROS2 interface auto_scene_gen)
    '10.1109/LRA.2024.3384037': 'https://github.com/liamreneroy/RL_audio',   # "Codebase:" (arXiv)
    '10.1109/LRA.2023.3331886': 'https://github.com/Zero8319/DACOOP-A',   # "attached codes" (arXiv)
    '10.1109/LRA.2024.3363543': 'https://github.com/JingtianYan/PSB-RAL',   # "The source code for our method and baselines is publicly available" (IEEE PDF)
    '10.1109/LRA.2023.3346748': 'https://github.com/Joohwan-Seo/GIC_Learning_public',   # "The GitHub repository of this project" (arXiv)
    '10.1109/LRA.2023.3345695': 'https://gitlab.lrz.de/edm-project/edm-prototype',   # "Link for the toolbox" (the EDM toolbox; IEEE PDF)
    '10.1109/LRA.2024.3349966': 'https://github.com/Rajpal9/Koopman_ZNN',   # co-author's repo named after the method (IEEE PDF)
    '10.1109/LRA.2023.3330678': 'https://github.com/tbs-ualberta/RAL-EMG-Based-Intention-Detection',   # authors' lab repo named after the paper (name cut in the PDF)
    '10.1109/LRA.2023.3331897': 'https://github.com/tugayalperen/Gradient_following_firmware',   # first author's firmware, the only repo in the PDF
    '10.1109/LRA.2023.3333700': 'https://github.com/InkyuAn/MicPairTrain',   # "please refer to the GitHub project" (IEEE PDF)
    '10.1109/LRA.2023.3333166': 'https://github.com/KaigeShi/Safety-Guaranteed-Task-Consistent-HRI',   # first author's repo named after the paper (IEEE PDF)
    '10.1109/LRA.2023.3335772': 'https://github.com/utiasDSL/ra_lan',   # authors' lab repo (arXiv hyperlink; text cut at the space)
    '10.1109/LRA.2023.3337695': 'https://github.com/TheGoblinTechies/DLO-perception-pipeline',   # "Implementation codes and test datasets are at" (PDF hyperlink)
    '10.1109/LRA.2024.3433749': 'https://github.com/LASER-Robotics/px4_firmware',   # authors' lab PX4 fork, thrust-control branch (arXiv); rule 2: "The implementation of our approach in the PX4 code is also available as an open-source[1]"
    '10.1109/LRA.2024.3469816': 'https://github.com/jrl-umi3218/mc_rtc',   # rule 2: "The tool change sequence is integrated into our task-space control framework[7]" (mc_rtc, IEEE PDF)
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
URL_REVIEW.update({
    'https://github.com/radarsimx/radarsimpy': 'https://github.com/Kshitizbansal/shenron-radar-simulator',   # RadarSimPy is the simulator compared with; "SHENRON is open-source and available at" its project page, which links the first author's repo (description = paper title)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/hku-mars/iBTC': 'https://github.com/hku-mars/iBTC',   # README names this RA-L 2024 paper with link; authors' lab (hku-mars).
    'https://github.com/adasfag/TICMapNet': 'https://github.com/adasfag/TICMapNet',   # README names the paper (RA-L), lists the authors; holds code.
    'https://github.com/qymao/NavTr': 'https://github.com/qymao/NavTr',   # README names this paper with DOI; owner is first author Q. Mao; holds code (created 2026).
    'https://github.com/TIMClab-CAMI/Modeling-and-Control-of-Concentric-Tube-Continuum-Robots': 'https://github.com/TIMClab-CAMI/Modeling-and-Control-of-Concentric-Tube-Continuum-Robots',   # Description and README cite this exact paper with DOI; code by the authors.
    'https://github.com/lab-sun/iMCB-PGO': 'https://github.com/lab-sun/iMCB-PGO',   # Official implementation; README cites this paper (DOI); authors' lab.
    'https://github.com/RoboFeng/ITD': 'https://github.com/RoboFeng/ITD',   # README gives the exact title [RAL-2024]; ROS code.
    'https://github.com/lacduong/TacLeg': 'https://github.com/lacduong/TacLeg',   # Hardware paper: STEP design files; README cites this letter; owner is the sole author.
    'https://github.com/vsislab/RoboTamer4Qmini': '',   # Lab's Qmini bipedal RL framework; main citation is a TASE 2025 paper, MCLER only listed among related works.
    'https://github.com/nriaziat/EMI-Hardened-Force-Sensor-PCB': 'https://github.com/nriaziat/EMI-Hardened-Force-Sensor-PCB',   # Hardware (KiCad PCB, case CAD) by first author; README refers to this paper for the design.
    'https://github.com/arclab-hku/MorAL_Quadruped_Robots': '',   # Project webpage only (HTML, figures, supplementary PDF); no code.
    'https://github.com/RobotFormAndFunction/BuffaloBytes': 'https://github.com/RobotFormAndFunction/BuffaloBytes',   # Hardware and code of Buffalo Byte; README cites this RA-L paper.
    'https://github.com/884992491X/RMSC-VIO': '',   # Dataset description only (README, config, images); no code.
    'https://github.com/NathanCrombez/DHPVS': 'https://github.com/NathanCrombez/DHPVS',   # DHPVS ROS code by first author N. Crombez; same title.
    'https://github.com/Weixin-Ma/Triplet-Graph': 'https://github.com/Weixin-Ma/Triplet-Graph',   # README cites this exact paper; code by first author.
    'https://github.com/5had3z/motion-perceiver': 'https://github.com/5had3z/motion-perceiver',   # Official implementation; README cites this paper with DOI.
    'https://github.com/dcmlr/groundgrid': 'https://github.com/dcmlr/groundgrid',   # Source code for this article (DOI given).
    'https://github.com/thibnoel/skel_disk_graph_roadmap': 'https://github.com/thibnoel/skel_disk_graph_roadmap',   # Implementation of this paper (cited as under review) by first author T. Noël.
    'https://github.com/SJWang2015/MixSF-3DNet': 'https://github.com/SJWang2015/MixSF-3DNet',   # Code for this work (renamed MixSF-3DNet) by first author S. Wang.
})
