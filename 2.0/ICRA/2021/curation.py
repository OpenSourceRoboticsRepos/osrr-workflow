"""ICRA 2021 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2021/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2021/curation.py'))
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
    'https://github.com/NGCLAB/multi-spectral-dataset': '',          # rule 4: dataset only (images, calibration yaml; tools in other repos)
    'https://github.com/tsinghua-rll/fabric-texture-dataset': '',    # rule 4: dataset only (jpg images)
    'https://github.com/petercorke/spatialmath-python': 'https://github.com/petercorke/robotics-toolbox-python',  # the paper's toolbox is footnote 4; spatialmath is a companion package
    'https://github.com/unl-nimbus-lab/Freyja-Simulator': 'https://github.com/unl-nimbus-lab/Freyja',  # footnote 1 names the Freyja pipeline itself; the simulator is footnote 2
    'https://github.com/lilianweng/lil-log': 'https://github.com/YaoYao1995/MEEE',      # a blog; the PDF says "experimental code is publicly available at" MEEE
    'https://github.com/zijianzhang/CARLA': 'https://github.com/zijianzhang/CARLA_INVS',  # '_' lost in the PDF ("CARLA INVS")
    'https://github.com/uos/pluto_robot': 'https://github.com/uos/mesh_navigation',     # "our mesh navigation stack" (footnote 1); pluto_robot is the robot setup
    'https://gitsvn-nt.oru.se/users/sign_in': 'https://gitsvn-nt.oru.se/ammlab-public/in-bilstm',  # login page; the abstract says "Our implementation is available at" in-bilstm
    'https://github.com/Chocobozzz/PeerTube': '',                    # the video host of the project page, not the paper's code
    'https://github.com/adkoessler/mrod': 'https://github.com/adkoessler/mrod_ur_ip_controllers',  # '_' lost in the PDF ("mrod ur ip controllers")
    'https://github.com/NVlabs/scene_collisionnet': 'https://github.com/NVlabs/SceneCollisionNet',  # renamed; description names the paper
    'https://github.com/pit30m/pit30m': '',                          # the Pit30M dataset kit (another work), not this paper's code
    'https://github.com/graspnet/graspnet-baseline': '',             # the CVPR 2020 GraspNet-1Billion baseline, another paper's code
    'https://github.com/MengyaXu/RIEKFbased-active-SLAM': 'https://github.com/MengyaXu/RIEKF-based-active-SLAM',  # '-' lost at a line break
    'https://github.com/rdelgadov/fuzz': 'https://github.com/rdelgadov/fuzz_testing',  # '_' lost in the PDF ("fuzz testing")
    'https://github.com/distillpub/template': '',                    # the project page's web template
    'https://github.com/joaomcm/Optimized-UVDisinfection': 'https://github.com/joaomcm/Optimized-UV-Disinfection',  # '-' lost at a line break
    'https://github.com/Cafolkes/koopman-learning-and': 'https://github.com/Cafolkes/koopman_learning_and_control',  # cut at a line break; canonical name
})
PICK.update({
    '10.1109/ICRA48506.2021.9561637': 'https://github.com/intelligent-control-lab/Auto_Vehicle_Simulator',  # "The source code is available at" (arXiv; hyperlink gives the full name)
    '10.1109/ICRA48506.2021.9561902': 'https://github.com/ZJU-FAST-Lab/ego-planner-swarm',  # authors' lab, footnote with the system's code (arXiv)
    '10.1109/ICRA48506.2021.9561727': 'https://github.com/joelbn/LLE-Sim',  # "The full model repository ... published ... at" (IEEE PDF)
    '10.1109/ICRA48506.2021.9561820': 'https://github.com/vita-epfl/monoloco',  # "Our code is available online" (arXiv footnote 1)
    '10.1109/ICRA48506.2021.9561106': 'https://github.com/leihui6/ACP-3Detection',  # "The dataset and the tool we used" (IEEE PDF); code folders, description names the paper; Gltina redirects here
    '10.1109/ICRA48506.2021.9561047': 'https://github.com/ethz-asl/multi_scale_search',  # authors' lab, footnote at the method (IEEE PDF)
    '10.1109/ICRA48506.2021.9561730': 'https://github.com/thibnoel/solo-collisions',  # "The code is available at" (IEEE PDF), first author
    '10.1109/ICRA48506.2021.9561268': 'https://github.com/bsadr/oyster-detection',  # "The code is available online at GitHub/bsadr [28]" (arXiv)
    '10.1109/ICRA48506.2021.9561144': 'https://github.com/kchanda2/SUGAR2',  # first author's simulation platform of ARROCH (arXiv footnote 2; README links the ARROCH appendix)
    '10.1109/ICRA48506.2021.9561258': 'https://github.com/coco66/ttenv',  # "See ... for source codes and hyperparameters" (IEEE PDF), first author
    '10.1109/ICRA48506.2021.9561057': 'https://github.com/TempleRAIL/Archeology-Robot-Arm',  # "The source code is available on GitHub at" (IEEE PDF)
    '10.1109/ICRA48506.2021.9561235': 'https://github.com/SysCV/spc2',  # "The codebase is released at" (arXiv)
    '10.1109/ICRA48506.2021.9560863': 'https://github.com/Lance-Zhang/Multi-agent-docking',  # "we implement the SAPOA algorithm ... as an open-source project" (IEEE PDF)
    '10.1109/ICRA48506.2021.9560756': 'https://github.com/vision4robotics/SiamAPN',  # "The tracking code is available at" (arXiv)
    '10.1109/ICRA48506.2021.9561769': 'https://github.com/pvangoor/eqf_vio',  # first author, footnote for the proposed system (arXiv)
    '10.1109/ICRA48506.2021.9561699': 'https://github.com/VisualComputingInstitute/2D_lidar_person_detection',  # "we release our source code" (arXiv footnote 1)
    '10.1109/ICRA48506.2021.9561758': 'https://github.com/robotology/online-detection',  # "The code to reproduce the experiments is publicly available on GitHub" (arXiv footnote 1)
    '10.1109/ICRA48506.2021.9561271': 'https://github.com/chrisjtan/RWS',  # "Results, videos, code, and data are available at" (arXiv)
    '10.1109/ICRA48506.2021.9561320': 'https://github.com/StanfordASL/PBDS.jl',  # the paper's PBDS.jl, "Available at" (arXiv)
    '10.1109/ICRA48506.2021.9561412': 'https://github.com/verlab/2021-icra-grf-swarm',  # authors' lab, repository named after this paper (arXiv footnote 4)
    '10.1109/ICRA48506.2021.9561733': 'https://github.com/husha1993/FWBO',  # "The code and videos are available at" (arXiv), first author
    '10.1109/ICRA48506.2021.9561614': 'https://github.com/bachirelkhadir/PathPlanningSOS.jl',  # first author's planner (arXiv hyperlink, p. 8)
    '10.1109/ICRA48506.2021.9561389': 'https://github.com/robotic-vision-lab/Next-Best-View-Via-Topological-Features',  # authors' lab, reference [29] (arXiv; '-' lost in the text)
    '10.1109/ICRA48506.2021.9561929': 'https://github.com/UMich-CURLY/unified_cvo',  # "An open source GPU implementation available at [32]" (arXiv)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/Yuan-Fangming/ICRA2021-LocalSPED-SoftMP': '',   # Claims code but holds only the paper PDF and a presentation video
    'https://github.com/Shihao-Feng-98/my_robot': '',   # Owner is author Feng but repo holds only the paper PDF and photos, no code or CAD
    'https://github.com/robustrobotics/multi_view_stereonet': 'https://github.com/robustrobotics/multi_view_stereonet',   # README cites this ICRA 2021 paper; robustrobotics, authors' lab
})
