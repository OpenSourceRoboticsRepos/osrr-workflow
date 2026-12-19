# Review sheet: IROS/2016

## A1. Automatic picks that clearly match the paper (17): skim

- DOI 10.1109/IROS.2016.7758087 | Probabilistic multi-class segmentation for the Amazon Picking Challenge | https://gitlab.tubit.tu-berlin.de/rbo-lab/rbo-apc-object-segmentation [ieee_pdf] | README: AUTHOR ============ Rico Jonschkowski (rico.j@gmx.de) Accompanying paper ------------ Jonschkowski, Rico, Clem
- DOI 10.1109/IROS.2016.7759042 | Development of a low-cost ultra-tiny line laser range sensor | https://github.com/cretaceous-creature/jsk_laser [ieee_pdf] | README: The Jsk laser ros package... #Two node to be launched... two topics: Raw data and distance data. for my detail
- DOI 10.1109/IROS.2016.7759060 | M2DP: A novel 3D point cloud descriptor and its application in loop closure detection | https://github.com/LiHeUA/M2DP [github_search] | README: This set of m-files demonstrates how the M2DP algorithm works in principle. M2DP takes one point cloud as inpu
- DOI 10.1109/IROS.2016.7759114 | High precision grasp pose detection in dense clutter | https://github.com/atenpas/gpd [arxiv_pdf] | README: # Grasp Pose Detection (GPD) * [Author's website](http://www.ccs.neu.edu/home/atp/) * [License](https://github
- DOI 10.1109/IROS.2016.7759245 | Log-space harmonic function path planning | https://github.com/kylewray/epic [github_search] | README: # epic Robotic path planning using CUDA-optimized potential fields (harmonic function) in log-space. This libr
- DOI 10.1109/IROS.2016.7759297 | Dynamic multi-target coverage with robotic cameras | https://github.com/USC-ACTLab/coverage_scenes [ieee_pdf] | README: # coverage_benchmark This repository contains a set of 16 static and 16 dynamic test scenes for dynamic multi-
- DOI 10.1109/IROS.2016.7759345 | Event-driven ball detection and gaze fixation in clutter | https://github.com/robotology/event-driven [github_search] | README: | Read the [Documentation](https://github.com/robotology/event-driven/blob/main/documentation/README.md) | Dow
- DOI 10.1109/IROS.2016.7759347 | Automatic configuration of ROS applications for near-optimal performance | https://github.com/ipab-rad/perf_ros [ieee_pdf] | README: # Automatic Configuration of ROS Applications for Near-Optimal Performance This tool is a work-in-progress tha
- DOI 10.1109/IROS.2016.7759465 | CASPR: A comprehensive cable-robot analysis and simulation platform for the research of ca | https://github.com/darwinlau/CASPR [github_search] | README: # CASPR # The *Cable-robot Analysis and Simulation Platform for Research (CASPR)* is an open-source software p
- DOI 10.1109/IROS.2016.7759547 | BI2RRT*: An efficient sampling-based path planning framework for task-constrained mobile m | https://github.com/burgetf/mobile_manipulation_planning [ieee_pdf] | README: # ROS Packages for Task Constrained Mobile Manipulation Planning This repository primarily contains an efficie
- DOI 10.1109/IROS.2016.7759584 | Modular active curiosity-driven discovery of tool use | https://github.com/ymollard/APEX [github_search] | README: # Intrinsically Motivated Goal Exploration Processes with Automatic Curriculum Learning by Sébastien Forestier
- DOI 10.1109/IROS.2016.7759601 | Recoverable recommended keypoint-aware visual tracking using coupled-layer appearance mode | https://github.com/DUANRAN036/IROS_code_demo [ieee_pdf] | README: # IROS_code_demo the benchmark test code for IROS2016 paper: Recoverable Recommended Keypoint-aware Visual Tra
- DOI 10.1109/IROS.2016.7759618 | Geometrically consistent plane extraction for dense indoor 3D maps segmentation | https://github.com/MarkusEich/cpf_segmentation [github_search] | README: # cpf_segmentation C++ library for unsupervised segmentation of 3D points via Constrained Plane Fitting. To co
- DOI 10.1109/IROS.2016.7759634 | A dynamic non-energy-storing guidance constraint with motion redirection for robot-assiste | https://github.com/alberto-rota/Active-Constraints-in-robot-assisted-minimally-invasive-surgery [github_search] | README: # Active Constraints in Robot-assisted minimally invasive Surgery Implementation of a virtual fixture with mot
- DOI 10.1109/IROS.2016.7759660 | OpenSwarm: An event-driven embedded operating system for miniature robots | https://github.com/OpenSwarm/OpenSwarm [github_search] | README:  OpenSwarm is an embedded operating system developed during an (PhD) research project at the University of She
- DOI 10.1109/IROS.2016.7759672 | Map2DFusion: Real-time incremental UAV image mosaicing based on monocular SLAM | https://github.com/zdzhaoyong/Map2DFusion [github_search] | README: # Map2DFusion ------------------------------------------------------------------------------ ## Brief Introduc
- DOI 10.1109/IROS.2016.7759783 | A reactive stepping algorithm based on preview controller with observer for biped robots | https://github.com/OliverUrbann/ReactiveStepping [ieee_pdf] | README: To run the examples: - Start Matlab with the Control System Toolbox or Octave. - Make sure the directory conta

## A2. Automatic picks to check (16)

- DOI 10.1109/IROS.2016.7759050 | Fast range image-based segmentation of sparse 3D laser scans for online operation
  authors: I. Bogoslavskyi; C. Stachniss
  pick: https://github.com/PRBonn/depth_clustering [github_search; exists; cloned]
  context: 
  other candidates: 
  README: # Depth Clustering # [![Build Status][travis-img]][travis-link] [![Coverage Status][coveralls-img]][coveralls-link] This is a fast and robust algorithm to segment point clouds taken with Velodyne sensor into objects. It works with all available Velodyne sensors, i.e. 16, 32 and 64 beam ones. Check o

- DOI 10.1109/IROS.2016.7759054 | Omni-directional person tracking on a flying robot using occlusion-robust ultra-wideband signals
  authors: B. Hepp; T. Nägeli; O. Hilliges
  pick: https://github.com/bennihepp/uwb_tracker_ros [ieee_pdf; exists; cloned]
  context: ith N units. Performing symmetric twoway ranging results in an overall measurement rate of R/N , 1 An open-source implementation of our system is available at https://github.com/bennihepp/uwb_tracker_ros. 190 Authorized licensed use limited to: Univ jaume I. D
  other candidates: https://github.com/bennihepp/uwb_tracker_ros
  README: # UWB multi-range tracking A ROS package for tracking using _ultra-wideband_ (UWB) radios. The target needs one UWB tag and is localized by a tracker with multiple UWB radios (i.e. a robot). The package is made up of three nodes: - _uwb_serial_: Reads binary messages from a serial port. The correspo

- DOI 10.1109/IROS.2016.7759083 | HPP: A new software for constrained motion planning
  authors: J. Mirabel; S. Tonneau; P. Fernbach; A. -K. Seppälä; M. Campana; N. Mansard; F. Lamiraux
  pick: https://github.com/stack-of-tasks/pinocchio [ieee_pdf_website; exists; cloned]
  context: 
  other candidates: 
  README:  --> **Pinocchio** is open-source software actively developed by the [Willow](https://www.di.ens.fr/willow/) team at [Inria](https://www.inria.fr/en) in the lovely city of Paris. **Pinocchio** instantiates state-of-the-art Rigid Body Algorithms for poly-articulated systems, building upon and revisit

- DOI 10.1109/IROS.2016.7759116 | A reservoir computing approach for learning forward dynamics of industrial manipulators
  authors: A. S. Polydoros; L. Nalpantidis
  pick: https://bitbucket.org/athapoly/datasets [ieee_pdf; exists; cloned]
  context: dimensions. At the final step we iteratively apply Bayesian Linear Regression for inferring the weights 1 Our recorded datasets are made publicly available at https://bitbucket.org/athapoly/datasets/ 613 Authorized licensed use limited to: Univ jaume I. Dow
  other candidates: https://bitbucket.org/athapoly/datasets
  README: %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%% %%%%%%%%%%%%%%%%%%%%% Datasets of robot dynamics %%%%%%%%%%%%%%%%%%%%%%%%%% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%% ForwardDynamics: -- KukaDirectDynamics 10 trajectories from Kuka LWR iow

- DOI 10.1109/IROS.2016.7759230 | Ballistic motion planning
  authors: M. Campana; J. -P. Laumond
  pick: https://github.com/coal-library/coal [ieee_pdf_website; exists; cloned]
  context: 
  other candidates: 
  README: # Coal — An extension of the Flexible Collision Library [FCL](https://github.com/flexible-collision-library/fcl) was forked in 2015, creating a new project called HPP-FCL. Since then, a large part of the code has been rewritten or removed (unused and untested code), and new features have been introd

- DOI 10.1109/IROS.2016.7759280 | Performance level profiles: A formal language for describing the expected performance of functional modules
  authors: R. I. Brafman; M. Bar-Sinai; M. Ashkenazi
  pick: https://github.com/PLPbgu/PLP-repo [ieee_pdf; exists; cloned]
  context: nitoring, for statistics gathering, and for planning. We briefly describe the first three. The code-generation software as well as code samples can be found at https://github.com/PLPbgu/PLP-repo. The code generator is written in Java and outputs a ROS pac
  other candidates: https://github.com/PLPbgu/PLP-repo
  README: # Welcome to the PLP-repo ## Video Example The following is a link to a video demonstrating the steps in our methodology for Plug&Play planning. In addition, the video presents an execution example of a service robot project, using our methodology: https://drive.google.com/file/d/0B8OEQJ-dGujlR3E5eF

- DOI 10.1109/IROS.2016.7759298 | Multi-robot search for a moving target: Integrating world modeling, task assignment and context
  authors: F. Riccio; E. Borzi; G. Gemignani; D. Nardi
  pick: https://github.com/SPQRTeam/spqrnao2015 [ieee_pdf; not_found; not_found]
  context: among all the local 1 https://github.com/francescoriccio/RCoordination 2 The coordination system can be found integrated in the soccer specific framework at https://github.com/SPQRTeam/spqrnao2015 3 The Game controller is an external electronic referee us
  other candidates: https://github.com/SPQRTeam/spqrnao2015 https://github.com/francescoriccio/RCoordination
  README: 

- DOI 10.1109/IROS.2016.7759434 | Robotic playing for hierarchical complex skill learning
  authors: S. Hangl; E. Ugur; S. Szedmak; J. Piater
  pick: https://github.com/shangl/iros2016 [arxiv_pdf; exists; cloned]
  context: entation of the book. Success rate statistics for the implemented 2 https://iis.uibk.ac.at/public/shangl/iros2016/iros.mpg 3 https://github.com/shangl/kukadu 4 https://github.com/shangl/iros2016 (a) (b) (c) (d) (e) Fig. 5. Robot setting (Fig. 5(a)
  other candidates: https://github.com/shangl/iros2016 https://github.com/shangl/kukadu
  README: (no README)

- DOI 10.1109/IROS.2016.7759454 | Co-diagnosing configuration failures in co-robotic systems
  authors: A. Taylor; S. Elbaum; C. Detweiler
  pick: https://github.com/aktaylor08/thresholdanalysis [ieee_pdf; exists; cloned]
  context: n of this analysis for ROS is available online at https://github.com/aktaylor08/thresholdanalysis. 2 The runtime implementation in Python is also available at https://github.com/aktaylor08/thresholdanalysis. B. Static Analysis for Identifying Threshold Predica
  other candidates: https://github.com/aktaylor08/thresholdanalysis
  README: (no README)

- DOI 10.1109/IROS.2016.7759501 | Large-scale 3D scene reconstruction with Hilbert Maps
  authors: V. Guizilini; F. Ramos
  pick: https://bitbucket.org/vguizilini/cvpp [ieee_pdf; not_found; not_found]
  context: f 3D scene reconstruction, on the simulated dataset. 3 All coding and plotting for this paper was done using CVPP, a homegrown C++ library freely available in https://bitbucket.org/vguizilini/cvpp. A demo of LARD-HM is included in this library. Method Orig
  other candidates: https://bitbucket.org/vguizilini/cvpp
  README: 

- DOI 10.1109/IROS.2016.7759552 | A new trajectory generation framework in robotic table tennis
  authors: O. Koç; G. Maeda; J. Peters
  pick: https://github.com/RobotLearning/traj-gen-and-tracking [ieee_pdf; exists; cloned]
  context: , setting a VHP in front of the robot would result in very high accelerations, whereas 2 Code for our simulation platform is available in our git repository: https://github.com/RobotLearning/traj-gen-and-tracking.git TABLE I: Results comparing TT-OPT and VHP-m
  other candidates: https://github.com/RobotLearning/traj-gen-and-tracking
  README: ======== INSTRUCTIONS ======== Video containing example trajectories can be found in video/ex_trajectories.mp4 To run a simulation containing solo trials with a ballgun, please do the following: 1. Run tableTennisPractice.m 2. OPT structure includes the following flags: DRAW - draw simulation of tab

- DOI 10.1109/IROS.2016.7759621 | Calibration and correction of vignetting effects with an application to 3D mapping
  authors: S. V. Alexandrov; J. Prankl; M. Zillich; M. Vincze
  pick: https://github.com/taketwo/radical [github_search; exists; cloned]
  context: 
  other candidates: 
  README: [ ](https://travis-ci.org/taketwo/radical) [ ](https://ci.appveyor.com/project/taketwo/radical) [ ](https://gitter.im/taketwo/radical?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge) [ ](https://github.com/taketwo/radical/blob/master/LICENSE.md) Consumer-grade color cameras suffer from signi

- DOI 10.1109/IROS.2016.7759661 | A framework for quality assessment of ROS repositories
  authors: A. Santos; A. Cunha; N. Macedo; C. Lourenço
  pick: https://github.com/git-afsantos/haros [ieee_pdf; exists; cloned]
  context: h coding standards, but also more advanced analysis techniques). The best way of achieving (ii) is by allowing the integration of 2 http://www.sonarqube.org/ 3 https://github.com/git-afsantos/haros third-party analysis tools, encapsulated as HAROS plug-ins
  other candidates: https://github.com/git-afsantos/haros
  README: [ ](https://zenodo.org/badge/latestdoi/27440980) HAROS is a framework for quality assurance of ROS-based code, mostly based on **static analysis** - which consists on *extracting information* from the source code *without executing it* (and, sometimes, even without compiling it). Its main goal is th

- DOI 10.1109/IROS.2016.7759679 | Visual localization and loop closing using decision trees and binary features
  authors: D. Schlegel; G. Grisetti
  pick: https://github.com/schdomin/bst [ieee_pdf; exists; cloned]
  context: ernoon by a skilled programmer. We provide a very compact open source implementation of our approach to foster the reproducibility of the results, available at https://github.com/schdomin/bst. Figure 1 shows the result of our approach when used to dete
  other candidates: https://github.com/schdomin/bst
  README: # HBST: Hamming Binary Search Tree Header-only library ## moved to: https://gitlab.com/srrg-software/srrg_hbst 

- DOI 10.1109/IROS.2016.7759745 | Optimal robot selection by gaze direction in multi-human multi-robot interaction
  authors: L. Zhang; R. Vaughan
  pick: https://github.com/chiliepfl/attention-tracker [ieee_pdf; not_found; not_found]
  context: ture system. 1 ROS face recognition Package, Author: Pouyan Ziafati, Access on: http://wiki.ros.org/face recognition 2 Attention Tracker, CHILI Lab, Access on: https://github.com/chiliepfl/attention-tracker Fig. 4: Robot platform and Vicon motion capture syste
  other candidates: https://github.com/chiliepfl/attention-tracker https://github.com/saebyn/munkres-cpp
  README: 

- DOI 10.1109/IROS.2016.7759804 | Humanoid manipulation planning using backward-forward search
  authors: M. X. Grey; C. R. Garrett; C. K. Liu; A. D. Ames; A. L. Thomaz
  pick: https://github.com/dartsim/dart [ieee_pdf_website; exists; cloned]
  context: 
  other candidates: 
  README: # DART DART (Dynamic Animation and Robotics Toolkit) is an open-source C++17 library, with Python bindings (dartpy), for the kinematics, dynamics, and contact simulation of articulated rigid and soft bodies in robotics and computer animation. It represents articulated systems in generalized coordina

## B. Papers without a link whose PDFs name candidates

- DOI 10.1109/IROS.2016.7759043 | Precise and efficient model-based vehicle tracking method using Rao-Blackwellized and scaling series particle 
  authors: M. He; E. Takeuchi; Y. Ninomiya; S. Kato
  * https://github.com/CPFL/Autoware [IEEE, score 0]: ng, the tracking result of either the RBPF with the R-PNUM=2048 or the RBSSPF with the R-PNUM=64 is significantly more stable than that with smaller R-PNUM. 2 https://github.com/CPFL/Autoware/ 3 https://drive.google.com/

- DOI 10.1109/IROS.2016.7759101 | Automatic force-compliant robotic ultrasound screening of abdominal aortic aneurysms
  authors: S. Virga; O. Zettinig; M. Esposito; K. Pfister; B. Frisch; T. Neff; N. Navab; C. Hennerspe
  * https://github.com/SalvoVirga/iiwa_stack [IEEE, score 2]: ined the desired force with an average error of 0.17±0.24 N, and that a steady acquisition of the (almost incompressible) aorta is possible while breathing. 1 https://github.com/SalvoVirga/iiwa_stack 2 http://www.ros.org

- DOI 10.1109/IROS.2016.7759388 | Stereo vision-based localization for hexapod walking robots operating in rough terrains
  authors: T. Fischer; T. Pire; P. Čížek; P. De Cristóforis; J. Faigl
  * https://github.com/lrse/sptam [IEEE, score 0]: model assumes the motion transitions are sufficiently smooth which is mostly satisfied for wheeled robots, while not for hexapod crawlers operating in rough 1 https://github.com/lrse/sptam 2493 Authorized licensed use li

- DOI 10.1109/IROS.2016.7759428 | A deep-network solution towards model-less obstacle avoidance
  authors: L. Tai; S. Li; M. Liu
  * https://github.com/libcnn/libcnn [IEEE, score 0]: community: • A novel CNN library named libcnn was recently proposed. It emphasizes real-time capability and robotic related applications. It can be obtained at https://github.com/libcnn/libcnn • The data-set with RGB-D i

- DOI 10.1109/IROS.2016.7759535 | Robust constraint-based control of robot manipulators: An application to a visual aided grasping task
  authors: A. M. Zanchettin; P. Rocco
  * https://qdot.github.io/libnifalcon [IEEE, score ]: project page

- DOI 10.1109/IROS.2016.7759549 | Particle filter framework for 6D seam tracking under large external forces using 2D laser sensors
  authors: F. B. Carlson; M. Karlsson; A. Robertsson; R. Johansson
  * https://github.com/baggepinnen/PFSeamTracking.jl [IEEE, score 0]: screen shot of one dimension in the filter state is shown as a function of time. 1 w = z − 2z i i i+1 + zi+2 is a discrete second order differentiation of z. 2 https://github.com/baggepinnen/PFSeamTracking.jl/ 3732 Autho

- DOI 10.1109/IROS.2016.7759560 | Kilogrid: A modular virtualization environment for the Kilobot robot
  authors: A. Antoun; G. Valentini; E. Hocquard; B. Wiandt; V. Trianni; M. Dorigo
  * https://github.com/acornejo/kilolib [IEEE, score 0]: ate an RGB color to each cell. The LEDs have a resolution of 8 bits for each RGB component, which allows to control the color and the intensity of the light. 1 https://github.com/acornejo/kilolib. 3810 Authorized license

- DOI 10.1109/IROS.2016.7759561 | The MPFA: A multiple-place foraging algorithm for biologically-inspired robot swarms
  authors: Q. Lu; J. P. Hecker; M. E. Moses
  * https://github.com/BCLab-UNM/iAnt-ARGoS [IEEE, score 0]: positive trend in the number of resources with the log2 of the number of nests in all three distributions (p = 0.02, p = 0.017, and p = 0.023, respectively). 1 https://github.com/BCLab-UNM/iAnt-ARGoS/tree/ lukey_developm

- DOI 10.1109/IROS.2016.7759652 | A distributed deterministic spiral search algorithm for swarms
  authors: G. M. Fricke; J. P. Hecker; A. D. Griego; L. T. Tran; M. E. Moses
  * https://github.com/BCLab-UNM/DDSA-ARGoS [IEEE, score 5]: −1 or approximately 1 rad s−1 . Robots move 8 cm towards their goal locations between reorientations. ‡ The software used in this work is available on GitHub: github.com/BCLab-UNM/DDSA-ARGoS/release/0.2-beta github.com/B
  * https://github.com/BCLab-UNM/CPFA-ARGoS [IEEE, score 5]: towards their goal locations between reorientations. ‡ The software used in this work is available on GitHub: github.com/BCLab-UNM/DDSA-ARGoS/release/0.2-beta github.com/BCLab-UNM/CPFA-ARGoS/release/0.1-beta v ∼ N (0, σ 

- DOI 10.1109/IROS.2016.7759682 | Calibration of a dynamic camera cluster for multi-camera visual SLAM
  authors: A. Das; S. L. Waslander
  * https://github.com/wavelab/mcptam [IEEE, score 2]: which can be attributed to noise or error in the fiducial to camera transforms which could be present from observing 1 The MCPTAM code is available on GitHub: https://github.com/wavelab/mcptam Fig. 5. Parameter uncertain

- DOI 10.1109/IROS.2016.7759694 | Whole-body motion planning for humanoid robots with heuristic search
  authors: A. Athar; A. M. Zafar; R. Asif; A. A. Khan; F. Islam; Yasar; O. Hasan
  * https://github.com/bcohen/pr2 [IEEE, score 0]: t Carnegie Mellon University for fruitful discussions and helpful advice. 1 This technique has been used to create a fast collision checker for the PR-2 robot: https://github.com/bcohen/pr2 collision checker

- DOI 10.1109/IROS.2016.7759720 | Object identification from few examples by improving the invariance of a Deep Convolutional Neural Network
  authors: G. Pasquale; C. Ciliberto; L. Rosasco; L. Natale
  * https://robotology.github.io/iCubWorld [IEEE, score ]: project page

- DOI 10.1109/IROS.2016.7759827 | Gust disturbance alleviation with Incremental Nonlinear Dynamic Inversion
  authors: E. J. J. Smeur; G. C. H. E. de Croon; Q. Chu
  * https://github.com/EwoudSmeur/paparazzi [IEEE, score 2]: p INDI experiment, Figure 5 shows the acceleration of the MAV in the North and East directions respectively. The acceleration signal shown is filtered on the 1 https://github.com/EwoudSmeur/paparazzi/tree/IROS2016 experi

- DOI 10.1109/IROS.2016.7759842 | Managing environment models in multi-robot teams
  authors: P. Koch; S. Lacroix
  * https://github.com/pierriko/atlaas [IEEE, score 1]: environment dynamics... These points are crucial in the design of the modeling and localization algorithms, and have driven nearly three decades of research 1 https://github.com/pierriko/atlaas 5722 Authorized licensed u
  * https://github.com/pierriko/gladys [IEEE, score 0]: . the trees along the top-left bottom-right diagonal, that were duplicated in the DTM before the loop-closure and trajectory optimization has been enforced. 3 https://github.com/pierriko/gladys 5726 Authorized licensed u

