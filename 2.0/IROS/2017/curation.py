"""IROS 2017 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2017/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2017/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/gajena/frontier_explorer': '',             # a third party's reimplementation of the paper, not the authors'
    'https://github.com/Hawkeye-FineGrained/Hawkeye': '',          # unrelated 2023 image recognition toolbox with the same name
    'https://github.com/donnydcy/LC_NGSIM': '',                    # "This dataset comes with the paper": data and preprocessing scripts only
    'http://github.com/resibots/blackdrops': 'https://github.com/resibots/blackdrops',   # http -> https
    'https://github.com/srl-freiburg/pedsim_ros': '',              # pedestrian simulator the paper uses
    'https://bitbucket.org/planc509/pretouch': '',                 # not found; the link was to a dataset
    'https://bitbucket.org/athapoly/datasets': '',                 # datasets only
})
PICK.update({
    '10.1109/IROS.2017.8202311': 'https://github.com/cogsys-tuebingen/gerona',            # "The source code is available as part of the GeRoNa Framework"
    '10.1109/IROS.2017.8206042': 'https://github.com/ethz-asl/cuckoo_time_translator',    # authors' lab; the TDT algorithms "available as part of"
    '10.1109/IROS.2017.8206112': 'https://github.com/wyqsnddd/singularityAnalysis',       # first author's repository with the paper's calculations
    '10.1109/IROS.2017.8206140': 'https://github.com/alexandroid000/bounce',              # first author's bouncing robot simulator used for the results
    '10.1109/IROS.2017.8206556': 'https://github.com/roboticslab-uc3m/textiles',          # authors' lab repository for garment perception and manipulation
    '10.1109/IROS.2017.8206576': 'https://github.com/OpenPTrack/open_ptrack',             # authors' lab; branch with_object_tracking holds the paper's tracker
    '10.1109/IROS.2017.8206594': 'https://github.com/smARTLab-liv/noctoslam',             # the paper's NOctoSLAM, authors' lab
    '10.1109/IROS.2017.8206599': 'https://github.com/lounick/lwga',                       # first author's; README lists this paper (8206599)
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
    'https://github.com/srl-freiburg/pedsim_ros': '',  # pedestrian simulator the paper uses
    'https://bitbucket.org/athapoly/datasets': '',  # the authors' datasets only (rule 4)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/yzrobot/online_learning': 'https://github.com/yzrobot/online_learning',   # README cites this IROS 2017 paper; owner yzrobot is author Zhi Yan
    'https://github.com/ut-amrl/jpp': 'https://github.com/ut-amrl/jpp',   # README cites this IROS 2017 paper; ut-amrl, author Biswas' lab
    'https://github.com/STAR-Center/shecar': 'https://github.com/STAR-Center/shecar',   # README: work presented at IROS 2017; STAR-Center, authors Zhi/Schwertfeger
    'https://github.com/NoemieJaquier/Manipulability': 'https://github.com/NoemieJaquier/Manipulability',   # README reference [1] is this IROS 2017 paper; owner is author Jaquier
    'https://github.com/robotology/event-driven': '',   # doubtful, see review_doubtful.md: Authors' event-driven library lists this paper among many references; main citation is the Frontiers 2018 library paper
    'https://github.com/robotics-upo/siar_packages': 'https://github.com/robotics-upo/siar_packages',   # README: includes this paper's localization system (localization_siar, in branches demo_march_2017/alert_qt); authors' org robotics-upo
    'https://github.com/yf225/Learn2Smile': '',   # Only project page, slides, PDF and video; no code
    'https://github.com/HKUST-Aerial-Robotics/VINS-Mobile': 'https://github.com/HKUST-Aerial-Robotics/VINS-Mobile',   # VINS-Mobile lists this IROS 2017 paper among related papers; HKUST Aerial Robotics, author Qin; implements its initialization
    'https://github.com/baceituno/LittleDog': 'https://github.com/baceituno/LittleDog',   # README cites this IROS 2017 paper; owner is author Aceituno-Cabezas
})
