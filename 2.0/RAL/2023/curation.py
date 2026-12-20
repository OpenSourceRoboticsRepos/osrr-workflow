"""RAL 2023 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2023/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2023/curation.py'))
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
    'https://github.com/Livox-SDK/livox_camera_lidar_calibration': '',   # the vendor's calibration tool the paper uses
    'https://github.com/brewery31/Articles_about_UAVs_and_Robtics': '',   # a list of papers (awesome list)
    'https://github.com/zhulf0804/3D-PointCloud': '',                     # a list of point-cloud papers and datasets
    'https://github.com/chy525/DRIO-dataset': '',                         # dataset only (a Drive link), no code
    'https://github.com/SYSU-RoboticsLab/GrAco': '',                      # dataset only (download page), no code
    'https://github.com/aldipiroli/semantic_spray_dataset': '',           # the SemanticSpray dataset and its loader, not the detection method
    # A2
    'https://gitlab.lrz.de/tum-cps/mpr': 'https://github.com/CommonRoad/commonroad-mpr',   # gone from gitlab.lrz.de; its README points to this maintained copy (rule 1 checked: moved by the authors' own group, not someone else's copy)
    'https://github.com/paso04/AutonomousCamera-Motion': 'https://github.com/paso04/Autonomous-Camera-Motion',   # '-' lost in the PDF; holds the dataset and the online model code
    'https://github.com/iit-DLSLab/reactive': 'https://github.com/iit-DLSLab/reactive_landing_controller',   # name cut at the space in the PDF
    'https://github.com/mrdoob/three.js': '',                               # a JavaScript library used by the project page
    'https://github.com/hsp-iit/adaptive-tactile-forcecontrol': 'https://github.com/hsp-iit/adaptive-tactile-force-control',   # '-' lost at the line break
    'https://github.com/davidpaulius/foon': 'https://github.com/davidpaulius/foon_api',   # name cut at the space; the authors' FOON API and dataset
    'https://github.com/nubot-nudt/LuSeg': 'https://github.com/lab-sun/InconSeg',   # LuSeg is another paper; InconSeg is the corresponding author's lab repo for this paper
    'https://github.com/LeoZhiheng/LeoZhiheng': '',                        # the author's profile page, no STTracker repo
    'https://github.com/yukaitung/lgdxrobot2-ros2': '',                    # an unrelated robot found by the GitHub search
    'https://github.com/xielang404/SupplementaryFile': '',                 # a supplementary PDF with pseudo-code, no code
    'https://github.com/kshitijgoel007/la3dm': '',                         # a fork of the LA3DM baseline, cited in a footnote
    'https://github.com/uzh-rpg/learned': 'https://github.com/uzh-rpg/learned_inertial_model_odometry',   # name cut at the spaces
    'https://github.com/Gaoyuan-Liu/Nonprehensile-Augmented-TAMP': 'https://github.com/Gaoyuan-Liu/Non-prehensile-Augmented-TAMP',   # '-' lost at the line break
    'https://github.com/Bharath2/Quadrotor-Simulation': '',                # another person's quadrotor simulator the paper uses
    'https://gitlab.umich.edu/iralcode/ral23-online-submodular-coordination': 'https://github.com/UM-iRaL/ral23-online-submodular-coordination',   # the umich GitLab copy is not reachable; same repo on the lab's GitHub
    'https://github.com/ZiliangMiao/Hybrid': 'https://github.com/ZiliangMiao/Hybrid_Mapping_Cocalibration',   # name cut at the spaces
    'https://github.com/lifelong-robotic-vision/openloris-scene-tools': '',   # tools of the OpenLORIS dataset the paper uses
    'https://github.com/RViMLab/2022-RAL-SOFA-softgrowing-robots': 'https://github.com/RViMLab/2022-RAL-SOFA-soft-growing-robots',   # '-' lost at the line break
    'https://github.com/utiasASRL/safe': 'https://github.com/utiasASRL/safe_and_smooth',   # name cut at the spaces
    'https://github.com/braziljs/conf-boilerplate': '',                    # a website template
    'https://github.com/Hilti-Research/hilti-slam-challenge-2022': '',   # rule 4: the dataset paper's challenge repository (ground truth, evaluation scripts, docs), not code of a method
})
PICK.update({
    '10.1109/LRA.2023.3327670': 'https://github.com/gira3d/gira3d-reconstruction',   # "Release 0.1.0 of" this repo is the proposed method (arXiv)
    '10.1109/LRA.2023.3306996': 'https://github.com/reso1/MIP-MCPP',   # first author's repo, footnote on the method (arXiv)
    '10.1109/LRA.2023.3309134': 'https://github.com/xjixzz/MISM',   # "The code and models will be available at" (arXiv)
    '10.1109/LRA.2023.3295252': 'https://github.com/BDEvan5/TrajectoryAidedLearning',   # "All the code from the experiments is ... available" (arXiv)
    '10.1109/LRA.2023.3284371': 'https://gitlab.tue.nl/robotics-lab-public/aim-aware-collision-monitoring',   # authors' lab repo named after the paper (IEEE PDF)
    '10.1109/LRA.2023.3291273': 'https://github.com/DrcdKAIST/Gazelle_NMPC_controller',   # "The simulation code is released at" (IEEE PDF)
    '10.1109/LRA.2023.3292581': 'https://github.com/UVA-DSA/COMPASS',   # "dataset and code to train and evaluate ... publicly available" (arXiv)
    '10.1109/LRA.2023.3268824': 'https://github.com/simon-lc/Silico.jl',   # first author's simulator, linked on page 1 (arXiv)
    '10.1109/LRA.2023.3280806': 'https://github.com/dipaco/robot_wind_navigation',   # first author's repo (arXiv hyperlink)
    '10.1109/LRA.2023.3264750': 'https://github.com/ignaciotb/UWExploration',   # first author's framework, the only repo in the PDF (IEEE)
    '10.1109/LRA.2023.3273518': 'https://github.com/lar-unibo/DLO3DS',   # "The DLO3DS source code is available at" (IEEE PDF)
    '10.1109/LRA.2023.3257708': 'https://github.com/Curiosi-Orch/BAEM-Predictor',   # "The code of this part is open-source" (IEEE PDF; also BAEM-ROS2)
    '10.1109/LRA.2023.3257707': 'https://github.com/dojo-sim/Dojo.jl',   # "implementation ... publicly available" in its DANO branch (arXiv)
    '10.1109/LRA.2023.3248378': 'https://github.com/ZJU-FAST-Lab/CertifiableMutualLocalization',   # authors' lab repo (arXiv footnote)
    '10.1109/LRA.2023.3248377': 'https://github.com/PKU-MACDLab/IMPC-OB',   # "publicly available at .../IMPCOB" ('-' lost in the PDF)
    '10.1109/LRA.2022.3229236': 'https://github.com/Nicolinho/ACC',   # first author's repo named after the method (arXiv)
    '10.1109/LRA.2022.3231833': 'https://github.com/tue-mps/cptl_with_social_gr',   # authors' lab repo named after the method (IEEE PDF)
    '10.1109/LRA.2023.3234773': 'https://gitlab.com/BRAIN_Lab/public/PBJC',   # "The source code and robot simulation are provided in" (IEEE PDF)
    '10.1109/LRA.2023.3234815': 'https://github.com/LanrenzzzZ/ST2',   # repo named after the method (IEEE PDF)
    '10.1109/LRA.2023.3234799': 'https://github.com/lar-unibo/DLO-WSL',   # authors' lab repo named after the method (IEEE PDF)
    '10.1109/LRA.2022.3222957': 'https://github.com/zizizihua/SASE-HRNet',   # "The codes and models are available at" (IEEE PDF)
    '10.1109/LRA.2022.3223021': 'https://github.com/shshlei/ompl',   # "the source codes are available at" (their OMPL fork; IEEE PDF)
    '10.1109/LRA.2022.3223556': 'https://github.com/PRBonn/hsmcl',   # authors' lab repo, first-page footnote (arXiv)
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
    '10.1109/LRA.2023.3316072': 'https://github.com/robotics-upo/hunav_sim',   # HuNavSim itself, "available at" (IEEE PDF p. 2), the authors' lab
    '10.1109/LRA.2023.3301272': 'https://github.com/SofaDefrost/SoftRobots.DesignOptimization',   # the paper's open-source toolbox (hyperlink in the IEEE PDF, p. 2), the authors' lab
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/MAPIRlab/GND-LO': 'https://github.com/MAPIRlab/GND-LO',   # README cites this paper with DOI; authors' lab (MAPIRlab).
    'https://github.com/KeerthiSagarSN/rospygradientpolytope': 'https://github.com/KeerthiSagarSN/rospygradientpolytope',   # README asks to cite this paper; first author's ROS code.
    'https://github.com/PRBonn/Mask4D': 'https://github.com/PRBonn/Mask4D',   # Official implementation of Mask4D; authors' lab (PRBonn).
    'https://github.com/Woodenonez/DyObAv-MPCnWTA-Warehouse': 'https://github.com/Woodenonez/DyObAv-MPCnWTA-Warehouse',   # README cites this paper; first author's code (archived).
    'https://github.com/jianzhang96/CRDN': 'https://github.com/jianzhang96/CRDN',   # Description and README name this RA-L 2023 paper; first author's code.
    'https://github.com/kevinkang1125/EM-Patroller': 'https://github.com/kevinkang1125/EM-Patroller',   # README: code repository for this paper; co-author's code.
    'https://github.com/DRL-Navigation/img_env': '',   # doubtful, see review_doubtful.md: Generic navigation simulator from the DRL-Navigation org that never names this paper; may be its environment but not its method code.
    'https://github.com/PRBonn/plant_pcd_segmenter': 'https://github.com/PRBonn/plant_pcd_segmenter',   # README: code for this publication; authors' lab (PRBonn).
    'https://github.com/PRBonn/LocNDF': 'https://github.com/PRBonn/LocNDF',   # README has this paper's exact title; authors' lab (PRBonn) code.
    'https://github.com/PRBonn/StyleGenForLabels': 'https://github.com/PRBonn/StyleGenForLabels',   # README: research code used in this paper; authors' lab (PRBonn).
    'https://github.com/reso1/LS-MCPP': '',   # LS-MCPP is the code of other papers (T-RO, AAAI'24) by other authors; only contains a reimplementation of TMSTC* as a baseline.
    'https://github.com/jmunozmendi/CollisionGP': 'https://github.com/jmunozmendi/CollisionGP',   # CollisionGP collision checker named in the title; first author's code (minimal README, paper not cited).
    'https://github.com/Kivo0/UsMicroMagSet': '',   # Dataset repository (images plus a plotting helper), no deep learning benchmark code.
    'https://github.com/PRBonn/DG-CWS': 'https://github.com/PRBonn/DG-CWS',   # README links this paper; authors' lab (PRBonn) code.
    'https://github.com/bashar-elnashef/Axial-underwater-egomotion': '',   # Placeholder: README says the implementation will be uploaded soon; only GIFs.
    'https://github.com/hku-mars/HBA': 'https://github.com/hku-mars/HBA',   # HBA, RA-L 2023 LiDAR bundle adjustment; authors' lab (hku-mars).
    'https://github.com/wwenhongich/LIO-FUSION': '',   # Only a README, no code.
    'https://github.com/SYSU-RoboticsLab/FAEL': 'https://github.com/SYSU-RoboticsLab/FAEL',   # README asks to cite this paper; authors' lab (SYSU-RoboticsLab).
    'https://github.com/PRBonn/kppr': 'https://github.com/PRBonn/kppr',   # README has this paper's exact title; authors' lab (PRBonn).
    'https://github.com/LeiXu1999/EPLF-VINS': 'https://github.com/LeiXu1999/EPLF-VINS',   # README has this paper's title and authors; first author's code.
    'https://github.com/ZJU-FAST-Lab/Auto-Filmer': 'https://github.com/ZJU-FAST-Lab/Auto-Filmer',   # README names this paper; authors' lab (ZJU-FAST-Lab).
    'https://github.com/i2Nav-WHU/IC-GVINS': 'https://github.com/i2Nav-WHU/IC-GVINS',   # README cites this paper; authors' lab (i2Nav-WHU).
    'https://github.com/lastflowers/midway': 'https://github.com/lastflowers/midway',   # Description: code for this RA-L 2022 paper; first author's MATLAB code.
})
