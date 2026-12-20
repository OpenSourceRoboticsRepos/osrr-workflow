"""TRO 2024 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2024/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2024/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/libigl/libigl': '',                             # a library the paper uses
    'https://github.com/T-Da-Vinci/M3': 'https://github.com/T-Da-Vinci/M3Tac',   # space lost in the PDF ("M3 Tac")
    'https://github.com/CORE-RoboticsLab/HetNet': 'https://github.com/CORE-Robotics-Lab/HetNet',   # hyphen lost in the PDF
    'https://github.com/acolotti/equilibriacomputation-in-ibvs': '',   # rule 4: "The equations given to msolve ... as well as the list of all computed equilibria" (IEEE PDF fn 4), data only
    'https://github.com/ValveSoftware/openvr': '',                      # SDK used for the VIVE controllers
    'https://github.com/KavrakiLab/tamper-data': '',                    # ROS-bag data of the runs, not the planner's code
    'https://github.com/dayanbatuofu/Value': 'https://github.com/dayanbatuofu/Value_Appro_Game',   # underscores lost
    'https://github.com/AISLABsustech/Calibration': 'https://github.com/AISLAB-sustech/Calibration_of_Multi_Mic_Arrays',   # hyphen and underscores lost
    'https://github.com/AutoRally/autorally': '',                       # another platform listed by the survey
    'https://github.com/srl-freiburg/pedsim_ros': '',                   # pedestrian simulator used
    'https://github.com/stack-of-tasks/pinocchio': 'https://github.com/humanoid-path-planner/hpp-fcl',   # GJK++ is implemented in the authors' HPP-FCL (Willow team), not Pinocchio
    'https://github.com/HKUST-AerialRobotics/IMPACTOR': 'https://github.com/HKUST-Aerial-Robotics/IMPACTOR',   # hyphen lost
    'https://github.com/ppueyor/CineMPC': 'https://github.com/ppueyor/CineMPC_ros',   # underscore lost ("CineMPC ros")
    'https://github.com/hubernikus/nonlinear': 'https://github.com/hubernikus/nonlinear_obstacle_avoidance',   # underscores lost
    'https://github.com/AjSat/spatial': 'https://github.com/AjSat/spatial_V2',   # underscore lost; author's extension of spatial_v2 with the PV solver
    'https://gitlab.univ-nantes.fr/cosseroots/example': 'https://gitlab.univ-nantes.fr/cosseroots/library/matlab',   # example/tro-2023 is not public; the paper's library (also given in the PDF) is
    'https://github.com/google/draco': '',                              # compression library cited by the survey
    'https://github.com/lis-epfl/multi': 'https://github.com/lis-epfl/multi_agent_pkgs',   # name cut; author C. Toumieh's multi-agent planner packages
})
PICK.update({
    '10.1109/TRO.2024.3426368': 'https://github.com/MAPIRlab/Gas-Source-Localization',   # authors' lab; holds PMFS, the method of this paper
    '10.1109/TRO.2024.3400938': 'https://github.com/WestlakeAerialRobotics/MAV6D',   # authors' lab; README names this paper (code placeholder)
    '10.1109/TRO.2024.3355802': 'https://github.com/UNCCharlotte-CS-Robotics/LineCoverage-library',   # "The source code is available at"
    '10.1109/TRO.2024.3354176': 'https://github.com/baumanndominik/cme_based_classification_bounds',   # "The code for this example is available at" (author)
    '10.1109/TRO.2023.3343994': 'https://github.com/smartslab/THOR',   # "code ... of THOR is available at"; README names this paper
    '10.1109/TRO.2023.3344033': 'https://github.com/JPanThiago/Mission-Oriented-Controller-AutoGen',   # author J. Pan; name split by the PDF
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_TRO.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/srl-freiburg/pedsim_ros': '',  # pedestrian simulator the paper uses
    'https://github.com/google/draco': '',  # compression library found via a website, not this paper's code
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/rpng/R-VIO2': 'https://github.com/rpng/R-VIO2',   # R-VIO2 SLAM mode is the frontend of this TRO2024 paper; README cites it.
    'https://github.com/callmeray/ManiSkill-ViTac2024': 'https://github.com/callmeray/ManiSkill-ViTac2024',   # ManiSkill-ViTac code; README cites this exact T-RO paper as its reference; author R. Chen.
    'https://github.com/Feifan-Yan/2D-vs-3D-LiDAR-in-a-Featureless-Corridor': '',   # Slides about 2D vs 3D LiDAR by a third party; cites the paper only as a reference.
})
