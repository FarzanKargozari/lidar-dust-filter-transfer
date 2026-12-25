# Best possible rule-based filters

Each setting was chosen on the test data itself, so real tuning can only do worse.

| Tested on | Method | Setting (threshold, scale, neighbours) | Dust recall | Dust precision | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|---|
| ls128 | DROR | any, 0.0005, 5 | 1.00 | 0.19 | 0.33 | 1.00 |
| ls128 | intensity threshold | 6, any, any | 0.67 | 0.79 | 0.72 | 0.12 |
| ls128 | LIDROR | 6, 0.0001, 3 | 0.67 | 0.79 | 0.72 | 0.12 |
| ls128 | delete every point | none | 1.00 | 0.19 | 0.33 | 1.00 |
| ls64 | DROR | any, 0.001, 5 | 0.96 | 0.21 | 0.34 | 0.89 |
| ls64 | intensity threshold | 6, any, any | 0.73 | 0.55 | 0.63 | 0.26 |
| ls64 | LIDROR | 6, 0.001, 15 | 0.73 | 0.55 | 0.63 | 0.26 |
| ls64 | delete every point | none | 1.00 | 0.20 | 0.34 | 1.00 |
| ly150 | DROR | any, 0.0001, 3 | 1.00 | 0.05 | 0.09 | 1.00 |
| ly150 | intensity threshold | 2, any, any | 0.71 | 0.78 | 0.74 | 0.04 |
| ly150 | LIDROR | 2, 0.0001, 3 | 0.71 | 0.78 | 0.74 | 0.04 |
| ly150 | delete every point | none | 1.00 | 0.05 | 0.09 | 1.00 |
| ly300 | DROR | any, 0.0001, 3 | 1.00 | 0.11 | 0.20 | 1.00 |
| ly300 | intensity threshold | 25, any, any | 0.55 | 0.32 | 0.40 | 0.03 |
| ly300 | LIDROR | 25, 0.0001, 3 | 0.55 | 0.32 | 0.40 | 0.03 |
| ly300 | delete every point | none | 1.00 | 0.11 | 0.20 | 1.00 |
| m1 | DROR | any, 0.0001, 3 | 1.00 | 0.05 | 0.10 | 1.00 |
| m1 | intensity threshold | 18, any, any | 0.39 | 0.08 | 0.13 | 0.43 |
| m1 | LIDROR | 18, 0.0001, 3 | 0.39 | 0.08 | 0.13 | 0.43 |
| m1 | delete every point | none | 1.00 | 0.05 | 0.10 | 1.00 |
| ouster | DROR | any, 0.0001, 3 | 1.00 | 0.11 | 0.20 | 1.00 |
| ouster | intensity threshold | 33, any, any | 0.82 | 0.32 | 0.46 | 0.17 |
| ouster | LIDROR | 33, 0.0001, 3 | 0.82 | 0.32 | 0.46 | 0.17 |
| ouster | delete every point | none | 1.00 | 0.11 | 0.20 | 1.00 |
