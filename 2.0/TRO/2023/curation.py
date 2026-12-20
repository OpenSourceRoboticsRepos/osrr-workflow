"""TRO 2023 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2023/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2023/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/ZJU-IVI/RT-Less_10parts': '',                  # dataset only (README + licence), ContourPose code not in it
    'https://github.com/cdebeunne/phd_notes': '',                       # a PhD reading-notes list, not Dynam-SLAM code
    'https://github.com/qiayuanl/legged_control': 'https://github.com/leggedrobotics/ocs2',   # third-party reimplementation; the authors' perceptive locomotion is ocs2_perceptive in ocs2
    'https://github.com/MIT-SPARK/pose-baselines': 'https://github.com/MIT-SPARK/C-3PO',      # the paper releases C-3PO (main implementation) and pose-baselines; keep the method's repo
    'https://github.com/apacheck/synthesis': 'https://github.com/apacheck/synthesis_based_repair',   # '_based_repair' cut at a line break
    'https://github.com/TIMClab-CAMI/Cosserat-RodModeling-of-Tendon-Actuated-Continuum-Robots': 'https://github.com/TIMClab-CAMI/Cosserat-Rod-Modeling-of-Tendon-Actuated-Continuum-Robots',   # hyphen lost in the PDF
    'https://github.com/TempleRAIL/drl': 'https://github.com/TempleRAIL/drl_vo_nav',   # underscores lost ("drl vo nav")
    'https://github.com/OctoMap/octomap': 'https://github.com/ExistentialRobotics/SSMI',   # library used; the authors' (Atanasov lab) SSMI code is also linked in the PDF
    'https://github.com/haosulab/SAPIEN': 'https://github.com/angli66/simsense',   # simulator platform; the paper's own active-stereo module is SimSense (author A. Li), footnote 1
    'https://github.com/INRoL/inrol': 'https://github.com/INRoL/inrol_sim_cablewinding',   # underscores lost ("inrol sim cablewinding"), the authors' project built on this simulator
    'https://github.com/MaverickPeter/MR': 'https://github.com/MaverickPeter/MR_SLAM',   # name cut; MR_SLAM holds RING++ (author X. Xu)
    'https://github.com/dougsm/egad': '',                               # another paper's dataset cited by the review
    'https://github.com/NXROBO/spark': '',                              # the commercial robot platform used in experiments
    # rule 2 checked: jrl-umi3218/mc_rtc kept for 2023.3286069 ("Integration into our existing framework", arXiv PDF); legged_control -> ocs2 kept ("publicly available as part of the OCS2 toolbox")
})
PICK.update({
    '10.1109/TRO.2023.3311671': 'https://github.com/hku-mars/BALM',     # authors' repo; BALM2 (this paper) and its supplementary are in it
    '10.1109/TRO.2023.3304239': 'https://github.com/utiasASRL/Crystal_Ball_Nav',   # "Code: ..." footnote 3 (dataset is UTIn3D)
    '10.1109/TRO.2023.3288837': 'https://github.com/spykspeigel/aslr_to',   # author S. P. Chhatoi; "aslr to" with '_' lost
    '10.1109/TRO.2023.3263459': 'https://github.com/kkallengit/CE-PG',  # "Source code is available at" (IEEE PDF)
    '10.1109/TRO.2023.3258690': 'https://github.com/kei18/otimapp',     # project page kei18.github.io/otimapp; repo described as "(IJCAI-22, T-RO-23)"
    '10.1109/TRO.2022.3228128': 'https://github.com/AlirezaPedram/IG-RRTstar',   # "source code for Algorithm 1 is available at"
    '10.1109/TRO.2022.3224257': 'https://github.com/noether/paparazzi',   # "The code is available at" (author H. G. de Marina's fork, branch gvf_param_multi)
    '10.1109/TRO.2022.3218992': 'https://github.com/FreeformRobotics/MISO_connection',   # authors' lab; name split by the PDF
    '10.1109/TRO.2022.3216498': 'https://github.com/MarineRoboticsGroup/NF-iSAM',   # "NF-iSAM is open source at"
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
    'https://github.com/ZJU-IVI/RT-Less_10parts': '',  # the dataset only, README and licence (rule 4)
    'https://github.com/NXROBO/spark': '',  # the SPARK robot platform the paper uses
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/daeunSong/SSK': 'https://github.com/daeunSong/SSK',   # ROS implementation (partial) of SSK; README cites this paper.
})
