# ICRA 2025: system requirements summary

Source: `ICRA_2025_system_requirements.csv` (222 repositories), plus a count of source files by extension in each clone to find its main language.

| | Repos |
|---|---|
| Listed | 222 |
| Clone failed | 11 |
| No code (README or website only, "coming soon") | 19 |
| **Repos with code (the base for all percentages below)** | **192** |

## Main findings

- **Language:** Python is the main language in **159 repos (83%)**. C++ is the main language in 22 (11%) and a significant part of the code in 30 (16%), mostly SLAM, state estimation, planning and ROS nodes. A handful use C, C#, JavaScript, Rust, Julia or MATLAB.
- **Operating system:** **103 repos (54%) don't state one.** Where an OS is given, it is almost always Linux: Ubuntu in 56 repos and generic "Linux" in 29. Ubuntu versions:
  - **20.04: 30 repos.** This is the most frequent.
  - 22.04: 13
  - 18.04: 3
  - 24.04: 3
  - 16.04: 2
  - 14.04: 1

  Windows is supported or required in 6 repos, macOS in 2, and Jetson/JetPack in 1.
- **Python version:** 152 repos state one. The most common are **3.8 (48 repos)** and **3.10 (41)**, followed by 3.9 (21), 3.7 (9), 3.11 (8), 3.6 (5) and 3.12 (1).
- **Deep learning:** **PyTorch appears in 145 repos (76%).** By version: 2.x in 62, 1.x in 41, and no version in 40. TensorFlow appears in 14 repos and JAX in 7.
- **GPU / CUDA:**
  - **GPU required: 115 repos (60%).** CUDA is pinned in 113 repos: **11.x in 58** and 12.x in 32 (17 give no version).
  - GPU optional (CPU fallback): 8 repos (4%).
  - No GPU mentioned: 69 repos (36%). However, 31 of those use PyTorch, so in practice a GPU is likely needed for training.
  - VRAM is stated in only 13 repos, ranging from 2 to 40 GB. Several need 24 GB or more for training.
- **ROS:** used by **43 repos (22%)**.
  - **ROS 1 is more common than ROS 2:** 28 repos use ROS 1, 13 use ROS 2, and 2 support both.
  - By distro: **Noetic in 16** repos, Humble in 8, Melodic and Galactic in 2 each, and Kinetic, Foxy, Jazzy and Rolling in 1 each. 16 repos don't name a distro.
- **Simulators:** 64 repos (33%) use one, and no simulator dominates:
  - MuJoCo, Gazebo: 8 each
  - PyBullet, Isaac Gym, CoppeliaSim/RLBench: 7 each
  - Habitat: 5
  - Isaac Sim/Lab: 4
  - Unity, CARLA: 3 each

  Others include iGibson, highway-env, MetaDrive, nuPlan, Stonefish, Simulink and custom simulators.
- **Docker:** a Dockerfile or image is provided in 34 repos (18%).
- **Hardware specs:** almost never given. Only 10 repos state a CPU or embedded board (e.g. Jetson, Raspberry Pi) and only 2 state disk space. Robot or sensor hardware (arms, quadrupeds, LiDARs, cameras, grippers) is listed in the `other` column.

## Typical profile

A typical repo is Python 3.8–3.10 code with PyTorch on Ubuntu 20.04, and needs an NVIDIA GPU with CUDA 11.x. When ROS is used, it is mostly ROS 1 Noetic.

## Caveats

- Values come from READMEs, dependency files and imports. Some cells are inferred and say so (e.g. "implied by ROS Noetic"); 18 of the OS cells are inferred this way.
- "No GPU mentioned" does not mean the code runs on CPU.
- Main language is measured by source-file size, so bundled third-party code can skew it.
