"""ICRA 2018 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2018/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2018/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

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

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/pfnet-research/picking-instruction': '',   # rule 4: dataset only (PFN-PIC: README and an image)
    'https://github.com/AMZ-Driverless/fsdresources': '',   # rule 4: "a dataset used for some experiments is available at" (fsd_resources also gone)
    'https://github.com/BritskNguyen/icra2018': '',   # rule 4: "The datasets collected ... can be downloaded at" (icra2018_uwb_sensor_fusion: data and plotting scripts)
    'https://github.com/kctess5/range': 'https://github.com/kctess5/range_libc',   # "range libc", '_' lost in the PDF; first author's ray-casting library (CDDT)
    'https://github.com/robotics-upo/upo': 'https://github.com/robotics-upo/upo_fcn_learning',   # "upo fcn learning", '_' lost in the PDF; authors' lab
    'https://github.com/rtv/Stage': '',   # Stage simulator the paper uses
    'https://github.com/Photogrammetry-Robotics-Bonn/fast': 'https://github.com/Photogrammetry-Robotics-Bonn/fast_change_detection',   # "fast change detection", '_' lost in the PDF; authors' lab
    'https://github.com/Georacer/last': '',   # last_letter: the authors' flight simulator, used to make simulation data, not the identification method's code
    'https://github.com/soseazi/pal': 'https://github.com/soseazi/pal_pepper',   # "providing our framework as an opensource" + footnote "pal pepper", '_' lost
    'https://github.com/shromonag/adversarial': 'https://github.com/shromonag/adversarial_testing',   # "A Python implementation of our framework ... adversarial testing.git", '_' lost
    'https://github.com/dartsim/dart': 'https://github.com/resibots/pautrat_2018_mlei',   # DART is a simulator; the appendix gives "Code of the experiments: https://github.com/resibots/pautrat_2018_mlei"
    'https://github.com/ethz-asl/rovio': '',   # ROVIO, other authors' VIO the paper compares with
})
PICK.update({
    '10.1109/ICRA.2018.8460863': 'https://github.com/HJReachability/meta_fastrack',   # "Code is written in C++ and is available as an open source ROS package" (arXiv footnote 6, "meta fastrack")
    '10.1109/ICRA.2018.8460947': 'https://github.com/ADVRHumanoids/Ctrl-MORE',   # the paper's framework, footnote 1 (IEEE PDF)
    '10.1109/ICRA.2018.8460968': 'https://github.com/onlytailei/gym_ped_sim',   # "we release a plugin for simulating pedestrians" (a contribution of the paper; footnote "gym ped sim")
    '10.1109/ICRA.2018.8462837': 'https://github.com/xiaozhuchacha/AOG_AR',   # "We build a communication interface between the HoloLens platform and ROS, and are publicly available online" (footnote 1)
    '10.1109/ICRA.2018.8460766': 'https://github.com/StanfordASL/TrafficWeavingCVAE',   # "source code for all results in this section ... available at" (arXiv)
    '10.1109/ICRA.2018.8461076': 'https://github.com/rrahmati/roboinstruct-2',   # "The source code of the system is available as open source at" (arXiv)
    '10.1109/ICRA.2018.8461180': 'https://gitlab.com/srrg-software/srrg_proslam',   # ProSLAM: "In addition to an open source implementation" (footnote 1)
    '10.1109/ICRA.2018.8460839': 'https://github.com/rock-slam/slam-uwv_kalman_filters',   # "The implementation is under open source license available on" (arXiv)
    '10.1109/ICRA.2018.8461083': 'https://github.com/resibots/blackdrops',   # "Code for replicating the experiments" (arXiv appendix)
    '10.1109/ICRA.2018.8461077': 'https://github.com/gtrll/gpslam',   # "We have open sourced the C++ code for our library ... for both estimation (gpslam) and planning (gtrll/gpmp2)"
    '10.1109/ICRA.2018.8460730': 'https://github.com/StanfordASL/LearnedSamplingDistributions',   # "Example code and the network architecture may be found at" (arXiv)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/StanfordMSL/QuadsManip': 'https://github.com/StanfordMSL/QuadsManip',   # README: simulation code of this ICRA 18 paper; StanfordMSL, authors' lab
    'https://github.com/v4rl-ucy/place_recognition_dataset_icra2018': '',   # Dataset-only repository (README only)
    'https://github.com/mezl/deepvp': 'https://github.com/mezl/deepvp',   # Owner is author Chin-Kai Chang; repo names this paper and includes paper PDF; only the street-view dataset collection script
})
