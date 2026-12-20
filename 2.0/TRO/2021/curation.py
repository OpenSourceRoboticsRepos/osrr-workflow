"""TRO 2021 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../TRO/2021/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../TRO/2021/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/UTS-CAS/in2laama_datasets': '',   # datasets only, no code
    'https://github.com/warrenbocphet/TriOmniwheel-Formation-Control': '',   # student project, not by the authors
    'https://github.com/baizhiyuan/PMAU-SLAM': 'https://github.com/gao12345ab/PHD-SLAM-2.0',   # PMAU-SLAM builds on this paper; the PDF's fn 1 names the authors' repo
})
PICK.update({
    '10.1109/TRO.2021.3076454': 'https://github.com/OxDuke/Bilevel-Planner',   # "Our algorithm, which is released as an open-source package2" (arXiv)
    '10.1109/TRO.2021.3070975': 'https://github.com/aorthey/MotionExplorer',   # "All code can be downloaded over github1" (arXiv)
    '10.1109/TRO.2021.3062306': 'https://github.com/lardemua/atom',   # ATOM, the paper's calibration framework, by the authors' lab (IEEE PDF)
    '10.1109/TRO.2021.3061983': 'https://github.com/XushengLuo/TLRRT_star',   # "The implementation is accessible from" (IEEE PDF)
    '10.1109/TRO.2020.3045643': 'https://github.com/RViMLab/TRO2021-Dynamic-Modelling',   # authors' lab repo named after the paper; cut at a line break in the text
    '10.1109/TRO.2020.3033715': 'https://github.com/TheEngineRoom-UniGe/ANDOR',   # the paper's AND/OR planner, authors' lab (IEEE PDF)
    '10.1109/TRO.2020.3014036': 'https://gitlab.com/wanweiwei07/wrs_nedo',   # "The proposed method is implemented as a plugin of ... wrs_nedo" (first author's); rule 2: kept, the paper says so
    '10.1109/TRO.2020.3043690': 'https://github.com/noether/paparazzi',   # rule 2: "All the related software has been developed within ... Paparazzi ... the codes are ready for others[6]" = this fork's branch gvf_advanced (arXiv PDF); same kind as TRO 2022.3224257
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
    'https://github.com/UTS-CAS/in2laama_datasets': '',  # lidar-inertial datasets only (rule 4)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/UTS-RI/in2laama_datasets': '',   # Dataset-only repository.
    'https://github.com/ebarnett2/batotp': 'https://github.com/ebarnett2/batotp',   # BA source code; README cites this T-RO article.
})
