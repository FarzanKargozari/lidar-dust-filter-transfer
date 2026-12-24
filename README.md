# LiDAR dust-filter transfer

**When a dust filter moves to a LiDAR sensor that it was not tuned for, how much dust does it miss, and how many real obstacles does it delete?**

Dust near excavators, tractors and mining trucks shows up in LiDAR data as if it were a solid object. Filters remove it, but many of them rely on intensity, and each sensor reports intensity on its own scale. This project measures what happens when the sensor changes.

## Main result

A learned filter that works well on its own sensor can fail on another one. Each row uses the same test clouds, with the model tuned either on that sensor or on the other one.

| Tested on | Tuned on | Dust F1, own sensor | Dust F1, other sensor | Change (95% interval) |
|---|---|---|---|---|
| Ouster | LS64 | 0.904 | 0.189 | -0.715 (-0.855 to -0.527) |
| LS64 | Ouster | 0.838 | 0.345 | -0.493 (-0.536 to -0.451) |
| LS128 | M1 | 0.901 | 0.358 | -0.543 (-0.716 to -0.465) |
| M1 | LS128 | 0.864 | 0.811 | -0.053 (-0.162 to 0.071) |

*Boosted trees with raw intensity, three seeds. Full tables: [Ouster and LS64](results/ouster_ls64/report.md), [M1 and LS128](results/m1_ls128/report.md).*

- **It fails in two ways.** Tuned on LS64 and used on Ouster, the filter deleted 55% of obstacle points within 20 m, against 0.1% when tuned on Ouster. In the other direction it kept most obstacles but missed 71% of the dust.
- **Three of the four changes are clear.** For LS128 to M1, the interval includes zero.
- **These recordings differ in scene as well as sensor,** so the loss cannot be blamed on the sensor alone. See [Limits](#limits).

### What happened to the hypotheses

1. **Not supported.** Trees without any intensity features also lost 0.24 to 0.61 in F1, so intensity is not the only cause.
2. **Mixed.** Intensity ranks reduced the loss for Ouster and LS64 (from -0.493 to -0.161 on LS64, and from -0.715 to -0.585 on Ouster). They made it worse for M1 and LS128.
3. **Supported by an example, not tested formally.** On LS64, LIDROR with its published settings and a tuned intensity threshold had F1 scores of 0.36 and 0.30, but deleted 23% and 59% of near obstacle points.

## Hypotheses, written before any results

1. Filters that rely on raw intensity lose the most when the sensor changes.
2. Replacing raw intensity with its rank within each sensor recovers part of the loss.
3. Two filters with a similar F1 score can delete very different numbers of obstacle points.

## Method

- **Data:** [LiDARDustX](https://github.com/vincentweikey/LiDARDustX), with point labels for dust, vehicles, people and other obstacles. This study uses the smaller archive (`LidarDustX.zip`, 7,562 frames) and an even sample of it: 8 frames per sequence, or 4 for M1.
- **Pairs:** Ouster and LS64, both side-mounted, and M1 and LS128, both front-mounted. They were chosen for their similar viewpoint, before any results.
- **Split:** by sequence, 50% for training, 20% for tuning and 30% for testing.
- **Tuning:** each method is set on sensor A to remove at least 90% of dust with the least obstacle loss. It is then used, unchanged, on sensor B.
- **Comparison:** on the same test clouds, a method tuned on the other sensor against the same method tuned on this one.
- **Uncertainty:** 95% intervals that resample whole sequences. Learned models use three seeds.

| Method | Uses intensity |
|---|---|
| No filter | No |
| Intensity threshold | Yes |
| DROR (neighbours within a radius that grows with range) | No |
| LIDROR (low intensity and few neighbours), with its published settings and tuned | Yes |
| Boosted trees on voxel features | With and without |

The main measure is **obstacle points lost within 20 m**. Dust recall, precision, F1 and processing time are also reported.

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Download `LidarDustX.zip` (4.58 GB) from [Hugging Face](https://huggingface.co/datasets/Weichenfeng/LiDARDustX). It is licensed for non-commercial use and is not included here.

```bash
python -m dustfilter.extract LidarDustX.zip data --sensors ouster ls64 ls128 --per-sequence 8
python -m dustfilter.extract LidarDustX.zip data --sensors m1 --per-sequence 4
python -m dustfilter.inspect data
python -m dustfilter.experiment data --sensors ouster ls64 --train 400 --tune 400 --test 400 --out results/ouster_ls64
python -m dustfilter.experiment data --sensors m1 ls128 --train 400 --tune 400 --test 400 --out results/m1_ls128
```

No GPU is needed.

## Data notes

- In the Ouster files, about 67% of points sit exactly at the origin. These are missing returns, but they still carry labels such as ground and dust. They are removed here; keeping them would make any score meaningless.
- Each sensor has its own sequences in this archive, so no scene is recorded by two sensors.

## Limits

- **Sensor and scene change together.** The results show what happens when a filter moves to a new sensor *and* new places. They do not isolate the sensor.
- **Few sequences.** The test sets hold 12 (Ouster), 7 (LS64), 18 (M1) and 5 (LS128) sequences, and few obstacles, so obstacle loss is uncertain.
- **The neighbour filters are not at their best.** Tuned DROR and LIDROR never reached 90% dust recall, and tuning chose the largest neighbour count on offer (8). A wider search is needed before calling them weak. Dust near these sensors is dense, which such filters are not made for.
- The tree model often chose the highest threshold on offer (0.98) on Ouster.
- The dataset's labels began as model output that people corrected. They may favour learned filters.
- DROR and LIDROR are written from their papers, not from the authors' code. The LIDROR paper does not state its angular resolution, so 0.2 degrees is assumed for the published settings.
- Intensity ranks need unlabelled recordings from the new sensor.

## References

- N. Charron, S. Phillips, S. Waslander. *De-noising of Lidar Point Clouds Corrupted by Snowfall.* CRV 2018.
- A. Afzalaghaeinaeini, J. Seo, D. Lee, H. Lee. *Design of Dust-Filtering Algorithms for LiDAR Sensors Using Intensity and Range Information in Off-Road Vehicles.* Sensors, 2022. [DOI](https://doi.org/10.3390/s22114051)
- T. Parsons, J. Seo, B. Kim, H. Lee, J.-C. Kim, M. Cha. *Dust De-Filtering in LiDAR Applications With Conventional and CNN Filtering Methods.* IEEE Access, 2024. [DOI](https://doi.org/10.1109/ACCESS.2024.3362804)
- C. Wei et al. *LiDARDustX: A LiDAR Dataset for Dusty Unstructured Road Environments.* ICRA 2025. [arXiv](https://arxiv.org/abs/2505.21914)

## Licence

Code: [MIT](LICENSE). The dataset has its own terms.
