"""IROS 2022 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2022/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2022/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/facebookresearch/image-goal-nav-dataset': '',   # dataset only (train/val data)
    'https://github.com/VBorjaDD/VBorjaDD': '',                     # a user's profile page, no code
    'https://github.com/kploeger/controlling_the_cascade_iros2022_presentation': '',  # slides of the talk, no code
    'https://github.com/nikleer/TextBasedGrasps': '',               # datasets only
    'https://github.com/SandeepManjanna/water_quality_dataset': '', # dataset only
    'https://github.com/ZJU-FAST-Lab/ego-planner-swarm': '',        # planner of other authors, cited in a footnote
    'https://github.com/yhenon/pytorch-retinanet': '',              # detector the paper uses
    'https://github.com/sxyu/pixel-nerf': '',                       # another paper's code (pixelNeRF)
    'https://github.com/CentroEPiaggio/lidar': 'https://github.com/CentroEPiaggio/lidar_based_map_updating',  # name cut at a line break
    'https://github.com/anthonysimeonov/ndf_robot': '',             # another paper's code (NDF)
    'https://github.com/gogojjh/cobra': '',                         # a later project of the first author, not this dataset paper
    'https://gitlab.com/fgi_nls/public': 'https://gitlab.com/fgi_nls/public/hd-map',  # path cut in the PDF
    'https://github.com/vikshree/hazard': '',                       # really vikshree/hazard_dataset: dataset only
    'https://github.com/tsangkai/slam': 'https://github.com/tsangkai/slam_demo',       # '_demo' lost in the PDF
    'https://github.com/zha0ming1e/InEKF': '',                      # unrelated library (GitHub search)
    'https://github.com/ethz-mrl/OKVIS2-X': '',                     # later system/paper of the same authors (2025)
    'https://github.com/umfieldrobotics/OceanSim': 'https://github.com/byu-holoocean/HoloOcean',  # wrong simulator from the GitHub search; HoloOcean is the authors'
    'https://github.com/KinZhang/mmfn': 'https://github.com/Kin-Zhang/mmfn',           # '-' lost in the PDF
    'https://github.com/EduardoSebastianRodriguez/phMARL': 'https://github.com/BaoqianWang/IROS22_DARL1N',  # wrong paper from the GitHub search; first author's repo
    'https://github.com/LCAV/pyroomacoustics': '',                  # library the paper uses
    'https://github.com/wubowen416/Controlling-the-Impression-of-Robotsvia-GAN-based-Gesture-Generation': 'https://github.com/wubowen416/Controlling-the-Impression-of-Robots-via-GAN-based-Gesture-Generation',  # '-' lost at a line break
    'https://github.com/ros-acceleration/acceleration': 'https://github.com/ros-acceleration/acceleration_firmware_kv260',  # '_firmware_kv260' lost in the PDF
    'https://github.com/xuhao1/TaichiSLAM': '',                     # unrelated project (GitHub search)
    'https://github.com/utamrl/social_gym': 'https://github.com/ut-amrl/social_gym',   # '-' lost in the PDF
    'https://github.com/OctoMap/octomap': '',                       # library the paper uses
    'https://github.com/quimortiz/dynoplan': 'https://github.com/IMRCLab/kinodynamic-motion-planning-benchmark',  # dynoplan is the later T-RO code; the PDF names the authors' benchmark repo
    'https://github.com/plusk01/pointcloud-plane-segmentation': '',   # rule 2: the first author's implementation of another method [50], used only to extract planes ("using our implementation[2] of [50]", arXiv PDF), not GraffMatch's code
})
PICK.update({
    '10.1109/IROS47612.2022.9982257': 'https://github.com/leggedrobotics/L3E',             # the paper's method (L3E), footnote in the arXiv PDF
    '10.1109/IROS47612.2022.9981115': 'https://github.com/arplaboratory/multi_robot_tracking',  # "Code:" (arXiv PDF p. 1)
    '10.1109/IROS47612.2022.9981679': 'https://github.com/rpapallas/PGF',                  # "we provide public access to the source code"
    '10.1109/IROS47612.2022.9982282': 'https://github.com/AABL-Lab/IROS2022_CAIR',          # "open-source implementation of CAIR"
    '10.1109/IROS47612.2022.9981957': 'https://github.com/scifiswapnil/UAV-uGV-system',     # repo of author S. Kalhapure, the paper's system
    '10.1109/IROS47612.2022.9982088': 'https://github.com/KTH-RPL-Planiacs/stl_multiclass',  # "Software, data and learned STL specifications" (name cut in the PDF)
    '10.1109/IROS47612.2022.9982245': 'https://github.com/semroco/giskardpy',              # the framework the paper presents (Giskard, first author's)
    '10.1109/IROS47612.2022.9981949': 'https://gitlab.com/mhagenow/HIL_Obj_Registration',  # first author's repo of the system
    '10.1109/IROS47612.2022.9981510': 'https://github.com/xf-zhao/ManipulateSound',         # first author's repo of the method
    '10.1109/IROS47612.2022.9981462': 'https://github.com/dfki-ric-underactuated-lab/robot_dance_generation',  # authors' lab, named after the paper
    '10.1109/IROS47612.2022.9981552': 'https://github.com/ZJU-FAST-Lab/Auto-Param-Adaption',  # authors' lab, the paper's method
    '10.1109/IROS47612.2022.9982174': 'https://github.com/SIRGLab/CTR-Shape-Estimation',   # authors' lab, named after the paper
    '10.1109/IROS47612.2022.9981750': 'https://github.com/EladMichael/probabilisticSemSlam',  # the paper's method
    '10.1109/IROS47612.2022.9981866': 'https://github.com/TUI-NICR/nicr-grasping',         # "Code for dataset generation and training models is available at"
    '10.1109/IROS47612.2022.9981168': 'https://github.com/aau-cns/scampi_ks_mars_fusion',  # authors' lab, the paper's kinematics-inertial fusion
    '10.1109/IROS47612.2022.9981136': 'https://github.com/thibnoel/disk_graph_prm',        # first author's repo of the method
    '10.1109/IROS47612.2022.9981200': 'https://github.com/shiftlab-nanodrone/sparse-gslam',  # the paper's sparse graph SLAM
    '10.1109/IROS47612.2022.9981299': 'https://github.com/Agricultural-Robotics-Bonn/visual-multi-crop-row-navigation',  # authors' lab, hyperlink in the arXiv PDF
    '10.1109/IROS47612.2022.9981354': 'https://github.com/MichaelMarav/lcd',               # author M. Maravgakis, contact detection code
    '10.1109/IROS47612.2022.9982020': 'https://github.com/AlexandreChenu/dcil',            # "The code of DCIL ... is provided here"
    '10.1109/IROS47612.2022.9982252': 'https://github.com/sabaak95/confusionDetection',    # first author's code and virtual humans
    '10.1109/IROS47612.2022.9981417': 'https://github.com/pengyuchu/DualCamFusion',        # "The code ... is open sourced"
    '10.1109/IROS47612.2022.9981480': 'https://github.com/Ameyapores/DVC',                 # first author's repo of the method
    '10.1109/IROS47612.2022.9981116': 'https://github.com/mazrk7/discvae',                  # "Code available at"
    '10.1109/IROS47612.2022.9981213': 'https://github.com/iitkcpslab/GAMRCPP',             # "Source code at"
    '10.1109/IROS47612.2022.9981748': 'https://github.com/altundasbatu/HybridNet_IROS2022',  # first author's repo ('_IROS2022' lost in the PDF)
    '10.1109/IROS47612.2022.9981967': 'https://github.com/heli-sudoo/HKDMPC',              # "could be found in our code"
    '10.1109/IROS47612.2022.9982283': 'https://github.com/TRI-ML/HAICU',                   # "All code, models ... will be made available at"
    '10.1109/IROS47612.2022.9982264': 'https://github.com/SDURobotNav/slopeLO',            # the paper's LiDAR odometry
    '10.1109/IROS47612.2022.9982180': 'https://github.com/robotics-upo/Heuristic_path_planners',  # authors' lab, '_path_planners' cut in the PDF
    '10.1109/IROS47612.2022.9982018': 'https://github.com/aria-systems-group/K-CBS',       # authors' lab, the paper's method
    '10.1109/IROS47612.2022.9981483': 'https://github.com/MikAmb95/IIWAFRI',               # "the reader is referred to ... for a free-access folder" (first author)
    '10.1109/IROS47612.2022.9981780': 'https://github.com/IntelligentControlSystems/bayesopt4ros',   # rule 2: "we provide an open-source implementation of (contextual) BO for ... ROS ... at" (arXiv PDF), a contribution of the paper
    '10.1109/IROS47612.2022.9981819': 'https://github.com/llach/ta11_sensor_tools',   # rule 2: the paper's controller, "The code is open-source and can be found on GitHub[1]" (arXiv PDF), first author
    '10.1109/IROS47612.2022.9982036': 'https://bitbucket.org/hbpneurorobotics/splishsplash',   # rule 2: the paper's Gazebo fluid plugin is in this fork ("...solid dynamics[1]" -> .../src/master/GazeboFluidSimulator, IEEE PDF)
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
    'https://github.com/yhenon/pytorch-retinanet': '',  # detector implementation by others the paper uses
    'https://github.com/LCAV/pyroomacoustics': '',  # acoustics simulation library the paper uses
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/MasakazuTobeta/AisinE2Pose': 'https://github.com/MasakazuTobeta/AisinE2Pose',   # Repo of first author (Tobeta) titled after the paper, with E2Pose inference code.
    'https://github.com/quantumbeam/powder_grinding': 'https://github.com/quantumbeam/powder_grinding',   # Homepage is this paper's DOI; authors' org ROS code.
    'https://github.com/zhixy/multical': 'https://github.com/zhixy/multical',   # README cites this Multical IROS 2022 paper; first author's code.
    'https://github.com/dfki-ric-underactuated-lab/design_controller_cooptimization_acrobot': 'https://github.com/dfki-ric-underactuated-lab/design_controller_cooptimization_acrobot',   # README says code, data and plots of this IROS 2022 paper; authors' lab.
    'https://github.com/elegracer/savitzky-golay-filtering-on-so3': 'https://gitlab.tue.nl/robotics-lab-public/savitzky-golay-filtering-on-so3',   # GitHub repo is a third-party copy; it says forked from the authors' TU/e GitLab repo.
    'https://github.com/ZJU-FAST-Lab/kino_sampling_with_regional_opti': 'https://github.com/ZJU-FAST-Lab/kino_sampling_with_regional_opti',   # README names this paper; ZJU FAST Lab (authors) code.
    'https://github.com/cihuang123/WFH_locobot': 'https://github.com/cihuang123/WFH_locobot',   # README cites this WFH-VR paper; co-author's code.
    'https://github.com/fourier-scan-matcher/fsm-lidar-odometry': 'https://github.com/fourier-scan-matcher/fsm-lidar-odometry',   # README is this FSM IROS 2022 paper; authors' org code (archived).
    'https://github.com/raffmax/GeneratingFamiliesofOptimallyActuatedGaitsfromaLeggedSystemsEnergeticallyConservativeDynamics': 'https://github.com/raffmax/GeneratingFamiliesofOptimallyActuatedGaitsfromaLeggedSystemsEnergeticallyConservativeDynamics',   # README says it provides code for this paper; first author's code.
    'https://github.com/joaosalvado/DiMOpt': 'https://github.com/joaosalvado/DiMOpt',   # README title is DiMOpt paper; first author's code.
    'https://github.com/acefusion/acefusion': '',   # Empty repository (profile config, size 0), no code.
    'https://github.com/lis-epfl/lis-vision-flight': 'https://github.com/lis-epfl/lis-vision-flight',   # README bibtex cites this IROS 2022 paper; EPFL LIS (authors' lab) hardware and software.
    'https://github.com/chengchi-qy/PUA-MOS': '',   # Placeholder: README only, no code.
    'https://github.com/shantanusingh16/Indolayout': 'https://github.com/shantanusingh16/Indolayout',   # README cites this IndoLayout paper (DOI); first author's code.
    'https://github.com/lewisjiang/puma-lio': '',   # Placeholder: README only, no code.
    'https://github.com/vutran86/DeepCIR': 'https://github.com/vutran86/DeepCIR',   # First author's repo for DeepCIR with code and dataset folders.
})
