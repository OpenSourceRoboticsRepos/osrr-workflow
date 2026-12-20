"""ICRA 2025 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2025/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2025/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW = globals().get('URL_REVIEW', {})
PICK = globals().get('PICK', {})
URL_REVIEW.update({
    # A1
    'https://github.com/react/react': '',                                   # the React JS library, not the REACT paper
    'https://github.com/ChampagneAndfragrance/Dino_Diffusion_Parking_Official': 'https://github.com/ChampagneAndfragrance/wtr_nav_kt',  # author's other paper; wtr_nav_kt README names this ICRA 2025 paper
    'https://github.com/LEMMo-Plan/LEMMo-Plan': '',                         # project website only (index.html), no code
    'https://github.com/LannnSun/Suite-IN-dataset': '',  # rule 4: dataset only; rule 3: Suite_IN (the earlier correction) is not named by the paper and its README is only "# Suite_IN"
    # A2
    'https://github.com/ctu-mrs/flight': 'https://github.com/ctu-mrs/flight_forge',  # space lost in the PDF ("flight forge")
    'https://github.com/cl-gao777/mimo-sar-camera-fusion': '',              # an unrelated paper list
    'https://github.com/castacks/visafe': '',                               # project-page template of another paper
    'https://github.com/koide3/caratheodory2': '',                          # supplementary code of the authors' IROS 2023 paper
    'https://github.com/arpg/sceneSense_ws': 'https://github.com/arpg/SceneSense',  # not found; "Public release of SceneSense code"
    'https://github.com/mczhi/gen-drive': '',                               # not found; mczhi/GenDrive is the project website only
    'https://github.com/CHTiansweet/Topography-awareGas-Source-Localization': 'https://github.com/CHTiansweet/Topography-aware-Gas-Source-Localization',  # '-' lost in the PDF
    'https://github.com/PaoloForte95/planning_domains': 'https://github.com/PaoloForte95/athena',  # footnote 1 "the proposed system" is athena; planning_domains holds PDDL domains
    'https://github.com/Improbable-AI/dexenv': '',                          # code of the authors' Visual Dexterity paper
    # 'https://github.com/Calvindrinks/music-walker': '' removed: rule 1, the Code button of the project page named in the abstract ("The video and code are available at"; in the old workflow's CSV), gone
    'https://github.com/google-deepmind/mujoco': '',                        # a simulator the paper uses
    'https://github.com/Tsinghua-MARSLab/StateTransformer': 'https://github.com/Tsinghua-MARS-Lab/StateTransformer',  # '-' lost in the PDF
    'https://github.com/N9TT9G0A-B7FQ-RANC/ICRA': '',                       # not found (anonymous account gone)
    'https://github.com/SYSU-HILAB/am-planner': '',                         # the lab's other (T-RO) paper
    'https://github.com/raptor-ethz/1': 'https://github.com/raptor-ethz/raptor_setup',  # footnote mark run in; raptor_setup is the project's setup repo (earlier hand pick)
    'https://github.com/wg-perception/people': '',                          # a ROS package the paper uses
    'https://github.com/PeteBai/DcTDM.Research': 'https://github.com/PeteBai/DcTDM',  # next sentence ("Research was sponsored") run in
    'https://github.com/Arena-Rosnav/.github': 'https://github.com/Arena-Rosnav/arena-rosnav',  # organisation docs repo -> the platform repo
    'https://github.com/zenodo/zenodo-rdm': '',                             # Zenodo's own software
    'https://github.com/ZikangYuan/semi': 'https://github.com/ZikangYuan/semi_elastic_lio',  # '_' lost in the PDF
    'https://github.com/ai4co/eph-mapf': '',                                # another paper's code (EPH, IROS 2024), a baseline
    'https://github.com/ease-crc/soma': '',                                 # another group's ontology
    'https://github.com/joon725/LLM-Plannerfor-Abstract-Commands': 'https://github.com/joon725/LLM-Planner-for-Abstract-Commands',  # '-' lost in the PDF
    'https://gitlab.com/apl-ocean-engineering/raven': '',                   # not found
    'https://gitlab.com/HCRLab/project': '',                                # not found (project page path, not a repo)
    'https://github.com/zju3dv/Vox-Surf': '',                               # "More Research" link to another paper
    'https://github.com/DAG-Diff/dual-arm-grasp-diffusion': '',             # another paper (DAGDiff, ICRA 2026)
    'https://github.com/AutoSyst/In-PipeNavigation-Development-Environment': 'https://github.com/AutoSyst/In-Pipe-Navigation-Development-Environment',  # '-' lost in the PDF
    'https://github.com/Pepsi-berry/drones-truckcooperative-delivery': 'https://github.com/Pepsi-berry/drones-truck-cooperative-delivery',  # '-' lost in the PDF
    'https://github.com/sijanz/scene': 'https://github.com/sijanz/scene_graph_room_classification',  # cut at '_' in the PDF
    'https://github.com/ewfuentes/robot/tree/main/experimental/beacon_sim': 'https://github.com/ewfuentes/robot',  # /tree/ path -> repo root
    'https://github.com/rail-berkeley/fmb': '',                             # another group's benchmark
    'https://github.com/haotian-liu/LLaVA': '',                             # a model the paper uses
    'https://github.com/ihuicatl/rmw': 'https://github.com/ihuicatl/rmw_wasm',  # cut at '_' in the PDF
    'https://github.com/NVlabs/FoundationPose': '',                         # a baseline's code
    'https://github.com/lichadelz/sdfsc': '',                               # not found, no such repository of the user
    'https://github.com/security/advanced-security': 'https://github.com/AutonomousRoboticEvolution/AREFramework',  # abstract names github.com/AutonomousRoboticEvolution; its only repo
    'https://github.com/DRIVE-LABCMU/meta-learning-model-adaptation': 'https://github.com/DRIVE-LAB-CMU/meta-learning-model-adaptation',  # '-' lost in the PDF
    'https://github.com/jacobhenningsson95/SynMfg': 'https://github.com/jacobhenningsson95/SynMfg_Code',  # cut at '_' in the PDF
    'https://github.com/facebookresearch/fairo': '',                        # a robotics platform the paper uses
    'https://github.com/aiplan4eu/unified-planning': '',                    # a library the paper uses
})
PICK.update({
    '10.1109/ICRA55743.2025.11128164': 'https://github.com/maxrobic/SFERA',            # repo of author M. Robic for the new camera
    '10.1109/ICRA55743.2025.11128236': 'https://github.com/LanHEU/CTS',                # "CTS code can be obtained in"
    '10.1109/ICRA55743.2025.11127424': 'https://github.com/LehighBlimpGroup/BlimpSwarm',  # "the fully documented software-hardware repository"
    '10.1109/ICRA55743.2025.11128837': 'https://github.com/Bob-Eric/rmus2024_solution_ZeroBug',  # "all code ... our GitHub repository", name cut in the text
    '10.1109/ICRA55743.2025.11127942': 'https://github.com/jstyrud/BETR-XP-LLM',       # first author's repo for the method
    '10.1109/ICRA55743.2025.11127558': 'https://github.com/enunezs/DiegeticGazeControl',  # pipeline and Docker containers released under GPL v3
    '10.1109/ICRA55743.2025.11127835': 'https://gitlab.ibr.cs.tu-bs.de/alg/disc-covering',  # authors' group (TU Braunschweig, Fekete/Perk)
    '10.1109/ICRA55743.2025.11128471': 'https://gitlab.ibr.cs.tu-bs.de/alg/imperfect-sensor-search',  # authors' group; '-' lost in the text
    '10.1109/ICRA55743.2025.11127744': 'https://github.com/EndoluminalSurgicalVision-IMR/Sim2Real5Mins',  # "Code is at:"
    '10.1109/ICRA55743.2025.11127578': 'https://github.com/utsTianchengLi/Bone-registration-for-CAOS',  # first author's repo, title footnote
    '10.1109/ICRA55743.2025.11128680': 'https://github.com/despargy/maestro_mujoco',   # "the code of this work is open-sourced"
    '10.1109/ICRA55743.2025.11127367': 'https://github.com/Heng-Robotics/Humor_aware_chat_framwork',  # the framework's repo; name cut at a line break
    '10.1109/ICRA55743.2025.11128790': 'https://github.com/tudelft/optimal_quad_control_RL',  # authors' lab, branch icra2025 -> repo root
    '10.1109/ICRA55743.2025.11128465': 'https://github.com/rst-tu-dortmund/mhp4hri',   # authors' lab, branch next-best-trajectory -> repo root
    '10.1109/ICRA55743.2025.11127371': 'https://github.com/SophieHsu/3d-plan-eval',    # first author's VR domain with FOV-aware planning used in the study
    '10.1109/ICRA55743.2025.11128855': 'https://github.com/AgileRoboticsLab/SoftRobotics-Microspines',  # "tracking algorithm and data processing code is available"
    '10.1109/ICRA55743.2025.11128522': 'https://github.com/trustworthyais/miril',      # "The code and benchmark are available at"
    '10.1109/ICRA55743.2025.11128287': 'https://github.com/HeartLab-McMaster/MagnetOptimization',  # authors' lab, made for this paper (2024)
    '10.1109/ICRA55743.2025.11127745': 'https://github.com/cognitive-robots/gce_vbai_lrp_paper_resources',  # description names this ICRA 2025 paper
    '10.1109/ICRA55743.2025.11128799': 'https://github.com/CLAIR-LAB-TECHNION/ICRA25_OWR',  # authors' lab, named for this paper
    '10.1109/ICRA55743.2025.11128415': 'https://github.com/DTNS-DTSP/DTNS_DTSP',        # "Code and related materials are available at"; '_' lost
    '10.1109/ICRA55743.2025.11127856': 'https://github.com/dynamicmobility/mat-hopper',  # "Code Repository:"
    '10.1109/ICRA55743.2025.11128673': 'https://github.com/nasa/astrobee',             # "The code is made available": localization folder of the authors' Astrobee repo
    '10.1109/ICRA55743.2025.11128714': 'https://github.com/peterso/robotlearningblock',  # "Project Repo", first author's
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_ICRA.md, 2026-12-19)
# (the other picks of this sheet for this folder were already rejected above: N9TT9G0A-B7FQ-RANC/ICRA, ease-crc/soma,
# apl-ocean-engineering/raven, rail-berkeley/fmb)
URL_REVIEW.update({
    'https://github.com/eclipse-sumo/sumo': '',   # SUMO traffic simulator the paper uses (a script cited in a footnote)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/HyPAIR/CPDOT': 'https://github.com/HyPAIR/CPDOT',   # Description: code for this ICRA 2025 paper; HyPAIR, authors' lab
    'https://github.com/UNC-Robotics/eos': 'https://github.com/UNC-Robotics/eos',   # README: cite this ICRA 2025 paper; UNC-Robotics, authors' lab
})
