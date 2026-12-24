# LiDAR dust-filter transfer

**When a dust filter moves to a LiDAR sensor that it was not tuned for, how much dust does it miss, and how many real obstacles does it delete?**

Dust near excavators, tractors and mining trucks shows up in LiDAR data as if it were a solid object. Filters remove it, but many of them rely on intensity, and each sensor reports intensity on its own scale. This project measures what happens when the sensor changes, using four sensors from the public LiDARDustX dataset.

## Main results

![Dust F1 and obstacle loss for every pair of sensors](results/transfer.png)

*Boosted trees, tuned to remove 90% of dust. The diagonal is each sensor's own model. Every recording session was tested by models that never saw it.*

1. **Which sensor a filter comes from matters.** Models tuned on Ouster lost 0.32 to 0.57 in F1 on every other sensor, and all three intervals exclude zero. Models tuned on LS128 showed no clear loss anywhere. Six of the 12 moves had a clear loss.
2. **The intensity scale alone can cause a loss.** With the same clouds and only the intensity scale changed, F1 fell by up to 0.30. Dropping half of the points cost at most 0.07.
3. **Counting neighbours does not separate this dust.** Even with its settings chosen on the test data, DROR's best F1 was equal to deleting every point (0.10 to 0.34). An intensity threshold reached 0.13 to 0.72, and adding the neighbour rule to it (LIDROR) improved nothing.
4. **No filter here is safe to use as it is.** Even on their own sensors, the trees deleted 12% to 60% of obstacle points within 20 m.

Full tables: [transfer](results/transfer.md), [shared scenes](results/shared.md), [controlled changes](results/controlled.md), [best possible rules](results/ceiling.md). All numbers are in [results.json](results/results.json).

## The four studies

| Study | Question | What stays the same |
|---|---|---|
| Transfer | What happens when a filter moves from one sensor to another? | The test clouds |
| Shared scenes | Does it still happen when both sensors recorded the same places at the same time? | The sites and sessions |
| Controlled | What does one property of the sensor do by itself? | Everything else in the cloud |
| Best possible | Could better tuning rescue the rule-based filters? | The test clouds, also used for tuning |

### Controlled changes

Change in dust F1 when a sensor's own model is tested on its own clouds, with one property changed (one seed):

| Model tuned on | Unchanged | Largest change from another intensity scale | Half of the points |
|---|---|---|---|
| Ouster | 0.70 | -0.30 (-0.40 to -0.00) | -0.04 (-0.06 to -0.00) |
| LS64 | 0.87 | -0.19 (-0.48 to -0.07) | -0.05 (-0.09 to -0.02) |
| LS128 | 0.93 | -0.12 (-0.36 to -0.06) | +0.00 (-0.01 to +0.01) |
| M1 | 0.78 | -0.20 (-0.25 to +0.00) | -0.07 (-0.11 to -0.00) |

### Shared scenes

Ouster and M1 recorded four sessions together. This study does not settle the question. One session holds almost all of the Ouster dust, so when it is held out, the Ouster model has little dust to learn from. The M1 model then did better on Ouster than Ouster's own model did (F1 0.91 against 0.04), which says more about the training data than about the sensor. The tables give the results.

## Hypotheses

These were written before the first experiment.

1. **Filters that rely on raw intensity lose the most when the sensor changes. Partly supported.** The controlled study shows that intensity scale matters. But the average loss over all 12 moves was 0.18 with raw intensity and 0.13 without it, so removing intensity does not solve the problem.
2. **Replacing raw intensity with its rank within each sensor recovers part of the loss. Not shown.** The average loss was 0.16 with ranks and 0.18 without, and six of 12 moves still had a clear loss.
3. **Two filters with a similar F1 score can delete very different numbers of obstacle points. Seen in an example, not tested formally.** On LS64, trees tuned on LS64 and on LS128 had F1 scores of 0.86 and 0.84, but deleted 38% and 49% of near obstacle points.

## Method

- **Data:** 892 labelled frames from [LiDARDustX](https://github.com/vincentweikey/LiDARDustX), evenly sampled from its smaller archive: 8 frames per sequence, or 4 for M1. At most 10,000 random points are scored per frame. Neighbours and features use the full cloud.
- **Split:** by recording session. Recordings less than 15 minutes apart, from any sensor, form one session and stay in the same fold. There are four folds, so every sequence is tested once.
- **Tuning:** each method is set to remove 90% of dust with the least obstacle loss. The tables also show tuning for the best F1.
- **Comparison:** on the same test clouds, a method tuned on another sensor against the same method tuned on this one.
- **Uncertainty:** 95% intervals that resample whole sessions. Trees use three seeds in the transfer and shared studies.
- **Intensity scale change:** the values are mapped so that their distribution matches the other sensor's, and their order is kept.

| Method | Uses intensity |
|---|---|
| Intensity threshold | Yes |
| DROR (neighbours within a radius that grows with range) | No |
| LIDROR (low intensity and few neighbours), with its published settings and tuned | Yes |
| Boosted trees on voxel features | With and without |

## Code

```
dustfilter/
  extract.py   take a sample of frames out of the dataset archive
  inspect.py   check the files, labels and intensity
  data.py      read frames, sequences and recording times
  splits.py    group recordings into sessions, and sessions into folds
  filters.py   DROR, LIDROR and the intensity threshold
  features.py  voxel features and intensity ranks
  clouds.py    measure each cloud once, and change its intensity scale
  methods.py   tuning and the learned model
  metrics.py   scores and intervals
  studies.py   the four studies
  report.py    tables and the figure
  run.py       run everything
tests/         tests on a small made-up dataset
```

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,plots]"
pytest
```

Download `LidarDustX.zip` (4.58 GB) from [Hugging Face](https://huggingface.co/datasets/Weichenfeng/LiDARDustX). It is licensed for non-commercial use and is not included here.

```bash
python -m dustfilter.extract LidarDustX.zip data --sensors ouster ls64 ls128 --per-sequence 8
python -m dustfilter.extract LidarDustX.zip data --sensors m1 --per-sequence 4
python -m dustfilter.inspect data
python -m dustfilter.run data --out results
```

No GPU is needed. The full run took about 45 minutes on two CPU cores.

## Data notes

- **Many sequences are pieces of one recording.** An earlier version of this project split by sequence, so nearly the same scene could be in training and in test. That made each sensor's own model look much better than it is (0.90 on Ouster, against 0.72 here). Those results are withdrawn.
- **Missing returns carry labels.** In the Ouster files, about 67% of points sit exactly at the origin, labelled as ground, dust and so on. They are removed here.
- **A few recordings have a clock that was never set.** They are kept together as one session.

## Limits

- **Sensor and scene still change together in the transfer study.** Only the controlled study isolates a property of the sensor, and it covers intensity scale and point count, not beam layout, position on the truck or noise.
- **Few independent recordings.** Each sensor has 7 or 8 sessions, and most Ouster dust comes from two of them. Several intervals are very wide, above all for Ouster.
- Matching intensity distributions also carries over differences in what each sensor happened to see.
- Intensity ranks use unlabelled recordings from every session of the sensor, including the tested ones.
- The dataset's labels began as model output that people corrected. They may favour learned filters.
- DROR and LIDROR are written from their papers, not from the authors' code. They were made for sparser snow and dust than these recordings hold, so the results here do not mean that they fail in the settings they were made for. The LIDROR paper does not state its angular resolution, so 0.2 degrees is assumed for the published settings.

## References

- N. Charron, S. Phillips, S. Waslander. *De-noising of Lidar Point Clouds Corrupted by Snowfall.* CRV 2018.
- A. Afzalaghaeinaeini, J. Seo, D. Lee, H. Lee. *Design of Dust-Filtering Algorithms for LiDAR Sensors Using Intensity and Range Information in Off-Road Vehicles.* Sensors, 2022. [DOI](https://doi.org/10.3390/s22114051)
- T. Parsons, J. Seo, B. Kim, H. Lee, J.-C. Kim, M. Cha. *Dust De-Filtering in LiDAR Applications With Conventional and CNN Filtering Methods.* IEEE Access, 2024. [DOI](https://doi.org/10.1109/ACCESS.2024.3362804)
- C. Wei et al. *LiDARDustX: A LiDAR Dataset for Dusty Unstructured Road Environments.* ICRA 2025. [arXiv](https://arxiv.org/abs/2505.21914)

## Licence

Code: [MIT](LICENSE). The dataset has its own terms.
