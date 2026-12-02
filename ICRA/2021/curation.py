"""Hand-reviewed corrections for ICRA 2021, read by the shared scripts in ../../pipeline/."""

# Sentences declaring the paper's own system open-source (regexes), added to the evidence.
OPEN_SOURCE_OWN = [
    r'we release our planning framework as open-source ros-packages', r'We describe HARMONI, a multi-modal, open-source tool',
    r'The complete pipeline, built entirely using commercially available components, is made open-source',
    r'We will release an open-source package of this method', r'powerful open-source toolset for ongoing robotics education',
    r'available under the MIT public open source license', r'we introduce and open-source droidlet',
]

# Substrings of matched sentences that do not release the paper's code.
EXCLUDE_SUBSTR = [
    'a HueCode made from an ArUco marker and a QR code',               # QR code, not source code
    'do not all provide reproducible, openly available implementations', # other methods' code
    'typically obtained via mainstream robot simulator software',      # simulator software
    'Our implementation runs at +300Hz on large public datasets',      # runtime, not a release
    'by running the same mapping software against data',               # 'software' + 'public roads'
    'capable of real-time implementation',                             # control implementation
    'termed depth code', 'update the depth code',                      # 'depth code' is a latent vector
    'these software tools focus primarily on computational geometry',  # other people's design software
    'few (if any) efficient solutions are readily available',          # motivation, not a release
    'off-the-shelf components and standard navigation software',       # commercial software
    'multi-robot hardware implementations',                            # hardware experiments
    'we deliver an optimized online implementation',                   # 'provide' an evaluation; the release sentence is future tense
]

# Typo'd (PDF extraction) or moved project-website URL -> corrected URL.
WEBSITE_FIX = {
}

# Garbled repository URL -> corrected URL (verified with git ls-remote).
URL_FIX = {
    'https://github.com/zhaobinglei/REGNet': 'https://github.com/zhaobinglei/REGNet_for_3D_Grasping',  # 'REGNet for 3D Grasping' split by spaces
    'https://github.com/jbehley/point_labeler': '',  # SemanticKITTI page: the labelling tool used for the dataset, not the benchmark's code
}

# Repo folder -> readme_docker, from a manual review of every README line mentioning Docker.
DOCKER_MANUAL = {
    'ipab-slmc__sparse_ddp': 'no',  # the only Docker line is an HTML comment in the README
}

# Repo folder -> readme_ros, from a manual review of every README matching ROS.
ROS_MANUAL = {
    'ammlab-public__in-bilstm': 'no',  # ROS only in a to-do item
    'JunhaAgu__AutoL2LCalib': 'no',  # only the MATLAB version is in the repo; the ROS data parser is a to-do
    'NVlabs__DOPE-Uncertainty': 'no',  # "you do not need to install DOPE or ROS"
    'unmannedlab__RELLIS-3D': 'data',  # dataset released as ROS bags
    'yanyan-li__PlanarSLAM': 'no',  # only a link to ros-perception/perception_pcl
    'mit-acl__clipper': 'no',  # only a Python 2 note mentioning ROS Noetic
    'brian-h-wang__pseudolidar-tree-detection': 'data',  # reads rosbag data from ZED/RealSense
    'Owen-Liuyuxuan__visualDet3D': 'no',  # promised paper: only a link to an external cookbook for using it in ROS
    'VisualComputingInstitute__2D_lidar_person_detection': 'optional',  # Python package with an example ROS node
}

# Repo folder -> ros_version, where the version was wrongly inferred from ordinary words or to-do items.
ROS_VERSION = {
    'ZJU-FAST-Lab__VID-Fusion': 'ROS1',  # promised paper: tested only on ROS Kinetic
    'VisualComputingInstitute__2D_lidar_person_detection': 'ROS1',  # catkin node; the ROS 2 port is someone else's repository
}
