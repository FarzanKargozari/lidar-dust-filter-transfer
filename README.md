# LiDAR dust-filter transfer

**When a dust filter moves to a LiDAR sensor that it was not tuned for, how much dust does it miss, and how many real obstacles does it delete?**

Dust near excavators, tractors and mining trucks shows up in LiDAR data as if it were a solid object. Filters remove it, but many of them rely on intensity, and each sensor reports intensity on its own scale. This project measures what happens when the sensor changes.

> **Status:** the code and its tests are complete. **No results on real data yet.** The tests use made-up point clouds and say nothing about real sensors.

## Hypotheses, written before any results

1. Filters that rely on raw intensity lose the most when the sensor changes.
2. Replacing raw intensity with its rank within each sensor recovers part of the loss.
3. Two filters with a similar F1 score can delete very different numbers of obstacle points.

## Method

- **Data:** [LiDARDustX](https://github.com/vincentweikey/LiDARDustX), with point labels for dust, vehicles, people and other obstacles from six sensors on one truck.
- **Split:** by sequence. A sequence is in the same split for every sensor, so no scene is used for both tuning and testing.
- **Tuning:** each method is set on sensor A to remove at least 90% of dust with the least obstacle loss. It is then used, unchanged, on sensor B.
- **Comparison:** on the same test clouds, a method tuned on the other sensor against the same method tuned on this one.
- **Uncertainty:** 95% intervals that resample whole sequences. Learned models use three seeds.

| Method | Uses intensity |
|---|---|
| No filter | No |
| Intensity threshold | Yes |
| DROR (neighbours within a radius that grows with range) | No |
| LIDROR, with its published settings and tuned | Yes |
| Boosted trees on voxel features | With and without |

The main measure is **obstacle points lost within 20 m**. Dust recall, precision, F1 and processing time are also reported.

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Download LiDARDustX from [Hugging Face](https://huggingface.co/datasets/Weichenfeng/LiDARDustX) and unzip it. It is licensed for non-commercial use and is not included here.

```bash
python -m dustfilter.inspect path/to/LiDARDustX       # check files, labels and intensity first
python -m dustfilter.experiment path/to/LiDARDustX    # Ouster and LS128 by default
```

Results are written to `results/report.md` and `results/report.json`. No GPU is needed.

## Limits

- The sensors sit in different places on the truck, so a change of sensor is also a change of viewpoint.
- The dataset's labels began as model output that people corrected. They may favour learned filters.
- DROR and LIDROR are written from their papers, not from the authors' code. The LIDROR paper does not state its angular resolution, so 0.2 degrees is assumed for the published settings.
- Intensity ranks need unlabelled recordings from the new sensor.
- Dataset file names have not been checked yet. `sequence_of` in `dustfilter/data.py` assumes that the last number is the frame.

## References

- N. Charron, S. Phillips, S. Waslander. *De-noising of Lidar Point Clouds Corrupted by Snowfall.* CRV 2018.
- A. Afzalaghaeinaeini, J. Seo, D. Lee, H. Lee. *Design of Dust-Filtering Algorithms for LiDAR Sensors Using Intensity and Range Information in Off-Road Vehicles.* Sensors, 2022. [DOI](https://doi.org/10.3390/s22114051)
- T. Parsons, J. Seo, B. Kim, H. Lee, J.-C. Kim, M. Cha. *Dust De-Filtering in LiDAR Applications With Conventional and CNN Filtering Methods.* IEEE Access, 2024. [DOI](https://doi.org/10.1109/ACCESS.2024.3362804)
- C. Wei et al. *LiDARDustX: A LiDAR Dataset for Dusty Unstructured Road Environments.* ICRA 2025. [arXiv](https://arxiv.org/abs/2505.21914)

## Licence

Code: [MIT](LICENSE). The dataset has its own terms.
