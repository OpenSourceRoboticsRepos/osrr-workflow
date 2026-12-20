"""RAL 2026 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2026/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2026/curation.py'))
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
    'https://github.com/LeoQLi/KITTI_odometry_evaluation_tool': '',   # an evaluation tool, not the paper's network
    'https://github.com/Ryung-coding/Ryung-coding': '',               # the author's GitHub profile page
    'https://github.com/tii-racing/drone-racing-dataset': '',         # dataset of an earlier paper by the same group
    'https://github.com/islboun/human-occupied-scene-datasets': '',   # datasets only
    'https://github.com/robotics-spinlab/snowyscenes': '',            # dataset only (download by e-mail)
    'https://github.com/CogRob/distributed-mapper': '',               # Choudhary et al.'s DGS library (2021), a baseline
    'https://github.com/HFTshoon/post-grasp-retrieval.git': 'https://github.com/HFTshoon/post-grasp-retrieval',  # '.git' suffix
    # A2
    'https://github.com/Gabrieleenx/Deformable': 'https://github.com/Gabrieleenx/Deformable_Tactile_Sensor',  # name cut at spaces
    'https://github.com/aralab-unr/CubeDrone': 'https://github.com/aralab-unr/Cube-Drone',  # '-' lost
    'https://github.com/PaIntLab/PCOL-280': 'https://github.com/PaInt-Lab/PCOL-280',       # '-' lost in the owner
    'https://github.com/ut-dragon-lab/aerial': 'https://github.com/ut-dragon-lab/aerial_lab',  # name cut at a space
    # 'https://github.com/Lhy-code/RECITE': '' removed: rule 1, own code, repository gone ("Project repository:", IEEE PDF)
    'https://github.com/serengil/deepface': '',                       # a face analysis library the paper uses
    'https://github.com/Joaquinecc/icp': 'https://github.com/Joaquinecc/icp_trajectory_alignment_osm',  # name cut at spaces
    'https://github.com/StavAshur/visibility': 'https://github.com/StavAshur/visibility_task_planning',  # name cut at spaces
    # 'https://github.com/VIPL-VSU/GAS-Robo': '' removed: rule 1, own code, repository gone ("The code is available on our project page.[1]", IEEE PDF)
    'https://github.com/Maritime-Autonomy-Lab/Multi-Session-Underwater-SL': 'https://github.com/Maritime-Autonomy-Lab/Multi-Session-Underwater-SLAM-With-Imaging-Sonar',  # cut at a line break
    'https://github.com/Byeong-Geon-KimISVC/MCDPR-Workspace-Tipping-Rotation': 'https://github.com/Byeong-Geon-Kim-ISVC/MCDPR-Workspace-Tipping-Rotation',  # '-' lost
    'https://github.com/PRBonn/rko': 'https://github.com/PRBonn/rko_lio',  # name cut at a space
    'https://github.com/LinReseach/Gaze-Aware-TaskFramework': 'https://github.com/LinReseach/Gaze-Aware-Task-Framework',  # '-' lost
    'https://github.com/ma-weiss/Lagrangian-Neural-Net': 'https://github.com/ma-weiss/Lagrangian-Neural-Network_CTC',  # cut at a line break
    'https://github.com/sanjeevrs2000/ipp': 'https://github.com/sanjeevrs2000/ipp_dyntrack',  # name cut at a space
    'https://github.com/Zolkin1/robot': 'https://github.com/Zolkin1/robot_rl',  # name cut at a space
    'https://github.com/MichaelGrupp/evo': '',                        # trajectory evaluation tool the paper uses
    # 'https://github.com/JUGGHM/ArtCore': '' removed: rule 1, own code, repository gone ("We open source our codes, weights, and supplementary materials", IEEE PDF)
    'https://github.com/PRBonn/retro': 'https://github.com/PRBonn/retro_slam',  # name cut at a space
    # 'https://github.com/kyu19515/RoAD': '' removed: rule 1, own code, repository gone ("Code is available at", IEEE PDF)
    'https://github.com/zhutianqi2006/cuda_dq_kernel': '',            # rule 3: another group's code (dq-gpu-mpc.github.io is a compared method, arXiv PDF fn. 1); the paper's own page is rcilab.khu.ac.kr/prmppi
})
PICK.update({
    '10.1109/LRA.2026.3746015': 'https://github.com/taewookum/Delta-monocular-pnp',  # "The code, the datasets, and the fine-tuned models are available at"
    '10.1109/LRA.2026.3732913': 'https://github.com/SoRoSim/iDCOL',          # authors' lab (Renda); implicit differentiable collision detection
    '10.1109/LRA.2026.3728313': 'https://github.com/Stblacq/mesh_planner',   # first author's planner ("Setup available at ... mesh planner")
    '10.1109/LRA.2026.3711837': 'https://github.com/robotics-ETF/RPMPLv2',   # authors' lab motion planning library holding the method; rule 2: "The implementation of CFS45 method in C++ is available online here" (arXiv hyperlink)
    '10.1109/LRA.2026.3692328': 'https://github.com/leitianjian/sire',       # first author's simulator with the contact solver; rule 2: "The solver is implemented in an open-source MBS simulator Sire" (IEEE PDF)
    '10.1109/LRA.2026.3699241': 'https://github.com/wwwppp429/semantic-submap-hierarchical-transmission',  # the paper's hierarchical submap transmission
    '10.1109/LRA.2026.3668447': 'https://github.com/yifanxueseas/mmp_mcbf_control',  # "Code:" (first author)
    '10.1109/LRA.2026.3653339': 'https://github.com/utiasSTARS/ALLO',        # "The ALLO dataset and all open-source code are available at"
    '10.1109/LRA.2026.3655306': 'https://github.com/ArthurHDN/ral2026',      # "The code used is available at"
    '10.1109/LRA.2026.3655282': 'https://github.com/HITSZ-NRSL/Multi-Proxy', # description: official implementation of this paper
    '10.1109/LRA.2025.3643335': 'https://github.com/tfductft/paper-code',    # "Code is available at"
    '10.1109/LRA.2025.3641147': 'https://github.com/IRSg-ARG/UAV_3d_reconstruction',  # authors' group; the paper's planner (name cut in the text)
    '10.1109/LRA.2025.3643276': 'https://github.com/idra-lab/prolog_mdp',    # authors' lab; the paper's MDP generator
    '10.1109/LRA.2025.3645990': 'https://github.com/acachathuranga/LPFE',    # "The complete implementation of the MultiSLAM and LPFE"
    '10.1109/LRA.2025.3632086': 'https://github.com/AICPS/IterativeClusteringMRTA',  # "documentation, source code, and scripts ... are available at"
    '10.1109/LRA.2025.3632724': 'https://github.com/Ingukchoi/MultiViewAttentionCluTSP',  # an author's repository of the method
    '10.1109/LRA.2025.3632091': 'https://github.com/lhriscu/PARLAM',         # first author's ROS 2 architecture used in the study
    '10.1109/LRA.2025.3632714': 'https://github.com/aechen/HydraulicControlSystem',  # first author's control system
    '10.1109/LRA.2025.3632750': 'https://github.com/ASUDCT/EPM_PCB',         # "The related files and code are available at"
    '10.1109/LRA.2025.3634882': 'https://github.com/QUARRG/Lie_group_swarm', # authors' lab (Givigi); the paper's SO(3) swarm control
    '10.1109/LRA.2026.3763259': 'https://github.com/imulions/IR',            # "A compact reproducibility package is available at"
    '10.1109/LRA.2026.3761697': 'https://github.com/WRS-Lab/CDPR',           # "Source code is available at"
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
    'https://github.com/RIL-HRI/hri-grounding': 'https://github.com/RIL-HRI/hri-grounding',   # Companion repository with plan-generation code; README names the paper.
    'https://github.com/jmorris-harvard/fwmav-em-codesign': 'https://github.com/jmorris-harvard/fwmav-em-codesign',   # Research artifacts and code mapped to the paper sections; exact title; first author.
    'https://github.com/QingyangZhou0928/RGA6D': 'https://github.com/QingyangZhou0928/RGA6D',   # Implementation of RGA6D (RAL 2026, exact title).
    'https://github.com/Ashore2025LS/PARMACode': '',   # Code coming soon; only README and pictures.
    'https://github.com/JunWeiaa/underwater_ros2_control': 'https://github.com/JunWeiaa/underwater_ros2_control',   # SubCat ROS 2 control framework; README cites this paper (hardware in subcat-hw).
    'https://github.com/gaoyuxiang-seu/PACE': '',   # README and figures only; no code.
    'https://github.com/weiyitao1995/DRGC_PRO': '',   # Appendix PDF only; no code.
    'https://github.com/stack-of-tasks/pinocchio': '',   # doubtful, see review_doubtful.md: Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.
    'https://github.com/SuhBoGyeong/U-DiffPlan': 'https://github.com/SuhBoGyeong/U-DiffPlan',   # Source code of U-DiffPlan (RA-L 2026) by first author.
    'https://github.com/paaraujo/quasittudenet': 'https://github.com/paaraujo/quasittudenet',   # Official repository of this paper (exact title, DOI).
    'https://github.com/gbionics/jaxsim': 'https://github.com/gbionics/jaxsim',   # JaxSim README asks to cite this exact paper as its reference paper.
    'https://github.com/iismn/LSV-Loc': 'https://github.com/iismn/LSV-Loc',   # Official implementation, cites this paper.
    'https://github.com/tolstoys19/Multi-Joint_FEM': 'https://github.com/tolstoys19/Multi-Joint_FEM',   # FEM models and data for this paper (exact title); first author.
    'https://github.com/Y1bo-Zhao/Bidirectional': 'https://github.com/Y1bo-Zhao/Bidirectional',   # Companion code (MATLAB, PX4) for this paper with exact title.
    'https://github.com/SerkanErgunAAU/CapTac': '',   # Supplementary text only (README, gitDoc.md); no code.
    'https://github.com/StevenRice99/LLM-IK': 'https://github.com/StevenRice99/LLM-IK',   # LLM-IK code and results by first author S. Rice.
    'https://github.com/NKU-MobFly-Robotics/DOGL-SLAM': '',   # README, assets and a reference Dockerfile only; code not released.
    'https://github.com/marmotlab/P3GASUS': 'https://github.com/marmotlab/P3GASUS',   # P3GASUS framework code (marmotlab); cites this paper.
    'https://github.com/JT2106/Hyperdimensional-computing-tactile-sensing': 'https://github.com/JT2106/Hyperdimensional-computing-tactile-sensing',   # TactileHD code; README cites this exact paper.
    'https://github.com/chongchongjjj/clothmate': 'https://github.com/chongchongjjj/clothmate',   # ClothMate code with exact title.
    'https://github.com/TIERS/multi_modal_lidar_dataset': 'https://github.com/TIERS/multi_modal_lidar_dataset',   # Dataset paper's repository with baseline code and scripts; cites this paper.
    'https://github.com/LIO-Benchmark/LIO-Benchmark': 'https://github.com/LIO-Benchmark/LIO-Benchmark',   # Benchmark Docker-generation code; README cites this exact paper.
    'https://github.com/ethz-asl/granular-pushing': 'https://github.com/ethz-asl/granular-pushing',   # Code for this paper (exact title, authors).
    'https://github.com/yxzhang0322/GeoBridge-LIO': 'https://github.com/yxzhang0322/GeoBridge-LIO',   # GeoBridge-LIO code by first author Y. Zhang; exact subtitle.
    'https://github.com/mhnazeri/VertiFormer': 'https://github.com/mhnazeri/VertiFormer',   # VertiFormer code by the authors (README cites the arXiv preprint under the earlier title of the same work).
})
