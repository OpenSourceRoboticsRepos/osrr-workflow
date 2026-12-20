"""ICRA 2022 hand corrections for workflow 2.0 (reviewed 2026-12-15)."""

# Picks that are not the paper's own code -> '' (rejected) or the right repository.
URL_REVIEW = {
    # IEEE PDF scans
    'https://github.com/tu-darmstadt-ros-pkg/legged': 'https://github.com/tu-darmstadt-ros-pkg/legged_locomotion_library',  # 'legged locomotion library': name broken in the PDF
    'https://github.com/ZhixianHu/pointing': '',          # 'pointing gesture dataset': a dataset, no code
    'https://github.com/florianwirth/two-wheeler-trajectory-dataset': '',  # a dataset, no code
    # GitHub search ('match')
    'https://github.com/vipulgarg1998/ros2swarm': 'https://github.com/ROS2swarm/ROS2swarm',  # an unrelated account's copy; the authors' own
    'https://github.com/WHBSmith/Edinburgh_VPR': '',      # OpenSceneVLAD: the authors' dataset, no code
    'https://github.com/JAParedes/ulogPX4QuadcopterAnimation': '',  # PID autotuner: a co-author's flight-log animation tool
    # project pages and PDFs
    'https://github.com/security/advanced-security': 'https://github.com/ASU-APG/Targeted-Physical-Adversarial-Attacks-on-AD',  # GitHub's page footer; the abstract links the org (old URL_FIX)
    'https://github.com/cocodataset/cocoapi': '',         # a tool linked on the project page
    'https://github.com/TecharoHQ/anubis': '',
    'https://github.com/bencentra/centrarium': '',       # the project page's Jekyll theme (step 4c)            # the website's bot-protection page, not the paper's
    'https://github.com/shi-jian/mitsuba-shapenet': '',   # CLA-NeRF: a rendering tool on the project page
    'https://github.com/MichaelFYang/far_planner': 'https://github.com/HongbiaoZ/autonomous_exploration_development_environment',  # the PDF's other repository is the paper's subject
    'https://github.com/tier4/AutowareArchitecturePropo': 'https://github.com/tier4/AutowareArchitectureProposal.proj',  # name cut by the PDF
    'https://github.com/ctyeong/Riseholme-2021': '',      # a dataset
    'https://github.com/ZJU-FAST-Lab/VID-Dataset': '',    # a dataset
    'https://gitlab.com/cristianafar/deformable-object-dataset': '',  # a dataset
}

# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (../../../ICRA/2022/curation.py URL_FIX)
import runpy as _r, os as _o
URL_REVIEW.update({k: v for k, v in _r.run_path(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '../../../ICRA/2022/curation.py'))['URL_FIX'].items()
                   if v.count('/') >= 4})

# Picked by hand from the PDF candidates (review.html). Not picked: tools and datasets the authors used
# (GVINS-Dataset, Cheetah-Software, cassie-mujoco-sim, PX4, CrowdNav, mrs_uav_system, habitat_sim2real,
# HPLFlowNet, DLoopDetector, rosbag2, MiDaS, curl, Trajectron++, mj_envs) and the OGMD and two-wheeler datasets.
PICK = {
    '10.1109/ICRA46639.2022.9811966': 'https://github.com/armlabstanford/DenseTact',
    '10.1109/ICRA46639.2022.9811896': 'https://github.com/Cafolkes/koopman-learning-and-control',
    '10.1109/ICRA46639.2022.9812111': 'https://github.com/ignc-research/arena-sim-to-real',        # 'We made the code publicly available under'
    '10.1109/ICRA46639.2022.9811797': 'https://github.com/ignc-research/all-in-one-DRL-planner',
    '10.1109/ICRA46639.2022.9811776': 'https://github.com/StanfordASL/PSU-TF',                     # 'Code online at'
    '10.1109/ICRA46639.2022.9811820': 'https://gitlab.com/altairLab/tissue_retraction',            # 'we publicly share the framework at'
    '10.1109/ICRA46639.2022.9811919': 'https://github.com/nasa/astrobee',                          # the localizer is part of it (as the old workflow)
    '10.1109/ICRA46639.2022.9811941': 'https://github.com/danneengelson/urbanroadsweeper',
    '10.1109/ICRA46639.2022.9812278': 'https://gitlab.com/VGab/ros-wsg-50',
    '10.1109/ICRA46639.2022.9811914': 'https://github.com/YounghwaJung/upsample',                  # gone
    '10.1109/ICRA46639.2022.9811944': 'https://github.com/matteosaveriano/ilvs',
    '10.1109/ICRA46639.2022.9811775': 'https://github.com/jacqu/betalink',                         # 'The source code of the modified firmware'
    '10.1109/ICRA46639.2022.9812355': 'https://github.com/matthewberg/LongRangeLTLTasks',
    '10.1109/ICRA46639.2022.9812265': 'https://github.com/RAISE-Lab/roboethics',                   # the competition's code; gone
    '10.1109/ICRA46639.2022.9812206': 'https://github.com/Nader-Merai/cspace3d_subtree_overlap',   # and cspace5d_subtree_overlap
}


# The old workflow's hand-made lists for this folder (../../../ICRA/2022/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2022/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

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
    'https://github.com/prisma-lab/legged-nonprehensile-manip': 'https://github.com/prisma-lab/legged-nonprehensile-manip',   # README: implementation of this ICRA 2022 paper; prisma-lab, authors' lab
    'https://github.com/JS-RML/Learning-to-Grasp-by-Digging': 'https://github.com/JS-RML/Learning-to-Grasp-by-Digging',   # README cites this ICRA 2022 paper; JS-RML, author Seo's lab; PyTorch code
    'https://github.com/KawaharaLab/OrigamiJumper': 'https://github.com/KawaharaLab/OrigamiJumper',   # Repository for this ICRA 2022 paper (KawaharaLab); Grasshopper design and laser-cut files
})
