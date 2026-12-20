# Hand review 2026-12-18: doubtful cases for a decision

Each line: folder, article/DOI, repository, what the reviewer did, and why it is doubtful.

## ICRA 2025
- 11127228 `LannnSun/Suite_IN`: picked instead of the data-only Suite-IN-dataset; the repo is a placeholder (README only).
- 11127382 `ssovukluk/ENFORCpp`: kept; the first author's solver, described in an earlier paper.
- 11127797 `orbit-surgical/orbit-surgical`: kept; the SuFIA-BC page's Code button points there, the repo never mentions SuFIA.
- 11127427 `gitlab.isir.upmc.fr/l2g/qd_grasp`: kept; the lab's tool that made the QDGset dataset, not clearly this paper's code.
- 11127698 `Josais/Pepper-s-maze`: kept; the study's game website.
- 11128064 `loco-3d/crocoddyl`: kept; the abstract says the implementation is "within Crocoddyl".
- QP-benchmarking paper `dfki-ric-underactuated-lab/dfki-quad`: kept (GitHub search); the lab's quadruped repo with solver experiments.
- 11128673 `nasa/astrobee`: picked; the code is in its localization folder.
- Left unpicked: 11128032 `PREDICT-EPFL/holohover`, 11128663 `ctu-vras/robot-rodeo-gym`, 11127801 `itskalvik/SGP-Tools`,
  11128314 `ignaciotb/UWExploration`, 11127986 `spencerfolk/rotorpy` (the authors' platforms, libraries or simulators).

## ICRA 2026
- 11696510 `MarcToussaint/robotic`: rejected as a library; the paper's code may live inside it.
- 11695762 Qwen3 -> `GoldenZephyr/heracles` (of heracles, heracles_agents, MIT-SPARK/Awesome-DCIST-T4).
- 11697066 `alextarvo/cosarad` (does not exist) rejected; `alextarvo/cossad` may be the same method renamed.
- Kept: `ethz-mrl/OKVIS2-X` (FindAnything), `DAIRLab/dair_pll` and `dairlib` (lab-wide), `tkkim-robot/safe_control`,
  `amazon-far/holosoma` (OmniRetarget), `Sashare/aloha_robot_description` (TOCALib), `yuchen-ji/tacumi` (a UMI fork).
- 11696606 (LIMBERO): rejected, nothing to replace it.
- Left unpicked: 11696396 Wesleyan capacitive sleeve repos, 11695911 `less-lab-uva/m4pc`, 11697551 wall-climbing PDF repo.

## RAM
- 2025 MRA.2024.3433109 (GAFRO): `ga-benchmark` -> `gitlab.com/gafro/gafro` (the library; the PDF names a fork `loewt/ga-benchmark`).
- 2025 MRA.2025.3527291: `crazyswarm` -> `utiasDSL/pycffirmware`.
- 2026 MRA.2025.3615262: `mc_rtc` -> `gitlab.tue.nl/robotics-lab-public/glue-application`.
- 2022 MRA.2021.3138384: picked `EricVoll/spot-mr-core` (a perspective article).
- 2019 MRA.2018.2884744: picked `Bardo91/hecatonquiros` (part of the system).
- 2024 MRA.2023.3336470 (Run to the Source): kept `RobInLabUJI/turtlebot3_simulations`, a fork carrying the paper's workflow example.
- 2025 MRA.2024.3487324: kept `ibrahimhroob/lts_filter` (owner not confirmed as an author).
- 2023 MRA.2023.3238213: `ctu-mrs/summer-school-2022` gone; rejected.
- Left unpicked: BARN challenge reports (`Daffan/nav-competition-icra2022`), 2025 MRA.2025.3527283 `Skylark0924/Rofunc`,
  2015 WHARF/HOOD (datasets), 2021 `ethz-asl/waypoint_navigator`.

## IROS 2022-2023
- 2022 9981687 `erwincoumans/tiny-differentiable-simulator`: kept; two authors wrote the library, the paper may only use it.
- 2022 9981075 `plusk01/pointcloud-plane-segmentation`: kept; the author's tool used by the paper.
- 2022 9982082 -> `ros-acceleration/acceleration_firmware_kv260`: only the firmware part of RobotCore.
- 2022 9982119 `gogojjh/cobra` and 9981134 `ethz-mrl/OKVIS2-X`: rejected as the authors' later projects.
- 2023 10341718 `DaRL-LibSignal/PromptGAT`: rejected (another group's paper).
- 2023 10341909 `dami23/WREG` (does not exist): rejected; the author has `WREC_AdaptiveKD`.
- 2023 10341885 `OpenSourceRoboticsRepos/frostlab__actag`: kept, but it is OUR organisation's copy (the original frostlab/actag is gone).
- 2023 10342397 `KehanLong/RAMP` (owner not an author), 10341769 `yaoxt3/panda_metaworld`, 10342076 `mvoelk/ssd_detectors`,
  10341764 `HippoCampusRobotics/camera`: kept, partial or earlier code.
- Left unpicked: 2022 bayesopt4ros, ta11_sensor_tools, splishsplash, intprim, PySocialForce, norlab_icp_mapper (the labs' tools);
  2023 `zhiwuz/sfers`, `jhu-asco/aerial_autonomy`.

## RA-L 2025-2026
- Kept, unsure: 3623014 `jixiedy/ConsistentGS` (README of another paper), 3619749 `YQChen8/SSF-PAN` (2023 contest code, repo from 2026),
  3615030 `DAIRLab/dairlib`, 3701549 `stack-of-tasks/pinocchio`, 3678125 `gbionics/jaxsim` (the authors' libraries),
  3706956 `zhongrenjiexing/staircase_navi`, 3653300 `lequn-F/humanoid_retarget_from_fbx`, 3761676 `zhutianqi2006/cuda_dq_kernel`,
  3707351 and 3643297 both `DRIVEWISE/FBGA`.
- Corrected: 2024.3520920 navigo_ros2 -> `PaoloForte95/navigo` (2026, no description); 3597864 hddc2b -> `secorolab/motion-spec-ral`.
- Picked without "our code" wording: `aau-cns/CaRoSim`, `Stblacq/mesh_planner` (two papers), `robotics-ETF/RPMPLv2`, `leitianjian/sire`,
  `collaborating.tuhh.de/e-1/robotic_needle_insertion`.
- `Liding-Zhang/ompl` (one URL for two papers): rejected, each paper picked its own (ompl_apt, ompl_g3t).
- Left unpicked: 3742279 `laghbani/Adaptive-Multi-Map-Lokalisierung` (README only), 3746864 `leon-sir/ym_skate_sim2real`,
  3592069 `gollertim/lrt_mpicpf` (earlier implementation).

## T-RO 2023-2026
- Kept, unsure: 2023.3286069 and 2025.3588452 `jrl-umi3218/mc_rtc` (the lab framework), 2023.3238911 `arplaboratory/TrajPlanARPL`,
  2023.3299548 `jacqu/teensyshot` (firmware part), 2024.3352969 `callmeray/ManiSkill-ViTac2024`, 2024.3435423 `AlpAydinoglu/coptimal`
  (conference version), 2025.3621418 `ToyotaResearchInstitute/drake-warp`, 2025.3598145 `NPU-RCIR/GPO-Preint` (a related paper's repo),
  2024.3492375 `facebookresearch/digit-design` (hardware files), 2025.3637148 `quimortiz/dynoplan`, 2026.3686184 `OpenDriveLab/AgiBot-World`,
  2026.3677912 `NAIL-HNU/eAP_dataset` (dataset with scripts).
- Corrected: 2023.3235591 SAPIEN -> `angli66/simsense`; 2023.3275384 legged_control -> `leggedrobotics/ocs2`; 2022.3226149 -> `INRoL/inrol_sim_cablewinding`;
  2024.3386370 pinocchio -> `humanoid-path-planner/hpp-fcl`; 2024.3422050 -> `acolotti/equilibria-computation-in-ibvs` (mostly data);
  2025.3544113 -> `abonzini/GPUtil` (inferred).
- Picked: 2022.3224257 `noether/paparazzi` (branch of a fork), 2025.3577030 `DLR-RM/PK-ROKED` (empty), 2026.3710426 `Anonymous-0205/MA-APD` (anonymous account).
- Rejected: 2025.3613467 `hmf21/AerialVL` (dataset only), 2026.3697156 RViMLab repo (not found yet).
- Left unpicked: 2023.3290449 KTBT (Windows executable only), 2023.3309230 KU Leuven GitLab group, 2024.3474851 merlresearch LIP4RobotInverseDynamics.

## RA-L 2023-2024
- Kept, unsure: 2023.3293319 `reso1/LS-MCPP` (a co-author's other paper), 2023.3284379 `DRL-Navigation/img_env`, 2022.3226077 Hilti challenge scripts,
  2024.3418310 `vsislab/RoboTamer4Qmini`, SRL-VIC `jack-sherman01/vla_deploy`, 2024.3397531 `0707yiliu/MPC-Puncture-Robot`.
- Corrected: 2023.3285510 -> `davidpaulius/foon_api`; 2023.3324582 gitlab.lrz.de -> `CommonRoad/commonroad-mpr` and 2023.3248372 gitlab.umich.edu -> UM-iRaL
  GitHub (original hosts gone); 2023.3334682 ROSPlan -> `aosbgu/AOS-WebAPI`; 2024.3381482 -> `Daniella1/urdf_files_dataset`.
- Picked: 2024.3433749 `LASER-Robotics/px4_firmware` (the lab's PX4 fork).
- Rejected: 2024.3445633 `maximeadjigble/grasplocomo` (earlier method), 2024.3404749 Sission (does not exist).
- Left unpicked: 2023.3313052 `ADVRHumanoids/world_generator`, 2023.3268586 `intelligent-control-lab/CCHP`, 2024.3471455 rpiRobotics motion program,
  2024.3426374 crazyswarm2_unity_sim, 2024.3385693 vod-devkit, 2024.3469829 `AjSat/spatial_V2`.

## RA-L 2016-2021
- Kept, unsure (the labs' frameworks or tools): 2017 `bitbucket.org/leggedrobotics/rai`, `lis-epfl/MAVRIC_Library`, `ori-drs/pronto`;
  2019 `DLR-RM/RAFCON`; 2020 `jrl-umi3218/mc_rtc`, `huangjiancong1/gym_baxter`, `gidobot/VisPose`, `avkudr/visa-model-ctr`,
  `RoboticExplorationLab/TrajectoryOptimization.jl`; 2021 `koide3/glim` (later framework), `junyang224/ROBI_Toolkit`,
  `epfl-lasa/crowdbot-evaluation-tools`, `WPI-AIM/ambf`, `weigao95/kPAM` (kPAM 1.0 for the 2.0 paper), `sollynoay/Sonar-simulator-blender`,
  `petercorke/robotics-toolbox-python` (NEO lives in it).
- Corrected: 2017 -> `sikang/DecompUtil`; 2019 security/advanced-security -> `ethz-asl/voxblox-plusplus` (INFERRED, the PDF does not name it);
  2019 fcgqcnn -> `BerkeleyAutomation/gqcnn`; 2020 -> `sollynoay/ACMarker`, `Huizerd/evolutionary`, gitlab -> github `wanweiwei07/wrs`;
  2021 Groot -> `hsp-iit/behavior-stack-example`, FreeCAD-library -> `martcram/hrc_pomdp`.
- Rejected: 2017 `raulmur/ORB_SLAM2` (the visual-inertial version never released); 2019 `bitbucket.org/tsandy/confusion` and
  `bitbucket.org/pchorak/contact_models` (OWN code, repositories gone; confusion still has a local clone); 2020 modquad-simulator, rospix3,
  DRL-VLN (gone); 2021 `nrkumar93/insat` (own code, does not exist).
- Picked: 2018 `mancinimassimiliano/caffe` (a Caffe fork), `gitlab.com/Simox/simox-cgal`, `saeedghsh/Map-Alignment-Nonrigid-Optimization-2D`,
  `lounick/lwga` (assumed); 2020 `cyb1212/SM-RAL` (zip); 2021 `ApolloAuto/apollo` (a whole platform), `gestom/mbzirc_husky`, `KITrobotics/rll_sdk`.
- Left unpicked: 2017 `bitbucket.org/ramlab/ral_2016` and 2019 `gitlab.idiap.ch/rli/pbdlib-python` and 2021 medication_reminder (gone);
  2018 `uzh-rpg/rpg_quadrotor_control`; 2019 `anilparsi/ParameterizedMPC`; 2021 `uwgraphics/lynx`, `smhadisadati/TMTDyn`.

## IROS 2015-2021
- Kept, unsure: 2015.7354138 `whoenig/crazyflie_ros` (the author's driver), 2016.7759634 `alberto-rota/Active-Constraints-...` (a later student
  implementation), 2017.8206237 `git-afsantos/haros` (the authors' tool), 2018.8593707 `asymingt/deepdive`, 2018.8593899 `LCAS/online_learning`
  (README of the 2017 predecessor), 2019.8968096 `ct2034/miriam`, 2019.8968035 `cogsys-tuebingen/muse_mcl_2d`, 2021.9636759 `AMR-/JackalCrowdEnv` (no README).
- Corrected: 2016.7759298 spqrnao2015 (gone) -> `francescoriccio/r_coordination_ros` (GUESS from the author's account).
- Picked: 2015.7353450 `ipa-josh/cob_environment_perception` (fork, unconfirmed), 2015.7354195 `at-wat/trajectory_tracker` (a component),
  2016.7759561 `BCLab-UNM/MPFA-ARGoS` (created after the paper; the PDF cites iAnt-ARGoS), 2018.8593858 `ScazLab/human_robot_collaboration`,
  2018.8594133 `cairo-robotics/cairo-lfd` (chosen from the organisation's list), 2018.8593510 `microsoft/Frigatebird` (a parameter file),
  2021.9636795 `ApolloAuto/apollo` ("released in Apollo 6.0").
- Rejected: 2018.8594495 `3dperceptionlab/therobotrix` (dataset), 2019.8968093 MC2ARCdataset_evaluate, 2021.9636485 `tzanis-anevlavis/cis2m` (earlier paper).
- Left unpicked: 2016.7759682 `wavelab/mcptam`, 2017 TemporalYolo and LSTS/neptus, 2019 lowcostrobot_mcf (README only), srrg2_orazio, 2020.9340883 crocoddyl.

## IROS 2024-2026
- 2024.10801471 SOS-SLAM (not found) -> `annika-thomas/SOS-Match-ROS`; 2024.10802369 Fraunhofer GitLab contact_mpc (existence unknown, timed out);
  2024.10801359 `ootts/EasyHeC` (earlier version's repo); picked 2024.10802365 `open-rmf/rmf_reservation`, 2024.10802583 `cloudgripper/cloudgripper-push-1k`.
- Rejected 2024: `AIRLab-POLIMI/CFEAR4` (not found), `gitlab.com/tum-mirmi-handgroup/opengrasp-lite` (not found, maybe private).
- 2025: kept `jmwang0117/HE-Drive` for ComDrive (earlier title?), `castacks/tartanairpy`, `tud-airlab/mppi-isaac`; corrected `Arena-Rosnav/arena-rosnav`,
  ForzaETH/notavailableyet -> `ForzaETH/multiopponent-pspliner` (by name); picked `haoxinnihao/LiDAR_camera_calibration` (placeholder),
  IIT GitLab yoga-teacher-llm (inferred).
- 2026: kept `tsagkas/pvrobo` (earlier title), `prabinrath/primitive_actions`, `bhattner143/mesh_gat_dataset_generation`, `intelligent-control-lab/spark`,
  `itskalvik/sgp-tools`; corrected prophand -> `CMUxilinzhang/prophand-demo`; rejected `imishani/srmp-docs` (docs only).
- Left unpicked: 2024 social_force_window_planner, ML4KP, DCM-RSSI; 2025 PairwiseExpressionAnnotator, grvc tools.

## RA-L 2022 and T-RO 2015-2022
- Repositories gone: TRO 2021.3050328 `bitbucket.org/FangBai/cycleBasedPGO` KEPT (local clone exists); RA-L 2022.3153705
  `bitbucket.org/fafz/stein_particle_filter` REJECTED; RA-L 2022 Stein ICP: kept `Runepx4/stein-icp` (someone else's copy of the gone original).
- Corrected: TRO 2019.2943061 OUTLR -> `FWen/emc`; TRO 2021.3094157 -> `britsknguyen/airsim_pathplanner` (dataset tooling); TRO 2021.3100156 gtsam fork
  -> `mbrossar/SE2-3-`; RA-L 2022.3147332 osrf/subt -> `tpet/rpz_planning` (or `tpet/naex`).
- Picked: TRO 2019.2914350 `bip-team/humoto-module-wpg03-collaboration`, TRO 2016.2623338 `stephane-caron/tro-2016` (reference list only);
  RA-L 2022 `AXINLETTER/FTTG` (a script), `quintus0505/Lappland-Data-Collection`, WOLF `wolf_lib/wolf`, `nhoyh/hysteresis_compensation_ROS`.
- Kept: RA-L 2022 `nlepora/digitac-design`, `SoutheastWind/BPI-SoftHand` (CAD only, open hardware), `jpl-x/x`, `malintha/multi_uav_simulator`.
- Rejected: RA-L 2022 `leggedrobotics/rsl_heap` (URDF and docs), `vsislab/RoboTamer4Qmini`, `petercorke/robotics-toolbox-python`.
- Left unpicked: TRO 2020.3043690 (a branch of `noether/paparazzi`; the same kind was PICKED for TRO 2022.3224257), RA-L 2022 FWUAV, AdaptLPS (README only), UWslam (dataset).

## ICRA 2015-2016, 2018-2021 (review of 2026-12-19, with the four rules)
- Kept, unsure: 2016.7487210 `uzh-rpg/rpg_blender_omni_camera` (a released Blender patch that renders the data);
  2018.8462891 and 2019.8793493 `tensorflow/models` (code in one research/ folder of the monorepo); 2018.8461063
  `SkoltechRobotics/pcl` (the authors' PCL fork, branch anderson); 2019.8793590 `pauloabelha/enzymes` (PhD repo, code in IROS2018/);
  2019.8794240 `BCLab-UNM/CPFA-ROS` (DDSA-ROS also named); 2020.9196948 `gd-goblin/NTU_DB_Data_Loader` (loader for a public dataset);
  2020.9197185 `cxy1997/Transferable-Active-Grasping` (placeholder README); 2021.9561476 `jbehley/point_labeler` (maybe the earlier work's tool);
  2021.9560906 `jpreher/cassie_documentation` (hyperlink only); 2021.9560921 `ShiqiuGong/ICRA2021` (dataset plus algorithm archives).
- Picked, unsure: 2018.8461077 `gtrll/gpslam` (gpmp2 also released); 2016.7487297 `AIS-Bonn/vismotcoord` (PDF: AISBonn, organisation renamed);
  2021.9561144 `kchanda2/SUGAR2` (the author's simulation platform); 2021.9561106 `leihui6/ACP-3Detection` ("the dataset and the tool").
- Rule 1 (gone, own code, only the paper's sentence as evidence): 2016.7487286 dense_new, 2016.7487382 utc-caltech, 2016.7487399
  multi-class-gpc, 2018.8462870 / 8460817 / 8460936 (watson-intu/self, brettlopez/snap, trajectory-optimized-active-search),
  2019.8793914 vguizilini/cvpp, 2019.8794237 CAOR-MINESParisTech/lwoi, 2019 EgorLakomkin/icra_2019_speech, 2020 vflorence/RSLOS,
  2020.9196781 Zheyu-Zhuang/ur5_joint_calib_toolkit.
- Rejected, unsure: 2015.7139527 `jbohg/render_kinect` (an author's range simulator); 2018.8460585 `Georacer/last` ("our own" simulator,
  used for data); 2019.8794293 `xinleipan/py_TORCS` (the author's training simulator); 2019.8793959 `bitbucket.org/opticalpcf/`
  (own hardware/software, account page only); 2021.9561409 `graspnet/graspnet-baseline` (the page names only the CVPR 2020 code).
- Left unpicked: 2016 Rhoban/IKWalk, srl-freiburg/pedsim_ros, robotology/idyntree; 2018 neemoh/ATAR, asilx/openease_robot_interface,
  wavelab/pelican_dataset; 2021 jacqu/teensyshot.
- HTML pages (2026-12-19): 2015 `RobotLocomotion/drake` kept (rule 2: "code included within the Drake toolbox").

## Old IEEE PDFs scanned on 2026-12-19 (review_old_pdfs/, ICRA and RAM)

- ICRA 2024, 10.1109/ICRA57147.2024.10611216 (GIRA): `gira3d/gira3d-docs` rejected as documentation only; the PDF names only the organisation github.com/gira3d; the docs repo names the exact title and links the component repositories. Could be kept.
- ICRA 2019, 10.1109/ICRA.2019.8793959: `bitbucket.org/opticalpcf/` is the authors' account (hardware and software sources), no repository named. Rejected.
- ICRA 2025, 10.1109/ICRA55743.2025.11128019 (PUGS): the project page's code link `gitlab.com/apl-ocean-engineering/raven/manipulation` is private or gone; rejected (rule 1 would keep it if it was ever public).
- ICRA 2017, 10.1109/ICRA.2017.7989462: the paper says its algorithms are in HPP (humanoid-path-planner.github.io/hpp-doc), no single repository; left unpicked.
- ICRA 2018, 10.1109/ICRA.2018.8460585: `Georacer/last` (the authors' simulator, used only to make data) rejected under rule 2.

## Old IEEE PDFs scanned on 2026-12-19 (RA-L)

- RA-L 2019, 10.1109/LRA.2019.2900523: reference [28] `Shantnu12345/Plugin` (first author's Gazebo command plugin, gone), not the method itself; not picked.
- RA-L 2019, 10.1109/LRA.2019.2927940: "implementation is available in the CASMS Haptics Repository" bitbucket.org/account/user/casms/projects/HAP, a project page; no repository named; rejected.
- RA-L 2020, 10.1109/LRA.2020.3010460: `Aerial-Robotics-Laboratory/TiltDrone` (gone) holds "detailed diagrams"; rejected on 12-18; rules 1+4 might keep it.
- RA-L 2024, 10.1109/LRA.2024.3404749: "Our program code can be accessed" but the Sission URL does not exist (neither spelling); the author has a repository with another title; not picked.
- RA-L 2021 10.1109/LRA.2021.3066956 and RA-L 2025 10.1109/LRA.2025.3526562: promised code whose repository does not exist; rejected.

## Old IEEE PDFs scanned on 2026-12-19 (IROS and T-RO)

- IROS 2023, 10.1109/IROS55552.2023.10341831: `JanghyeonKimKR/IROS2023` kept under rule 1 (account gone, "Our source code and data set can be found at").
- IROS 2025, 10.1109/IROS60139.2025.11247491: `rainingcater/DynamicFastFly` promised, never found; rejected.
- IROS 2025, 10.1109/IROS60139.2025.11246014: `Cao-DUT/MVSC` named for the dataset; placeholder "code is coming soon"; rejected.
- IROS 2020, 10.1109/IROS45743.2020.9340693: `dexrob/fast_texture_recognition` README says dataset only, code cannot be released; rejected.
- T-RO 2026, 10.1109/TRO.2026.3677912: `NAIL-HNU/eAP_dataset` holds README, assets and visualisation scripts; rejected (rule 4).
- T-RO 2025, 10.1109/TRO.2025.3542954: `jlaserna/CliReg-Matcher` (gone) named for the dataset; rejected (rule 4).
- IROS 2018, 10.1109/IROS.2018.8593587 (XBotCloud): XBotCore is the authors' framework but the paper does not say its code is there; no link (rule 2).

## GitHub search matches left out as doubtful (2026-12-20)

Step 10 is back: papers with no link and no arXiv version were searched on GitHub and every match was checked by hand.
These matches were left out (mapped to '' in URL_REVIEW); decide whether to keep them.

- ICRA/2016, 10.1109/ICRA.2016.7487270: https://github.com/DAIRLab/dairlib — Posa lab's large dairlib library has a DIRCON reimplementation citing this paper, 'under construction'; README says the paper's examples are in mposa/drake branch hybrid-merge
- ICRA/2017, 10.1109/ICRA.2017.7989022: https://github.com/MARSLab-UMN/MARS-VINS — README cites this paper, authors' lab MARSLab, but it is a binary release (prebuilt libs + example), no estimator source
- ICRA/2024, 10.1109/ICRA57147.2024.10610037: https://github.com/NaivPhys4RP/naivphys4rp — NaivPhys4RP system repo (first author's project org) lists this paper among several publications; main cited paper is Humanoids 2022
- ICRA/2026, 10.1109/ICRA57385.2026.11696998: https://github.com/yugao2011/UniUncer — README says official implementation of this paper and owner GaoY may be first author Yu Gao, but the description says 'unofficial code repo'
- IROS/2015, 10.1109/IROS.2015.7353971: https://github.com/OntoBREP/ontobrep — README cites this paper and org is authors' (OntoBREP), but holds only OWL ontology files, no code
- IROS/2016, 10.1109/IROS.2016.7759345: https://github.com/robotology/event-driven — Authors' event-driven library lists this paper among many references; main citation is the Frontiers 2018 library paper
- IROS/2017, 10.1109/IROS.2017.8206226: https://github.com/robotology/event-driven — Authors' event-driven library lists this paper among many references; main citation is the Frontiers 2018 library paper
- RAL/2020, 10.1109/LRA.2020.3005375: https://github.com/sollynoay/Sonar-simulator-blender — Authors' sonar simulator cites ACMarker among several papers, but it is a simulation tool, not the marker system itself.
- RAL/2021, 10.1109/LRA.2021.3058911: https://github.com/sollynoay/Sonar-simulator-blender — Authors' sonar simulator cites this paper among several, but it is the simulator, not the elevation estimation method.
- RAL/2023, 10.1109/LRA.2023.3284379: https://github.com/DRL-Navigation/img_env — Generic navigation simulator from the DRL-Navigation org that never names this paper; may be its environment but not its method code.
- RAL/2026, 10.1109/LRA.2026.3701549: https://github.com/stack-of-tasks/pinocchio — Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.
- TRO/2025, 10.1109/TRO.2024.3502515: https://github.com/stack-of-tasks/pinocchio — Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.
- TRO/2026, 10.1109/TRO.2026.3651683: https://github.com/stack-of-tasks/pinocchio — Pinocchio library lists this paper among many implemented algorithm papers, but its main paper is the Pinocchio software paper.

Papers whose matched repository's README links an arXiv version of the paper (missed by the title lookup; recorded
in arxiv_matches.csv so the arXiv step reads them instead of the search): RA-L 2018 grasp_multiObject_multiGrasp, RA-L 2020
UFOMap, RA-L 2022 ros2_tracing, RA-L 2024 MotionPerceiver, IROS 2025 AnyBipe, ICRA 2017 SegMatch, IROS 2026 MoRE,
RA-L 2026 VertiFormer, ICRA 2026 UniUncer.

- RAM 2023, 10.1109/MRA.2023.3238213 (RAS Summer School report, ctu-mrs/summer-school-2022): the user decided on 2026-12-20 to give it no link (RAM 2023 stays at zero papers with code; LTVS and InstancesIBAD are data only).
