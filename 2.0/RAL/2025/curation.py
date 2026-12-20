"""RAL 2025 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../RAL/2025/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../RAL/2025/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})
URL_REVIEW = {}
PICK = {}
# Abstract URLs garbled in the IEEE metadata, corrected in the old workflow (URL_FIX); only repository URLs
URL_REVIEW.update({k: v for k, v in _OLD.get('URL_FIX', {}).items() if v.count('/') >= 4})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
URL_REVIEW.update({
    # A1
    'https://github.com/wachunga/omega': '',                          # an issue tracker, not the OMEGA hopping robot
    'https://github.com/TarsCloud/Tars': '',                          # an RPC framework, not the TARS tactile paper
    'https://github.com/jzbjyb/FLARE': '',                            # an NLP retrieval paper of the same name
    'https://github.com/Afrin-mte/Provox-V2': '',                     # an undergraduate thesis re-implementing ProVox, not the authors
    'https://github.com/GuCJ-Acc/LLIO-Dataset': '',                   # dataset only
    'https://github.com/junwoonlee/self-tio-dataset': '',             # dataset only
    'https://github.com/Hilti-Research/construction-robot-stationing-datasets': '',  # datasets (with data-loading examples), not the framework
    'https://bitbucket.org/icubdataset/inverse-dynamic-dataset': '',  # dataset only (two CSV files)
    # A2
    'https://github.com/rcywongaa/topologically': 'https://github.com/rcywongaa/topologically_distinct_guesses',  # '_' lost in the PDF
    'https://github.com/LCAS/GAIA': '',                               # not found, no other repository in the lab's list
    # 'https://github.com/zhy-12/POL-VIO': '' removed: rule 1, own code, repository gone ("The programs with datasets are available at", IEEE PDF)
    'https://github.com/labstreaminglayer/App-LabRecorder': '',       # a tool the paper uses
    'https://github.com/jchengai/pluto': '',                          # PLUTO, another group's planner (baseline)
    'https://github.com/comp-rob2b/hddc2b': 'https://github.com/secorolab/motion-spec-ral',  # hddc2b is a library they use; motion-spec-ral is the paper's code
    'https://github.com/ValerioBelcamino/JAIST': 'https://github.com/ValerioBelcamino/JAIST_Cylinder',  # name cut at a space in the PDF
    'https://github.com/Liding-Zhang/ompl': '',                       # two papers (APT*, G3T*) with different repositories: see PICK
    'https://github.com/franzesegiovanni/franka_buttons': '',         # a ROS utility the paper uses
    'https://github.com/PRBonn/semanticspatio-temporal-mapping': 'https://github.com/PRBonn/semantic-spatio-temporal-mapping',  # '-' lost
    'https://github.com/CrisYaoMF/Force-Estimation-forSoft-Tissue': '',  # the PDF says it is the dataset; repo has only README and LICENSE
    'https://github.com/Woodenonez/DyObAv': 'https://github.com/Woodenonez/DyObAv_MPCnEBM_Warehouse',  # name cut at a space
    'https://github.com/dspangpang/pb': 'https://github.com/dspangpang/pb_nbv',  # '_' lost
    # 'https://github.com/PRBonn/RaI-SLAM': '' removed: rule 1, own code, repository gone ("We open-source our code ... at", IEEE PDF)
    'https://gitlab.kuleuven.be/detry-lab/public': 'https://gitlab.kuleuven.be/detry-lab/public/arepo',  # group page; repo path from the PDF
    'https://github.com/NAIL-HNU/evttc_dataset': '',                  # not found; NAIL-HNU/EvTTC is the dataset's web page
    'https://github.com/PKU-MARL/HARL': '',                           # another group's library (baseline)
    'https://github.com/VISTEC-IST-ROBOTICS-PUBLIC/Adaptiveneural-control-for-adaptive-soft-robots': 'https://github.com/VISTEC-IST-ROBOTICS-PUBLIC/Adaptive-neural-control-for-adaptive-soft-robots',  # '-' lost
    'https://github.com/yshry/libSGM': 'https://github.com/yshry/libSGM_lidar',  # '_lidar' cut off in the PDF
    'https://github.com/wmjlincy/BDD100kValNight-dataset': '',        # corrected labels of a dataset only
    'https://github.com/tudelft/neuromorphic': 'https://github.com/tudelft/neuromorphic_att_est_and_control',  # name cut at spaces
    'http://github.com/mlzxy/arp': 'https://github.com/mlzxy/arp',     # http -> https
    'https://github.com/yuan-12138/Gaze': 'https://github.com/yuan-12138/Gaze_RUSS',  # name cut at a space
    'https://github.com/Kinovarobotics/ros2_kortex': '',              # the robot vendor's ROS driver
    'https://github.com/rap-lab-org/public': 'https://github.com/rap-lab-org/public_refuelastar',  # name cut at a space
    'https://github.com/stevengj/nlopt': '',                          # an optimisation library the paper uses
    # 'https://github.com/HonggangWangHIT/EarlyMotion-Recognition': '' removed: rule 1, own code, repository gone ("Codes, datasets, and results:", IEEE PDF)
    # 'https://github.com/CORE-RoboticsLab/SchedHGNN': '' removed: rule 1, own code, repository gone ("please refer to our code at", IEEE PDF)
    'https://github.com/microsoft/airsim': '',                        # a simulator the paper uses
    # 'https://github.com/PaoloForte95/navigo_ros2': 'https://github.com/PaoloForte95/navigo' removed: rule 3, navigo is a guess from the author's account; rule 1, the paper's own repository ("Users can ... implement custom selection plugins[2]", IEEE PDF) is kept though gone
    # 'https://github.com/jrl-umi3218/mc_rtc': '' removed: rule 2, "We have integrated the proposed method into our multi-robot whole-body QP open framework, mc_rtc" (IEEE PDF)
    'https://github.com/Qu199/limb_position': '',                     # not found ("would be available after publication"; rule 1 not applied: only promised)
    'https://github.com/jixiedy/ConsistentGS': '',                    # rule 3: found by the GitHub search, not named by the paper; its README is another paper (Depth-Consistent 3DGS)
    'https://github.com/YQChen8/SSF-PAN': '',                         # rule 3: found by the GitHub search, not named by the paper; its README is a contest's, not the paper's title
    # 'https://gitlab.inria.fr/xipeng/tcpp': '' removed: rule 1, own code, repository gone ("Our implementation is publicly available at", IEEE PDF)
})
PICK.update({
    '10.1109/LRA.2025.3598616': 'https://github.com/Liding-Zhang/ompl_apt',   # APT* in OMPL ("ompl apt.git" in the PDF)
    '10.1109/LRA.2025.3562369': 'https://github.com/Liding-Zhang/ompl_g3t',   # G3T* in OMPL ("ompl g3t.git" in the PDF)
    '10.1109/LRA.2025.3625499': 'https://github.com/ytazz/dymp_mpc',          # "The code is publicly available on github"; author's account
    '10.1109/LRA.2025.3627118': 'https://github.com/herolab-uga/SPACE-MAP',   # authors' lab; the paper's framework
    '10.1109/LRA.2025.3608655': 'https://collaborating.tuhh.de/e-1/robotic_needle_insertion',  # authors' institute GitLab; the paper's system
    '10.1109/LRA.2025.3615032': 'https://github.com/aaaaaaaann/LRSAC',        # "implementation code will be made publicly available at"
    '10.1109/LRA.2025.3592048': 'https://github.com/wondmgezahu/RAMP',        # first author's repository of the method
    '10.1109/LRA.2025.3594987': 'https://github.com/Vese91/DD-Robot-DMPs',    # "Link to source code"
    '10.1109/LRA.2025.3579623': 'https://github.com/StructuresComp/Peristaltic_Actuator',  # authors' lab (Jawed)
    '10.1109/LRA.2025.3580318': 'https://github.com/thethaibinh/MIDI',        # "The implementation source code is accessible at"
    '10.1109/LRA.2025.3580317': 'https://github.com/kokieto/ZeroShotDenoiser',  # "The implementation ... publicly available at"
    '10.1109/LRA.2025.3583601': 'https://github.com/CPrem95/ALL_UWB_SLAM',    # first author's repository of the system
    '10.1109/LRA.2025.3570948': 'https://github.com/abhigoudar/spi_acte',     # first author's repository ("spi acte" in the PDF)
    '10.1109/LRA.2025.3575332': 'https://github.com/tudelft/inertiaEstimation',  # "Data and analysis code"
    '10.1109/LRA.2025.3560862': 'https://github.com/mhagenow01/REALM_algorithm',  # first author's repository ("REALM algorithm")
    '10.1109/LRA.2025.3560883': 'https://github.com/Stblacq/mesh_planner',    # first author's planner setup ("mesh planner")
    '10.1109/LRA.2025.3566585': 'https://github.com/3951384218/er-maml',      # "we refer to the released source code at"
    '10.1109/LRA.2025.3548496': 'https://github.com/epfl-lasa/air_hockey',    # "The code for all the above is publicly available" ('-' lost)
    '10.1109/LRA.2025.3550833': 'https://github.com/Maithili/TAACO',          # "The code for TAACo is available at"
    '10.1109/LRA.2025.3555940': 'https://github.com/amendb/HeterogeneousTrashCleanup',  # "the code is available on Github"
    '10.1109/LRA.2025.3557235': 'https://github.com/IRVLab/poseiden',         # "Code and complementary documents are available at"
    '10.1109/LRA.2025.3557751': 'https://github.com/YUJ0E/MARVEL',            # "The source code is available at"
    '10.1109/LRA.2025.3540380': 'https://github.com/schahzy/OpenAUV',         # the robot's design files, released by the authors
    '10.1109/LRA.2025.3540531': 'https://github.com/KubriksCodeTN/DPS',       # "we provide both a sequential and parallel implementation"
    '10.1109/LRA.2025.3540633': 'https://github.com/uwgraphics/IKLink',       # "Open-sourced code" (branch anytime)
    '10.1109/LRA.2025.3526448': 'https://github.com/Yuanzizizi/CCADRL',       # "The code is released at"
    '10.1109/LRA.2025.3534682': 'https://github.com/marmotlab/HeteroMRTA',    # "Full code is available on"
    '10.1109/LRA.2025.3539092': 'https://github.com/Vanvitelli-Robotics/uclv_qs_pushing_matlab',  # authors' lab; "details in the repo"
    '10.1109/LRA.2024.3518071': 'https://github.com/tobiaslo/MMVL',           # "Code available at"
    '10.1109/LRA.2024.3520922': 'https://github.com/JS-RML/Direct-Drive-Gripper-with-Swivel-Fingertips',  # authors' lab; the gripper's hardware project
    '10.1109/LRA.2024.3522756': 'https://github.com/epfl-lasa/PUCL_learning_constraint',  # "All codes are available at" ("PUCL learning constraint")
    '10.1109/LRA.2024.3505782': 'https://github.com/minwons/SGVI',           # "The source code is available on GitHub"
    '10.1109/LRA.2025.3555886': 'https://github.com/aau-cns/CaRoSim',        # authors' lab: cable robot simulation and control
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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_RAL.md, 2026-12-19)
URL_REVIEW.update({
    'https://github.com/ZJU-FAST-Lab/FACT-CoordinateInitialization': 'https://github.com/ZJU-FAST-Lab/FACT-Coordinate-Initialization',   # '-' lost at a line break in the PDF
})
PICK.update({
    '10.1109/LRA.2025.3573628': 'https://github.com/rvp-group/mad-ba',   # MAD-BA's code (IEEE PDF fn 1), the authors' lab (Grisetti)
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/WangZX-SEU/TIPS': '',   # README and figures only; no code released.
    'https://github.com/umass-hrsl/adjustable-compliance-footwear': 'https://github.com/umass-hrsl/adjustable-compliance-footwear',   # Hardware design files (CAD, STL, PCB, Arduino) for this paper by the authors' lab.
    'https://github.com/KehanDing/IPAS_RAL': '',   # Supplementary documentation PDF only; no code or design files.
    'https://github.com/CLASS-Lab/Aqua-Splat': 'https://github.com/CLASS-Lab/Aqua-Splat',   # Implementation of Aqua-Splat with the exact title; authors' lab.
    'https://github.com/andreeatulbure/llm-handover': '',   # Project page only (index.html linking paper PDF and a Drive file); no code.
    'https://github.com/BottleXu/advanced_evph': '',   # README and figures only; no code released.
    'https://github.com/huashu996/Onion-LO': 'https://github.com/huashu996/Onion-LO',   # Onion-LO code; README cites this RA-L paper.
    'https://github.com/Zhu-YQ/DB-SMF-UWB': 'https://github.com/Zhu-YQ/DB-SMF-UWB',   # Code; README gives exact title and IEEE link.
    'https://github.com/robomt/supplementary': '',   # Only analysis plots; promised configs, scripts and data not uploaded.
    'https://github.com/openswarm-eu/robotic-fabrics': 'https://github.com/openswarm-eu/robotic-fabrics',   # Kilobot controllers for this paper; README cites it; authors' project org.
    'https://github.com/DotBots/alvarado24automatic': 'https://github.com/DotBots/alvarado24automatic',   # Code for this paper (title and authors in README).
    'https://github.com/Multiplanet-Robot/Waliner-Lightweight-and-Resilient-Plugin-Mapping-Method-With-Wall-Features': '',   # README with author list and citation only; no code.
    'https://github.com/anthonytec2/EV-TTC': 'https://github.com/anthonytec2/EV-TTC',   # EV-TTC code; README links this paper; first author.
    'https://github.com/CupcakeCalibou/PLACE-LIO': 'https://github.com/CupcakeCalibou/PLACE-LIO',   # PLACE-LIO code; README cites this paper (DOI); authors.
    'https://github.com/ZikangYuan/voxel_svio': 'https://github.com/ZikangYuan/voxel_svio',   # Voxel-SVIO code; README names the RA-L paper.
    'https://github.com/mmkeskar/Vehicle-Substructures-Detection': 'https://github.com/mmkeskar/Vehicle-Substructures-Detection',   # Implementation of this paper by first author M. Keskar.
    'https://github.com/ami-iit/paper_sathuluri_2024_ral_sso-dt': 'https://github.com/ami-iit/paper_sathuluri_2024_ral_sso-dt',   # ami-iit paper repository with the exact title; code and logs.
    'https://github.com/Zhouxy-Debugging-Den/HeR-DRL': 'https://github.com/Zhouxy-Debugging-Den/HeR-DRL',   # Code for HeR-DRL (near-exact title) by first author.
    'https://github.com/NeSC-IV/DEFORM': 'https://github.com/NeSC-IV/DEFORM',   # DEFORM code; README cites this RA-L paper.
    'https://github.com/PANFEI-CHENG/RID-Net': 'https://github.com/PANFEI-CHENG/RID-Net',   # RID-Net code (model/RID_Net.py) by first author P. Cheng; README is minimal but name and owner match.
    'https://github.com/PRBonn/SfmOcc': 'https://github.com/PRBonn/SfmOcc',   # Implementation of this paper (PRBonn, exact title).
    'https://github.com/changukim-inrol/modulation_ral24': '',   # README with dataset link only; no code.
    'https://github.com/DUTRobot/CLID-SLAM': 'https://github.com/DUTRobot/CLID-SLAM',   # CLID-SLAM code with exact title [RA-L'25].
    'https://github.com/YanYuan98/KirinArm-Design': 'https://github.com/YanYuan98/KirinArm-Design',   # Supplementary CAD and IK code of this paper (named in description).
    'https://github.com/jisehua/Degenerate-Detection': 'https://github.com/jisehua/Degenerate-Detection',   # Degeneracy detection code by S. Ji; README asks to cite both the ICRA 2024 paper and this P2d-DO paper.
    'https://github.com/martin-bayon/CAD2SLAM': 'https://github.com/martin-bayon/CAD2SLAM',   # Implementation associated with this paper (cited with DOI link).
    'https://github.com/Weixin-Ma/tripletloc': 'https://github.com/Weixin-Ma/tripletloc',   # TripletLoc code; README cites this paper.
    'https://github.com/Meta-Sonic/metasonic': '',   # Unrelated C++ audio/UI framework (Meta-Sonic, 2022), no README mentioning the paper.
    'https://github.com/fdcl-gwu/gym-rotor-modularRL': 'https://github.com/fdcl-gwu/gym-rotor-modularRL',   # Official implementation (description gives exact title).
})
