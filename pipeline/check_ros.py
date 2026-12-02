"""Step 6. Check the README of each cloned repo for ROS usage and add columns to the CSV:
  readme_ros   yes         README instructions require ROS to run the code
               optional    ROS interface offered but not required (separate branch/package, optional input)
               data        ROS only used for data: rosbag dataset files or data recording
               no          README does not mention ROS (or only incidentally: acknowledgements, links)
               no_readme   no README at the repo root
  ros_version  ROS1 / ROS2 / ROS1+ROS2 / unknown, from distro names and tools named in the README
  ros_packages number of package.xml files (ROS packages) found in the repo
The keyword match is overridden by curation.ROS_MANUAL (repo folder -> readme_ros) and
curation.ROS_VERSION (repo folder -> ros_version)."""
import re
import pandas as pd
from common import CSV, curation, readme_text, walk_files

# [ \t] rather than \s: 'ROS' at the end of a line followed by a numbered list item is not 'ROS 2'.
ROS = re.compile(r'\bROS[ \t]*[12]?\b|\bros2\b|\bcatkin(?!_pkg)|\bcolcon\b|\bros(launch|run|bag|core|dep)\b|'
                 r'\b(noetic|melodic|kinetic|humble|foxy|galactic|jazzy)\b|/opt/ros/', re.I)
ROS1 = re.compile(r'\bROS[ \t]*1\b|\b(noetic|melodic|kinetic)\b|\bcatkin|\bros(launch|run|core)\b|devel/setup', re.I)
ROS2 = re.compile(r'\bROS[ \t]*2\b|\bros2\b|\b(humble|foxy|galactic|iron|jazzy|rolling)\b|\bcolcon\b|\brclpy\b', re.I)
# Negated mentions, removed before matching: 'without ROS', 'you do not need to install DOPE or ROS',
# 'ROS-free', 'Non-ROS build', 'does not support using **ROS**'.
NEG = re.compile(r'\b(without|w/o|no need (for|of|to)|not[\s*_]+(need|require|depend on|support)\w*)[^.\n]{0,40}?[\s*_`]+ROS\b|'
                 r'\bROS[- ](free|agnostic|independent)\b|\bnon[- ]ROS\b', re.I)
MANUAL = curation('ROS_MANUAL', {})
VERSION = curation('ROS_VERSION', {})

def classify(d):
    t = readme_text(d)
    if t is None:
        return 'no_readme', ''
    t = NEG.sub(' ', t)
    use = MANUAL.get(d, 'yes' if ROS.search(t) else 'no')
    if use == 'no':
        return use, ''
    if d in VERSION:
        return use, VERSION[d]
    v1, v2 = bool(ROS1.search(t)), bool(ROS2.search(t))
    return use, {(True, True): 'ROS1+ROS2', (True, False): 'ROS1', (False, True): 'ROS2'}.get((v1, v2), 'unknown')

def packages(d):
    return sum(rel.rsplit('/', 1)[-1] == 'package.xml' for rel, _ in walk_files(d))

k = pd.read_csv(CSV)
res = k.repo_folder.map(lambda d: classify(d) if isinstance(d, str) else ('', ''))
k['readme_ros'] = res.str[0]
k['ros_version'] = res.str[1]
k['ros_packages'] = k.repo_folder.map(lambda d: packages(d) if isinstance(d, str) else pd.NA).astype('Int64')
k.to_csv(CSV, index=False)
c = k[k.clone_status == 'cloned']
print(pd.crosstab(c.readme_ros, c.ros_version.replace('', '-')))
print(pd.crosstab(c.readme_ros, c.ros_packages > 0, colnames=['has package.xml']))
