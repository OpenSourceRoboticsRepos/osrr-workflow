"""IROS 2016 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../IROS/2016/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../IROS/2016/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    'https://github.com/ymollard/APEX': 'https://github.com/sebastien-forestier/IROS2016',   # APEX holds the later IMGEP work; the first author's IROS2016 reproducibility repo (rule 3: kept, its README links this paper's HAL PDF, hal-01384566, though it does not spell out the title)
    'https://github.com/stack-of-tasks/pinocchio': 'https://github.com/humanoid-path-planner/hpp-core',   # Pinocchio is a library HPP uses; hpp-core is the HPP software of the paper (rule 2/3: "The motion planning features of HPP are implemented in hpp-core", IEEE PDF)
    'https://bitbucket.org/athapoly/datasets': '',                 # "Our recorded datasets": data only
    'https://github.com/coal-library/coal': '',                    # collision library (HPP-FCL), not the paper's planner
    # 'https://github.com/SPQRTeam/spqrnao2015': 'https://github.com/francescoriccio/r_coordination_ros' removed: rule 3, r_coordination_ros is a guess from the author's account; rules 1+2, "The coordination system can be found integrated in the soccer specific framework at" spqrnao2015 (IEEE PDF fn. 2), kept though gone
    # 'https://bitbucket.org/vguizilini/cvpp': '' removed: rules 1+2, "All coding and plotting for this paper was done using CVPP, a homegrown C++ library freely available in ... A demo of LARD-HM is included in this library" (IEEE PDF), kept though gone
    'https://github.com/chiliepfl/attention-tracker': '',          # CHILI Lab's tool the paper uses
    'https://github.com/dartsim/dart': '',                         # DART library, not the paper's planner
})
PICK.update({
    '10.1109/IROS.2016.7759549': 'https://github.com/baggepinnen/PFSeamTracking.jl',   # first author's (F. Bagge Carlson) particle filter seam tracking
    '10.1109/IROS.2016.7759561': 'https://github.com/BCLab-UNM/iAnt-ARGoS',           # rule 3: was MPFA-ARGoS (not named by the paper, created later); the PDF says "Source code is available on Github[1]" = iAnt-ARGoS/tree/lukey_development (branch exists)
    '10.1109/IROS.2016.7759652': 'https://github.com/BCLab-UNM/DDSA-ARGoS',           # "The software used in this work is available on GitHub"
    '10.1109/IROS.2016.7759827': 'https://github.com/EwoudSmeur/paparazzi',            # first author's fork, branch IROS2016 with the experiment (rule 2: the PDF names .../tree/IROS2016)
    '10.1109/IROS.2016.7759842': 'https://github.com/pierriko/atlaas',                # first author's (P. Koch) environment modeling library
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
    'https://bitbucket.org/athapoly/datasets': '',  # "our recorded datasets" only (rule 4)
    'https://github.com/coal-library/coal': '',  # collision library found on the HPP docs site the paper cites as the software used
    'https://github.com/chiliepfl/attention-tracker': '',  # CHILI lab's attention tracker the paper uses (other authors)
    'https://github.com/dartsim/dart': '',  # DART library the paper uses
})
