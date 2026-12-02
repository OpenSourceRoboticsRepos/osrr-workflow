# ICRA 2025 vs IROS 2025: system requirements comparison

**Do the code repositories of ICRA 2025 and IROS 2025 papers have different system requirements?**

No. None of the 24 requirements tested differs significantly between the two
conferences once the tests are corrected for multiple comparisons. Both share the same
typical profile: Python 3.8–3.10 code with PyTorch on Ubuntu 20.04, needing an NVIDIA
GPU with CUDA 11.x, and using ROS 1 Noetic when ROS is used.

## Data

- **Source:** the counts come from `ICRA_2025_system_requirements_summary.md` and
  `IROS_2025_system_requirements_summary.md`. They were not recounted from the
  requirements CSVs.
- **Base:** the repositories that contain code: **192 for ICRA** and **224 for IROS**.
  Repositories whose clone failed, or that hold only a README, website or dataset, are
  excluded.
- **Version comparisons** use the relevant subset as their base instead. For example,
  "CUDA 12.x" is the share of repos pinning CUDA 11.x or 12.x that pin 12.x.

## Method

- **Per requirement:** each one was compared with Fisher's exact test on a 2×2 table
  (has / doesn't have, ICRA / IROS).
- **Multiple comparisons:** with 24 tests, one or two would come out below p = 0.05 by
  chance alone. The p-values were therefore corrected with the Holm method, and a
  difference counts as significant only if its corrected p-value is below 0.05.
- **Python versions:** the overall mix (≤3.7, 3.8, 3.9, 3.10, ≥3.11) was compared with a
  chi-square test.

## Main findings

**Nearly identical (within about 2 percentage points):**

| Requirement | ICRA | IROS |
|---|---|---|
| Python is the main language | 83% | 84% |
| C++ is the main language | 11% | 13% |
| Uses ROS | 22% | 21% |
| Uses a simulator | 33% | 35% |
| Names Ubuntu 20.04 | 16% | 14% |
| States a CPU or board | 5% | 6% |

**Small differences, consistent with chance:**

- **GPU required:** 60% vs 56%.
- **PyTorch used:** 76% vs 80%.
- **ROS 2 share among ROS repos:** 32% vs 29%.
- **Docker provided:** 18% vs 13%.
- **Python versions:** the overall mix is the same (p = 0.64).

**Closest to a real difference, though not significant after correction:**

- **TensorFlow:** 7.3% of ICRA repos vs 2.7% of IROS (p = 0.04 before correction).
- **States how much GPU memory it needs:** 6.8% vs 2.2% (p = 0.03 before correction).
- **Leaves the PyTorch version unpinned:** 28% vs 37% (p = 0.10).
- **CUDA 12 among pinned CUDA versions:** 36% vs 24% (p = 0.08).

Taken together, these hint that IROS repos are a bit less specific about versions and
hardware, but the evidence is weak.

## All results

Sorted by p-value. "Difference" is IROS minus ICRA, in percentage points.

| Requirement | ICRA | IROS | Difference | p | p (Holm) |
|---|---|---|---|---|---|
| States GPU memory (VRAM) | 6.8% | 2.2% | −4.5 | 0.029 | 0.70 |
| TensorFlow | 7.3% | 2.7% | −4.6 | 0.037 | 0.86 |
| CUDA 12.x (of CUDA 11/12) | 35.6% | 23.7% | −11.8 | 0.080 | 1.00 |
| PyTorch version unpinned (of PyTorch repos) | 27.6% | 36.7% | +9.1 | 0.096 | 1.00 |
| Python version stated | 79.2% | 72.8% | −6.4 | 0.137 | 1.00 |
| PyTorch | 75.5% | 80.4% | +4.8 | 0.237 | 1.00 |
| No GPU mentioned | 35.9% | 41.5% | +5.6 | 0.268 | 1.00 |
| GPU optional | 4.2% | 2.2% | −1.9 | 0.275 | 1.00 |
| Docker provided | 17.7% | 13.4% | −4.3 | 0.275 | 1.00 |
| Windows supported | 3.1% | 1.3% | −1.8 | 0.313 | 1.00 |
| OS not stated | 53.6% | 57.6% | +3.9 | 0.430 | 1.00 |
| GPU required | 59.9% | 56.2% | −3.6 | 0.486 | 1.00 |
| MuJoCo | 4.2% | 5.8% | +1.6 | 0.506 | 1.00 |
| JAX | 3.6% | 2.7% | −1.0 | 0.586 | 1.00 |
| C++ main language | 11.5% | 13.4% | +1.9 | 0.656 | 1.00 |
| Ubuntu 20.04 | 15.6% | 13.8% | −1.8 | 0.677 | 1.00 |
| PyTorch 2.x (of pinned 1.x/2.x) | 60.2% | 56.8% | −3.4 | 0.678 | 1.00 |
| Python main language | 82.8% | 84.4% | +1.6 | 0.691 | 1.00 |
| Ubuntu 22.04 | 6.8% | 8.0% | +1.3 | 0.710 | 1.00 |
| ROS | 22.4% | 20.5% | −1.9 | 0.719 | 1.00 |
| Simulator | 33.3% | 35.3% | +1.9 | 0.756 | 1.00 |
| C++ significant part of the code | 15.6% | 17.0% | +1.3 | 0.791 | 1.00 |
| ROS 2 (of ROS 1 / ROS 2 repos) | 31.7% | 28.6% | −3.1 | 0.814 | 1.00 |
| CPU or board stated | 5.2% | 5.8% | +0.6 | 0.833 | 1.00 |

## Limitations

- **Group size:** with about 200 repositories per conference, only differences of roughly
  10–13 percentage points would show up reliably. A real gap of 3–5 points, like the one
  for Docker, could exist and go undetected.
- **What the counts mean:** they reflect what the READMEs and dependency files *state*.
  For example, "no GPU mentioned" does not mean the code runs on a CPU.
- **Subset sizes:** the PyTorch 1.x/2.x and CUDA 11/12 comparisons only include repos
  that pin a version, so those groups are smaller (90–180 repos).
