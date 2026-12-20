"""IROS 2023 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2023/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2023/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/JackJu-HIT/RC-ESDF-2D': '',                 # a third-party reimplementation (owner not an author)
    'https://github.com/ScorpioBao/Causal-Learning-and-Uncertainty-Estimation': '',  # literature list
    'https://github.com/MIT-SPARK/Kimera-Multi-Data': '',           # dataset only
    'https://github.com/hsiehScalAR/Schuylkill_River_Dataset': '',  # dataset only
    'https://github.com/libigl/libigl': 'https://github.com/ZJU-FAST-Lab/Implicit-SDF-Planner',  # libigl is a library the paper uses; the PDF footnote names the authors' planner
    'https://github.com/RoboCupAtHome/Eindhoven2024': '',           # RoboCup competition page, unrelated
    'https://github.com/Acmece/IROS2023': '',                       # really Acmece/IROS2023_Com: a PDF of comments only, no code
    # 'https://github.com/dami23/WREG': '' removed: rule 1, own code, repository gone ("The implementation codes and trained models are available at", IEEE PDF)
    'https://github.com/OpenSourceRoboticsRepos/frostlab__actag': 'https://github.com/frostlab/actag',   # rule 1: our organisation's copy found by the GitHub search; the paper's own repository (gone) is kept instead
    'https://github.com/security/advanced-security': '',            # GitHub page, unrelated
    'https://github.com/AdaCompNUS/despot': '',                     # baseline (AR-DESPOT) of other authors
    'https://github.com/wearable-motion-capture/.github': 'https://github.com/wearable-motion-capture/arm-pose-estimation',  # organisation profile -> its arm pose estimation repo (rule 3: kept, the organisation named in the arXiv metadata is the paper's framework and its profile page names this module)
    'https://github.com/ehughson/voice': 'https://github.com/ehughson/voice_toolbox',      # '_toolbox' lost in the PDF (author E. Hughson)
    'https://github.com/ZhuFengdaaa/SOON': '',                      # another paper's code (SOON)
    'https://github.com/DaRL-LibSignal/PromptGAT': '',              # another group's paper (PromptGAT)
    # 'https://github.com/JanghyeonKimKR/IROS2023': '' removed: rule 1, own code, repository gone ("Our source code and data set can be found at", IEEE PDF)
    'https://github.com/githubsongsong/Fine-grained-Pointcloud-Object-Dataset': '',  # dataset only
    'https://github.com/arplaboratory/satelli': 'https://github.com/arplaboratory/satellite-thermal-geo-localization',  # cut at a line break
    'https://github.com/Mike2208/active': 'https://github.com/Mike2208/active_electric_perception',  # '_electric_perception' lost in the PDF
    'https://github.com/JINXER000/multiple-task-temporal-logicplanning': 'https://github.com/JINXER000/multiple-task-temporal-logic-planning',  # '-' lost at a line break
    'https://github.com/ZJU-FAST-Lab/LBFGS-Lite': '',               # optimizer library the paper uses
    'https://github.com/FocasLab/arenas': 'https://github.com/FocasLab/autonomous_exploration',  # misread in the PDF; the lab's repo of this framework (rule 3 checked: the two-column text reads "The implementation of the proposed framework can be found at https://github.com/FocasLab/ autonomous_exploration")
    'https://github.com/gamlj/gamlj': '',                           # statistics package
    'https://github.com/zenodo/zenodo-rdm': '',                     # Zenodo's own code, unrelated
    'https://github.com/core-robotics-research/unicycle': 'https://github.com/core-robotics-research/unicycle_motion_control_prediction',  # cut in the PDF
    'https://github.com/OctoMap/octomap': '',                       # library the paper uses
    'https://github.com/nutonomy/nuscenes-devkit': '',              # dataset devkit the paper uses
    'https://github.com/HealthcareRobotics/ViPER': 'https://github.com/Healthcare-Robotics/ViPER',  # '-' lost in the PDF
    'https://github.com/hku-mars/FAST': '',                         # FAST_LIO, a baseline of other authors
    'https://github.com/leggedrobotics/elevation': 'https://github.com/leggedrobotics/elevation_mapping_cupy',  # cut in the PDF; MEM is implemented there
    'https://github.com/Arena-Rosnav/.github': 'https://github.com/Arena-Rosnav/arena-rosnav',  # organisation profile/docs -> the platform repo
    'https://github.com/sannevw/scenario': 'https://github.com/sannevw/scenario_generation',  # '_generation' lost in the PDF
})
PICK.update({
    '10.1109/IROS55552.2023.10342117': 'https://github.com/raulgarcia66/ClutteredEnvPathOpt.jl',  # first author R. Garcia's package
    '10.1109/IROS55552.2023.10341762': 'https://github.com/Yuanzizizi/GMA-CADRL',          # named after the paper's method
    '10.1109/IROS55552.2023.10341871': 'https://github.com/uzh-rpg/pampc_for_power_line',  # "We release our code ... Code:" (arXiv PDF p. 1)
    '10.1109/IROS55552.2023.10341809': 'https://github.com/NilsDengler/view-point-pushing',  # first author's repo of the method
    '10.1109/IROS55552.2023.10342275': 'https://github.com/ethz-asl/autolabel',            # its README holds the paper's vision-language feature fields
    '10.1109/IROS55552.2023.10341558': 'https://github.com/ZJU-FAST-Lab/uneven_planner',   # authors' lab, the paper's planner
    '10.1109/IROS55552.2023.10342463': 'https://github.com/omron-sinicx/robotic-powder-weighing',  # named after the paper
    '10.1109/IROS55552.2023.10341356': 'https://github.com/STAR-Center/o-eFMT',            # the paper's optimized eFMT
    '10.1109/IROS55552.2023.10341713': 'https://github.com/Intelligent-Robotics-Lab/social-itl',  # authors' lab, the paper's system
    '10.1109/IROS55552.2023.10341609': 'https://github.com/lofrienger/OneToMany_ToolSynSeg',  # "detailed codes ... are available at"
    '10.1109/IROS55552.2023.10342157': 'https://github.com/herolab-uga/ROS-SEAL',          # the paper's SEAL
    '10.1109/IROS55552.2023.10342279': 'https://github.com/5G-ERA/signal_quality_network_application',  # authors' project, signal quality maps
    '10.1109/IROS55552.2023.10342243': 'https://github.com/HPCL-EI/InstinctEvolution',     # "The source code used in the paper is available at"
    '10.1109/IROS55552.2023.10341867': 'https://github.com/Muhayyuddin/visual-servoing',    # "Source code:"
    '10.1109/IROS55552.2023.10341556': 'https://github.com/RoboticSwarmControl/2023TiltMotionPlan',  # "Our simulation code ... shared at GitHub"
    '10.1109/IROS55552.2023.10342447': 'https://github.com/RobotiXX/MuSoHu-data-collection',  # authors' open-sourced data collection setup
    '10.1109/IROS55552.2023.10341941': 'https://github.com/SvenGronauer/phoenix-drone-simulation',  # first author's simulation used for the policies
    '10.1109/IROS55552.2023.10341942': 'https://github.com/sprkrd/sat_strips_learn',       # "Source code:" (first author's; '_strips_learn' lost in the PDF)
    '10.1109/IROS55552.2023.10341488': 'https://github.com/clear-nus/llm-human-model',     # authors' lab, named after the paper
    '10.1109/IROS55552.2023.10341850': 'https://github.com/caedoard/qdmc-cloth-manipulation',  # "The code for simulations ... are available at"
    '10.1109/IROS55552.2023.10341993': 'https://github.com/KTH-RPL-Planiacs/STL-RT-RRTstar',  # "implemented at"
    '10.1109/IROS55552.2023.10342465': 'https://github.com/abadithela/Dist-ConfusionMtrx',  # first author's code of the metrics
    '10.1109/IROS55552.2023.10342496': 'https://github.com/aria-systems-group/sym_quant_reactive_synth',  # first author K. Muvvala's code (cited as [25]; name broken in the PDF)
    '10.1109/IROS55552.2023.10341354': 'https://gitlab.com/predictive-flocking/predictive_flocking_in_the_presence_of_faulty_robots',  # named after the paper
    '10.1109/IROS55552.2023.10341717': 'https://github.com/epfl-lasa/autonomous_furniture',  # "Source code on" (authors' lab)
    '10.1109/IROS55552.2023.10341481': 'https://github.com/chiuau/multiplan',              # sole author T.-C. Au's code
    '10.1109/IROS55552.2023.10342392': 'https://github.com/ruiiu/DROC_Variance_Formula',   # first author R. Liu's code of the method
    '10.1109/IROS55552.2023.10341784': 'https://github.com/dfki-ric-underactuated-lab/case_study_traj_opt_hybrid_robots',  # authors' lab, the paper's case study
    '10.1109/IROS55552.2023.10341982': 'https://github.com/stephanie-aravecchia/obs-stats-NBV',  # first author's repo of the method
    '10.1109/IROS55552.2023.10342407': 'https://github.com/rbccps-iisc/CORNET2.0',         # authors' lab (IISc RBCCPS), the co-simulation framework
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
    'https://github.com/dami23/WREG': 'https://github.com/dami23/WREG_Self_KD',  # "implementation codes ... available at", name cut at the line break (old workflow had the same link from the abstract)
    'https://github.com/DaRL-LibSignal/PromptGAT': '',  # another paper's code found on a traffic-signal-control site the paper cites
    'https://github.com/ZJU-FAST-Lab/LBFGS-Lite': '',  # optimization library the paper uses
    'https://github.com/hku-mars/FAST': '',  # FAST_LIO, a baseline (cut name)
    'https://github.com/hsiehScalAR/Schuylkill_River_Dataset': '',  # dataset with one processing script (rule 4)
})
URL_REVIEW.update({
    'https://github.com/OpenSourceRoboticsRepos/frostlab__actag': 'https://bitbucket.org/frostlab/actag',  # overrides the 2026-12-18 entry: the paper's own repository is on Bitbucket (still there), not github.com/frostlab/actag (never existed)
})
PICK.update({
    '10.1109/IROS55552.2023.10341885': 'https://bitbucket.org/frostlab/actag',  # "an open-source library ... tag generation and tag detection, found at" (IEEE PDF p. 1)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/ShuoYangRobotics/Multi-IMU-Proprioceptive-Odometry': 'https://github.com/ShuoYangRobotics/Multi-IMU-Proprioceptive-Odometry',   # README says example code of this IROS 2023 paper; first author's repo.
    'https://github.com/daniel-perezb/Sparse-to-Dense': 'https://github.com/daniel-perezb/Sparse-to-Dense',   # README says opensource code for this IROS 2023 paper; first author.
    'https://github.com/HIRO-group/cat-rrt': 'https://github.com/HIRO-group/cat-rrt',   # README bibtex cites CAT-RRT IROS 2023; HIRO group (authors' lab) code.
    'https://github.com/LanrenzzzZ/DMCL': 'https://github.com/LanrenzzzZ/DMCL',   # README has the paper abstract and bibtex; code.
    'https://github.com/secorolab/FloorPlan-DSL': 'https://github.com/secorolab/FloorPlan-DSL',   # README asks to cite this IROS 2023 paper; SECORO lab (authors) code.
    'https://github.com/SIRGLab/bronchoscopy-dataset-and-benchmark': 'https://github.com/SIRGLab/bronchoscopy-dataset-and-benchmark',   # README says code of this IROS 2023 paper (plus a later JMRR paper); SIRG lab code.
    'https://github.com/shatsss/Competitive-Ants': 'https://github.com/shatsss/Competitive-Ants',   # README is this paper's title; first author's (Shats) code.
    'https://github.com/v4rl-ucy/dmce': 'https://github.com/v4rl-ucy/dmce',   # README says implementation of this IROS 2023 paper; code.
    'https://github.com/introlab/t-top': 'https://github.com/introlab/t-top',   # README lists this IROS 2023 paper; IntRoLab (authors) code, CAD and PCB.
    'https://github.com/thibaultbarbie/itirrt': 'https://github.com/thibaultbarbie/itirrt',   # First author's (Barbie, OMRON) repo with the ITIRRT planner code; README does not cite the paper.
})
