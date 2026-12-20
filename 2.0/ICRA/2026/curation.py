"""ICRA 2026 hand corrections for workflow 2.0."""
# The old workflow's hand-made lists for this folder (../../../ICRA/2026/curation.py), used by the abstract
# filter (step 4b: OPEN_SOURCE_OWN, EXCLUDE_SUBSTR) and the project pages (WEBSITE_FIX).
import runpy as _r2, os as _o2
_OLD = _r2.run_path(_o2.path.join(_o2.path.dirname(_o2.path.abspath(__file__)), '../../../ICRA/2026/curation.py'))
OPEN_SOURCE_OWN = _OLD.get('OPEN_SOURCE_OWN', [])
EXCLUDE_SUBSTR = _OLD.get('EXCLUDE_SUBSTR', [])
WEBSITE_FIX = _OLD.get('WEBSITE_FIX', {})

# Hand review of the automatic picks and PDF candidates (review_sheet.md, 2026-12-18)
# (this folder had no URL_REVIEW/PICK yet, so they are defined here; the pipeline reads them with a default of {})
URL_REVIEW = {
    # A1
    'https://github.com/ziwon-park/ziwon-park': '',              # GitHub search match: a user profile page, no repo
    'https://github.com/dinnno/dinnno': '',                      # GitHub search match: a user profile page, no repo
    'https://github.com/yudai-matsuura/yudai-matsuura': '',      # GitHub search match: a user profile page, no repo
    'https://github.com/Magic-Pony/IMPASTO': '',                 # "an independent local simulation reproduction", not the authors' code
    'https://github.com/slot-vla/slot-vla': '',                  # "Unofficial reimplementation of SlotVLA"
    'https://github.com/iamsalvatore/room': '',                  # the project website only ("does not contain" the code)
    'https://github.com/JEDominguezVidal/human_force_prediction_extended_dataset': '',  # dataset only, no code
    'https://github.com/MarcToussaint/robotic': '',              # the robotics library (rai) the paper uses
    # A2
    'https://github.com/3dv-casia/NeuralPlane': '',              # another paper (NeuralPlane), other authors
    'https://github.com/zql-kk/FlowPolicy': '',                  # another paper (FlowPolicy, AAAI 2025), a baseline
    'https://github.com/TSummersLab/in': 'https://github.com/TSummersLab/gcspy-precedence-specifications',  # name split across columns in the PDF
    'https://github.com/RainyRobo/Adaptor': '',                  # does not exist (not public)
    'https://github.com/MichaelGrupp/evo': '',                   # evaluation tool the paper uses
    'https://github.com/NeilNie/STACK': '',                      # does not exist (not public)
    'https://github.com/ecmpurlsg/Enhancing-Classical-MotionPlanners-Using-RL-with-Safety-Guarantees': 'https://github.com/ecmpurlsg/Enhancing-Classical-Motion-Planners-Using-RL-with-Safety-Guarantees',  # '-' lost at a line break
    'https://github.com/MerlinLaboratory/DynDLO_Learn': 'https://github.com/MerlinLaboratory/DynDLO_Learning_Based_Trajectory_Planning_for_Dynamic_Robotic_Manipulation_of_DLOs',  # name cut at line breaks
    'https://github.com/ManipulationNet/mnet_client': '',        # benchmark framework of others the paper uses
    'https://github.com/denkiwakame/academic-project-template': '',  # the project page's template
    'https://github.com/Simple-Robotics/proxsuite': '',          # a solver library the paper uses
    'https://github.com/LeCAR-Lab/FIRM': '',                     # does not exist (not public)
    'https://github.com/3D-Vision-World/3D-FM-Reshape-SLAM': '', # GitHub search match: a survey/literature list
    'https://github.com/yourname/TranTac': '',                   # placeholder URL on the project page
    'https://github.com/haotian-liu/LLaVA': '',                  # a model the paper uses
    'https://huggingface.co/datasets/bop-benchmark': '',         # a dataset host page, not code
    # 'https://github.com/alextarvo/cosarad': '' removed: rule 1, own code, repository gone ("Our source code is available at", IEEE PDF); not replaced by the author's cossad (ICPR 2026)
    'https://github.com/facebookresearch/fairo': '',             # a platform the paper uses
    'https://github.com/DHKing7/stream-to-act': '',              # does not exist ("will be made publicly accessible upon publication")
    'https://github.com/hitchopen/HOPE': '',                     # GitHub search match: a ping-pong challenge, not this paper's code
    'https://github.com/NKU16y/UCA': 'https://github.com/NKU16y/UCA_SLAM_open',  # "UCA SLAM open": underscores lost in the PDF
    # 'https://github.com/ai4ce/DeepCoFi': '' removed: rule 1, the code link of the project page named in the abstract ("Open-source resources ... are available at"; in the old workflow's CSV), gone or not public
    'https://github.com/QwenLM/Qwen2.5': '',                     # a model the paper uses
    'https://github.com/Tiwari-Pranav/ghost-In-the-Arm': '',     # does not exist; the author's SafeDMPs repo is the project page only
    'https://github.com/QwenLM/Qwen3': 'https://github.com/GoldenZephyr/heracles',  # Qwen3 is used; "Code Release" appendix of the arXiv PDF names heracles first
    'https://huggingface.co/spaces/DEEMOSTECH': '',              # an organisation page, not code
    'https://github.com/Song-Jingyu/DriveCritic': '',            # does not exist (not public)
    'https://github.com/wkentaro/gdown': '',                     # a download tool
}
PICK = {
    '10.1109/ICRA57385.2026.11696578': 'https://github.com/Rin-Li/cdf_mppi',  # "The code and models are publicly available at" (arXiv PDF)
    '10.1109/ICRA57385.2026.11695899': 'https://github.com/Data-Science-in-Mechanical-Engineering/CrazyflieBrushJAX',  # "the model, its parameters and a simulator ... is available under" (arXiv PDF; '-' lost)
    '10.1109/ICRA57385.2026.11697323': 'https://github.com/JH-Research/Re-MAE',  # footnote on the title page (IEEE PDF); placeholder README
    '10.1109/ICRA57385.2026.11696767': 'https://github.com/robotics-upo/mr-radio-localization',  # authors' lab (UPO), footnote in the introduction (arXiv PDF)
}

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

# Hand review of the picks from the old IEEE PDFs (review_old_pdfs/old_pdf_sheet_ICRA.md, 2026-12-19)
URL_REVIEW.update({
    # the PDF's own-code link ("the implementation is available at"); the repository now lives in the lab's
    # organisation, whose README names the paper and its four authors, with DHKing7 as its contributor
    'https://github.com/DHKing7/stream-to-act': 'https://github.com/aveeslab/stream-to-act',
})


# Hand review of the GitHub search's matches (step 10, back since 2026-12-20): papers without a link
# or an arXiv version. A kept match maps to itself (reviewed); '' rejects it.
URL_REVIEW.update({
    'https://github.com/zhaoyiming/SRCF-UAV': 'https://github.com/zhaoyiming/SRCF-UAV',   # README names this ICRA 2026 paper; owner is author Yiming Zhao; dataset plus training/eval code
    'https://github.com/yugao2011/UniUncer': '',   # doubtful, see review_doubtful.md: README says official implementation of this paper and owner GaoY may be first author Yu Gao, but the description says 'unofficial code repo'
    'https://github.com/FORTH-ICS-CVRL-HCCV/Y-MAP-Net': 'https://github.com/FORTH-ICS-CVRL-HCCV/Y-MAP-Net',   # README/description: this ICRA 2026 paper; FORTH CVRL, authors' lab
})
