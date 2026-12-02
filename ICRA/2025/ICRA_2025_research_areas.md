# ICRA 2025: research areas of papers with code

Source: the `IEEE Terms` column of `ICRA_2025_code_available.csv`. The analysis covers rows with `code_status = available`: 276 papers. They are compared with all 1604 papers of the conference, from the `export*.csv` files (deduplicated by DOI).

## Method

- IEEE Terms are fine-grained, and the most frequent ones are generic: Training, Accuracy, Robots, Codes, Videos, Real-time systems and so on. I grouped about 170 topical terms into 17 research areas. Generic terms are not counted.
- A paper can belong to several areas, so percentages add up to more than 100%.
- **Lift** = the area's share among papers with code ÷ its share among all papers. Above 1 means the area is over-represented among papers that release code.
- 3 of the papers with code matched no area.

## Main findings

- **Perception is the largest area.** 3D perception and scene reconstruction (39% of papers with code) and computer vision (34%) together cover most of these papers. Navigation and motion planning comes next (36%).
- **Over-represented among papers with code**, compared with all ICRA papers: LiDAR/radar sensing (2.0× its share), benchmarks and datasets (1.6×), autonomous driving (1.4×), localization/mapping/SLAM (1.4×) and 3D perception (1.3×). These are data- and software-heavy topics where releasing code and datasets is the norm.
- **Under-represented:** control, kinematics and dynamics (0.6×), legged and humanoid robots (0.6×), HRI and multi-robot systems (0.7×), and medical robotics (0.7×). These topics depend more on specific hardware.
- Manipulation and grasping (21%) and robot learning (20%) appear about as often among papers with code as in the conference overall.

## Areas

| Area | Papers with code | % of papers with code | % of all papers | Lift |
|---|---:|---:|---:|---:|
| 3D perception & scene reconstruction | 107 | 38.8% | 30.2% | 1.28 |
| Navigation & motion planning | 99 | 35.9% | 42.3% | 0.85 |
| Computer vision (detection, segmentation, tracking) | 93 | 33.7% | 28.5% | 1.18 |
| Manipulation & grasping | 59 | 21.4% | 24.0% | 0.89 |
| Benchmarks & datasets | 57 | 20.7% | 12.6% | 1.64 |
| Robot learning (RL, imitation, generative) | 54 | 19.6% | 18.7% | 1.05 |
| Localization, mapping & SLAM | 51 | 18.5% | 13.1% | 1.41 |
| Autonomous driving | 42 | 15.2% | 10.6% | 1.44 |
| Control, kinematics & dynamics | 38 | 13.8% | 23.3% | 0.59 |
| Safety & uncertainty | 38 | 13.8% | 17.0% | 0.81 |
| LiDAR, radar & sonar sensing | 31 | 11.2% | 5.6% | 2.0 |
| Language & foundation models | 31 | 11.2% | 9.7% | 1.16 |
| Human-robot interaction & multi-robot | 19 | 6.9% | 9.6% | 0.72 |
| Legged & humanoid robots | 16 | 5.8% | 10.2% | 0.57 |
| Aerial robots | 14 | 5.1% | 5.4% | 0.95 |
| Field robotics (underwater, agriculture, space) | 7 | 2.5% | 2.7% | 0.92 |
| Medical & surgical robotics | 6 | 2.2% | 2.9% | 0.74 |

## Most frequent topical IEEE Terms (generic terms excluded)

Three-dimensional displays (64), Trajectory (38), Navigation (35), Planning (34), Benchmark testing (34), Point cloud compression (33), Location awareness (29), Laser radar (26), Reinforcement learning (22), Autonomous vehicles (21), Cameras (21), Uncertainty (20), Simultaneous localization and mapping (19), Hands (18), Safety (16), Solid modeling (16), Grasping (15)
