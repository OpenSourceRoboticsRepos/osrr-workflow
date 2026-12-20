"""ICRA 2015 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2015/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2015/curation.py'))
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
    'https://github.com/jbohg/render_kinect': '',   # the Kinect range-data simulator used to make the test data (footnote at "data is generated from a simulation"), not the particle filter's code
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/dangut/RGBiD-SLAM': 'https://github.com/dangut/RGBiD-SLAM',   # README cites this ICRA 2015 paper among related publications; owner dangut is author Gutiérrez-Gómez; full code
    'https://github.com/angusleigh/leg_tracker': 'https://github.com/angusleigh/leg_tracker',   # README cites this ICRA 2015 paper and ships it in reference_paper/; owner is author Leigh
    'https://github.com/gestom/long-term_topological_navigation': 'https://github.com/gestom/long-term_topological_navigation',   # Description names this ICRA 2015 paper (Fentanes et al.); owner gestom is co-author Krajník; holds code
    'https://github.com/RoboSherlock/robosherlock': 'https://github.com/RoboSherlock/robosherlock',   # Repository of the RoboSherlock framework the paper introduces, in the project org (Beetz lab); README does not cite the paper explicitly
    'https://github.com/ouafi98/project-230': '',   # MathWorks student project that only cites the paper as basis for its estimator; owner not an author
    'https://github.com/jbehley/octree': 'https://github.com/jbehley/octree',   # README: Octree implementation of this ICRA 2015 paper; owner is author Behley
    'https://github.com/martin-velas/SLAM_plus_plus': '',   # Self-declared unofficial private copy of SLAM++ by a non-author (official code on SourceForge)
    'https://github.com/ADVRHumanoids/OpenSoT': 'https://github.com/ADVRHumanoids/OpenSoT',   # README cites this ICRA 2015 paper (opensot:icra15); authors' lab org ADVRHumanoids; full library
    'https://github.com/andre-dietrich/SelectScript': 'https://github.com/andre-dietrich/SelectScript',   # README lists this paper as publication 1; owner is author Dietrich; holds code
    'https://github.com/ethz-asl/StructuralInspectionPlanner': 'https://github.com/ethz-asl/StructuralInspectionPlanner',   # README: toolbox of 'our paper' [1] = this ICRA 2015 paper; ethz-asl, author Bircher
    'https://github.com/pslade2/TactHand': 'https://github.com/pslade2/TactHand',   # README: open-source Tact hand, cite this paper; owner is author Slade; hardware design files
})
