"""Hand-reviewed corrections for ICRA 2025, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'MochiSwarm, an open-source testbed', r'we also provide open-source baseline',
    r'to provide an open-source benchmark', r'FlightForge UAV opensource simulator',
    r'ARCap is fully open-source', r'DcTDM\), an opensource method', r'AnyCar is fully open-source',
    r'The open-source project can be found', r'we will open-source our work',
    r'we created an open-source multi-agent soccer', r'SKOOTR .*fully open-source',
    r'proposes an open-source In-Pipe Navigation',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = ['lack of public benchmarks']  # matched on abstract text

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {'https://icrt.de': 'https://icrt.dev', 'https://murpheylab.github.io': 'https://murpheylab.github.io/low-data-nerf/',
       'https://pear.wpi.edu/research/vizfiyt.html': 'https://pear.wpi.edu/research/vizflyt.html'}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/arc-1/rvg': 'https://github.com/arc-l/rvg',  # 'l' read as '1' (found 2026-11-30)
    'https://github.com/tud-amrISVG-MPPI': 'https://github.com/tud-amr/SVG-MPPI',
    'https://github.com/Tom-E-DurhamJDur360BEV': 'https://github.com/Tom-E-Durham/Dur360BEV',
    'https://github.com/guoyangzhaolFisheyeDepth': 'https://github.com/guoyangzhao/FisheyeDepth',
    'https://github.com/ClaireTunlTri-AutoAug': 'https://github.com/ClaireTun/Tri-AutoAug',
    'https://github.com/franciszchenlSurgPLAN-Plus': 'https://github.com/franciszchen/SurgPLAN-Plus',
    'https://github.com/Arena-Rosnav': 'https://github.com/Arena-Rosnav/arena-rosnav',
    'https://github.com/demirarikan/virtual-Iayer-retinal-surgery': 'https://github.com/demirarikan/virtual-layer-retinal-surgery',
    'https://github.com/uzh-rpg/rpgflightning': 'https://github.com/uzh-rpg/rpg_flightning',
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'AutonomousDrivingExaminer__mats-gym': 'dependency',  # Docker to start CARLA
    'NVIDIA-AI-IOT__remembr': 'dependency',               # Docker to start Milvus
    'gist-ailab__QuBER': 'no',                            # only `export AM_I_DOCKER=False`
    'markusgrotz__peract_bimanual': 'planned',            # TODO: "Add docker build file"
    'kmk97__Fast-Loc-NeRF': 'planned',  # "detailed Docker setup will be provided"; no Docker files (reviewed 2026-12-02)
    'APRIL-ZJU__Gaussian-LIC': 'planned',  # "Provide the dockerfile" is a to-do item (reviewed 2026-12-02)
    'pearwpi__VizFlyt': 'planned',  # "Add Docker Image" is a to-do item (the devcontainer belongs to the bundled nerfstudio) (reviewed 2026-12-02)
    'avirupdas55__DroneDiffusion': 'no',  # Docker only mentioned as a place to run the controller (page_code repository, reviewed 2026-12-02)
    'ShaoxiongYao__SafeLeafManip': 'dependency',  # Docker only for the UR5 simulator (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'patrykcieslak__stonefish': 'optional',          # standalone simulator; ROS via separate stonefish_ros package
    'chengine__safer-splat': 'optional',             # ROS 2 nodes in a separate `ros` branch
    'NVIDIA-AI-IOT__remembr': 'optional',            # ROS 2 bags as one possible input
    'tud-amr__SVG-MPPI': 'optional',                 # generic "if your project interacts with ROS"
    'HKUST-Aerial-Robotics__SLABIM': 'data',         # dataset distributed as rosbags
    'ZZY-Zhou__F1Tenth-Steering': 'data',            # dataset distributed as rosbags
    'ailab-hanyang__Radar4VoxMap': 'data',           # rosbags for testing
    'SenseRoboticsLab__DBE-Radar': 'data',           # converts datasets to rosbag input
    'aiot-lab__NeurIT': 'data',                      # ROS workspace only for data collection
    'eather0056__BlueROV_Nav_DRL': 'no',             # acknowledgement only
    'tkkim-robot__online_adaptive_cbf': 'no',        # link to a separate ROS 2 repo
    'hku-mars__M2Mapping': 'optional',  # promised paper: "not relies on ROS"; ROS only for visualization
    'MIT-SPARK__KISS-Matcher': 'optional',  # promised paper: C++/Python library; ROS 2 wrapper in ros/
    'ctu-mrs__flight_forge': 'optional',  # the ROS package is a separate repository (mrs_uav_unreal_simulation); usable without ROS (reviewed 2026-12-02)
    'ai4ce__FusionSense': 'optional',  # ROS 2 only for the real-world data acquisition (reviewed 2026-12-02)
    'avirupdas55__DroneDiffusion': 'optional',  # "ROS is not included as a dependency"; MAVROS only for deployment (page_code repository, reviewed 2026-12-02)
    'Qingyu-Fan__NeuGrasp': 'optional',  # ROS only for RViz visualization (page_code repository, reviewed 2026-12-02)
    'NVlabs__X-Mobility': 'optional',  # ROS 2 only for the deployment demo (page_code repository, reviewed 2026-12-02)
    'hanjun815__HeRCULES_Pointcloud_Toolbox': 'optional',  # ROS message use is in a separate file-player repository (page_code repository, reviewed 2026-12-02)
    'LinusNEP__EnvoDat': 'data',  # dataset distributed as ROS bags (page_code repository, reviewed 2026-12-02)
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'Zongcai23__ICRA2025-OT-Gym': 'ROS1',  # "ROS 1 (ROS 2 not supported)" (page_code repository, reviewed 2026-12-02)
}
