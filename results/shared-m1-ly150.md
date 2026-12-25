# Shared scenes: m1 and ly150

Brackets hold 95% intervals from resampling whole sessions.

## Tuned to remove 90% of dust

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ly150 | 0.99 (0.97 to 1.00) | 0.09 (0.01 to 0.13) | 0.99 (0.98 to 1.00) |
| DROR | ly150 | m1 | 0.91 (0.27 to 1.00) | 0.09 (0.03 to 0.27) | 0.99 (0.98 to 1.00) |
| DROR | m1 | ly150 | 0.90 (0.88 to 1.00) | 0.08 (0.01 to 0.12) | 1.00 (1.00 to 1.00) |
| DROR | m1 | m1 | 0.38 (0.09 to 1.00) | 0.04 (0.03 to 0.12) | 1.00 (1.00 to 1.00) |
| LIDROR | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| LIDROR | ly150 | m1 | 0.24 (0.00 to 0.90) | 0.03 (0.00 to 0.11) | 0.85 (0.02 to 1.00) |
| LIDROR | m1 | ly150 | 0.83 (0.81 to 0.98) | 0.15 (0.01 to 0.22) | 0.62 (0.27 to 0.74) |
| LIDROR | m1 | m1 | 0.69 (0.65 to 0.86) | 0.08 (0.02 to 0.25) | 0.97 (0.88 to 1.00) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | m1 | 0.03 (0.00 to 0.15) | 0.04 (0.00 to 0.07) | 0.10 (0.06 to 0.25) |
| LIDROR, published settings | m1 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | m1 | m1 | 0.03 (0.00 to 0.15) | 0.04 (0.00 to 0.07) | 0.10 (0.06 to 0.25) |
| LIDROR, ranks | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| LIDROR, ranks | ly150 | m1 | 0.24 (0.00 to 0.88) | 0.03 (0.01 to 0.13) | 0.85 (0.08 to 1.00) |
| LIDROR, ranks | m1 | ly150 | 0.85 (0.83 to 0.98) | 0.09 (0.01 to 0.13) | 0.82 (0.47 to 0.91) |
| LIDROR, ranks | m1 | m1 | 0.69 (0.65 to 0.86) | 0.08 (0.02 to 0.25) | 0.97 (0.88 to 1.00) |
| boosted trees | ly150 | ly150 | 0.73 (0.68 to 0.94) | 0.83 (0.81 to 0.91) | 0.00 (0.00 to 0.00) |
| boosted trees | ly150 | m1 | 0.85 (0.77 to 1.00) | 0.46 (0.21 to 0.90) | 0.03 (0.00 to 0.03) |
| boosted trees | m1 | ly150 | 0.29 (0.00 to 0.31) | 0.45 (0.00 to 0.47) | 0.00 (0.00 to 0.00) |
| boosted trees | m1 | m1 | 0.90 (0.58 to 0.99) | 0.94 (0.73 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ly150 | ly150 | 0.85 (0.70 to 0.86) | 0.88 (0.54 to 0.91) | 0.07 (0.04 to 0.09) |
| boosted trees, no intensity | ly150 | m1 | 1.00 (1.00 to 1.00) | 0.42 (0.19 to 0.65) | 0.28 (0.00 to 0.31) |
| boosted trees, no intensity | m1 | ly150 | 0.30 (0.00 to 0.33) | 0.46 (0.00 to 0.49) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | m1 | m1 | 0.90 (0.62 to 0.99) | 0.93 (0.76 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ly150 | ly150 | 0.73 (0.69 to 0.91) | 0.83 (0.81 to 0.90) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ly150 | m1 | 0.90 (0.85 to 1.00) | 0.47 (0.22 to 0.94) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | m1 | ly150 | 0.31 (0.00 to 0.34) | 0.47 (0.00 to 0.50) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | m1 | m1 | 0.90 (0.58 to 0.99) | 0.93 (0.73 to 0.98) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| intensity threshold | ly150 | m1 | 0.24 (0.00 to 0.91) | 0.03 (0.00 to 0.11) | 0.85 (0.02 to 1.00) |
| intensity threshold | m1 | ly150 | 0.83 (0.81 to 0.98) | 0.15 (0.01 to 0.22) | 0.62 (0.27 to 0.74) |
| intensity threshold | m1 | m1 | 0.69 (0.65 to 0.86) | 0.08 (0.02 to 0.25) | 0.97 (0.88 to 1.00) |
| intensity threshold, ranks | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| intensity threshold, ranks | ly150 | m1 | 0.24 (0.00 to 0.88) | 0.03 (0.01 to 0.13) | 0.85 (0.08 to 1.00) |
| intensity threshold, ranks | m1 | ly150 | 0.85 (0.83 to 0.98) | 0.09 (0.01 to 0.13) | 0.82 (0.47 to 0.91) |
| intensity threshold, ranks | m1 | m1 | 0.69 (0.65 to 0.86) | 0.08 (0.02 to 0.25) | 0.97 (0.88 to 1.00) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | m1 | +0.53 (-0.73 to +0.91) | +0.05 (-0.08 to +0.24) | -0.01 (-0.02 to +0.00) |
| DROR | m1 | ly150 | -0.09 (-0.12 to +0.03) | -0.01 (-0.01 to +0.00) | +0.01 (-0.00 to +0.02) |
| LIDROR | ly150 | m1 | -0.45 (-0.68 to +0.04) | -0.05 (-0.25 to -0.00) | -0.12 (-0.86 to +0.00) |
| LIDROR | m1 | ly150 | +0.09 (-0.02 to +0.12) | +0.01 (-0.42 to +0.09) | -0.04 (-0.37 to +0.46) |
| LIDROR, published settings | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ly150 | m1 | -0.46 (-0.67 to +0.02) | -0.05 (-0.25 to +0.00) | -0.12 (-0.80 to +0.00) |
| LIDROR, ranks | m1 | ly150 | +0.11 (-0.01 to +0.14) | -0.04 (-0.51 to +0.01) | +0.16 (-0.17 to +0.73) |
| boosted trees | ly150 | m1 | -0.05 (-0.22 to +0.42) | -0.48 (-0.55 to -0.06) | +0.03 (+0.00 to +0.03) |
| boosted trees | m1 | ly150 | -0.44 (-0.78 to -0.37) | -0.38 (-0.87 to -0.34) | -0.00 (-0.00 to +0.00) |
| boosted trees, no intensity | ly150 | m1 | +0.10 (+0.01 to +0.38) | -0.51 (-0.57 to -0.33) | +0.28 (+0.00 to +0.31) |
| boosted trees, no intensity | m1 | ly150 | -0.55 (-0.70 to -0.53) | -0.42 (-0.54 to -0.41) | -0.07 (-0.09 to -0.04) |
| boosted trees, ranks | ly150 | m1 | +0.00 (-0.14 to +0.42) | -0.47 (-0.54 to -0.01) | +0.01 (+0.00 to +0.01) |
| boosted trees, ranks | m1 | ly150 | -0.42 (-0.76 to -0.35) | -0.36 (-0.86 to -0.31) | +0.00 (+0.00 to +0.00) |
| intensity threshold | ly150 | m1 | -0.45 (-0.68 to +0.05) | -0.05 (-0.25 to -0.00) | -0.12 (-0.86 to +0.00) |
| intensity threshold | m1 | ly150 | +0.09 (-0.02 to +0.12) | +0.01 (-0.42 to +0.09) | -0.04 (-0.37 to +0.46) |
| intensity threshold, ranks | ly150 | m1 | -0.46 (-0.67 to +0.03) | -0.05 (-0.25 to +0.00) | -0.12 (-0.80 to +0.00) |
| intensity threshold, ranks | m1 | ly150 | +0.11 (-0.01 to +0.14) | -0.04 (-0.51 to +0.01) | +0.16 (-0.17 to +0.73) |
| no filter | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Tuned for the best F1

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ly150 | 0.20 (0.01 to 1.00) | 0.04 (0.01 to 0.06) | 0.77 (0.00 to 1.00) |
| DROR | ly150 | m1 | 0.32 (0.00 to 1.00) | 0.04 (0.00 to 0.12) | 0.86 (0.01 to 1.00) |
| DROR | m1 | ly150 | 1.00 (1.00 to 1.00) | 0.09 (0.01 to 0.13) | 1.00 (1.00 to 1.00) |
| DROR | m1 | m1 | 0.52 (0.29 to 1.00) | 0.05 (0.03 to 0.12) | 1.00 (1.00 to 1.00) |
| LIDROR | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| LIDROR | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.02) |
| LIDROR | m1 | ly150 | 0.74 (0.70 to 0.96) | 0.39 (0.03 to 0.62) | 0.29 (0.10 to 0.40) |
| LIDROR | m1 | m1 | 0.15 (0.00 to 0.50) | 0.05 (0.00 to 0.19) | 0.45 (0.04 to 0.86) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | m1 | 0.03 (0.00 to 0.15) | 0.04 (0.00 to 0.07) | 0.10 (0.06 to 0.25) |
| LIDROR, published settings | m1 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | m1 | m1 | 0.03 (0.00 to 0.15) | 0.04 (0.00 to 0.07) | 0.10 (0.06 to 0.25) |
| LIDROR, ranks | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| LIDROR, ranks | ly150 | m1 | 0.04 (0.00 to 0.16) | 0.06 (0.01 to 0.14) | 0.06 (0.05 to 0.15) |
| LIDROR, ranks | m1 | ly150 | 0.62 (0.55 to 0.97) | 0.30 (0.02 to 0.69) | 0.33 (0.01 to 0.49) |
| LIDROR, ranks | m1 | m1 | 0.15 (0.00 to 0.50) | 0.05 (0.00 to 0.19) | 0.45 (0.04 to 0.86) |
| boosted trees | ly150 | ly150 | 0.87 (0.84 to 0.97) | 0.90 (0.90 to 0.93) | 0.00 (0.00 to 0.01) |
| boosted trees | ly150 | m1 | 0.97 (0.96 to 1.00) | 0.43 (0.20 to 0.67) | 0.12 (0.00 to 0.14) |
| boosted trees | m1 | ly150 | 0.43 (0.10 to 0.47) | 0.60 (0.18 to 0.64) | 0.00 (0.00 to 0.00) |
| boosted trees | m1 | m1 | 0.96 (0.83 to 1.00) | 0.96 (0.89 to 0.99) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ly150 | ly150 | 0.79 (0.79 to 0.80) | 0.84 (0.43 to 0.88) | 0.12 (0.01 to 0.18) |
| boosted trees, no intensity | ly150 | m1 | 0.99 (0.99 to 1.00) | 0.44 (0.17 to 0.81) | 0.36 (0.00 to 0.41) |
| boosted trees, no intensity | m1 | ly150 | 0.38 (0.03 to 0.38) | 0.55 (0.05 to 0.55) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | m1 | m1 | 0.96 (0.87 to 0.99) | 0.96 (0.90 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ly150 | ly150 | 0.84 (0.81 to 0.97) | 0.89 (0.88 to 0.93) | 0.00 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | m1 | 0.97 (0.96 to 1.00) | 0.43 (0.20 to 0.65) | 0.12 (0.01 to 0.14) |
| boosted trees, ranks | m1 | ly150 | 0.42 (0.08 to 0.45) | 0.59 (0.14 to 0.62) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | m1 | m1 | 0.96 (0.84 to 0.99) | 0.96 (0.89 to 0.99) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.02) |
| intensity threshold | m1 | ly150 | 0.74 (0.70 to 0.96) | 0.39 (0.03 to 0.62) | 0.29 (0.10 to 0.40) |
| intensity threshold | m1 | m1 | 0.15 (0.00 to 0.50) | 0.05 (0.00 to 0.19) | 0.45 (0.04 to 0.86) |
| intensity threshold, ranks | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold, ranks | ly150 | m1 | 0.04 (0.00 to 0.16) | 0.06 (0.01 to 0.14) | 0.06 (0.05 to 0.15) |
| intensity threshold, ranks | m1 | ly150 | 0.62 (0.55 to 0.97) | 0.30 (0.02 to 0.69) | 0.33 (0.01 to 0.49) |
| intensity threshold, ranks | m1 | m1 | 0.15 (0.00 to 0.50) | 0.05 (0.00 to 0.19) | 0.45 (0.04 to 0.86) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | m1 | -0.20 (-0.29 to +0.00) | -0.01 (-0.09 to +0.00) | -0.14 (-0.99 to +0.00) |
| DROR | m1 | ly150 | +0.80 (+0.00 to +0.99) | +0.05 (+0.00 to +0.12) | +0.23 (+0.00 to +1.00) |
| LIDROR | ly150 | m1 | -0.15 (-0.50 to -0.00) | -0.05 (-0.18 to -0.00) | -0.45 (-0.86 to -0.01) |
| LIDROR | m1 | ly150 | +0.01 (+0.01 to +0.02) | -0.30 (-0.82 to -0.02) | +0.26 (+0.02 to +0.39) |
| LIDROR, published settings | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ly150 | m1 | -0.11 (-0.34 to +0.00) | +0.00 (-0.13 to +0.09) | -0.39 (-0.71 to +0.04) |
| LIDROR, ranks | m1 | ly150 | -0.11 (-0.14 to +0.03) | -0.39 (-0.84 to +0.05) | +0.31 (-0.07 to +0.48) |
| boosted trees | ly150 | m1 | +0.01 (-0.04 to +0.17) | -0.53 (-0.68 to -0.31) | +0.11 (-0.00 to +0.13) |
| boosted trees | m1 | ly150 | -0.44 (-0.83 to -0.42) | -0.30 (-0.75 to -0.25) | -0.00 (-0.01 to +0.00) |
| boosted trees, no intensity | ly150 | m1 | +0.03 (-0.00 to +0.13) | -0.52 (-0.73 to -0.17) | +0.35 (+0.00 to +0.41) |
| boosted trees, no intensity | m1 | ly150 | -0.42 (-0.78 to -0.41) | -0.30 (-0.38 to -0.20) | -0.12 (-0.18 to -0.01) |
| boosted trees, ranks | ly150 | m1 | +0.01 (-0.04 to +0.16) | -0.53 (-0.69 to -0.33) | +0.12 (+0.01 to +0.14) |
| boosted trees, ranks | m1 | ly150 | -0.42 (-0.86 to -0.39) | -0.30 (-0.79 to -0.28) | -0.00 (-0.01 to -0.00) |
| intensity threshold | ly150 | m1 | -0.15 (-0.50 to -0.00) | -0.05 (-0.18 to -0.00) | -0.45 (-0.86 to -0.01) |
| intensity threshold | m1 | ly150 | +0.01 (+0.01 to +0.02) | -0.30 (-0.82 to -0.02) | +0.26 (+0.02 to +0.39) |
| intensity threshold, ranks | ly150 | m1 | -0.11 (-0.34 to +0.00) | +0.00 (-0.13 to +0.09) | -0.39 (-0.71 to +0.04) |
| intensity threshold, ranks | m1 | ly150 | -0.11 (-0.14 to +0.03) | -0.39 (-0.84 to +0.05) | +0.31 (-0.07 to +0.48) |
| no filter | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Neighbour filter search

| Method | Goal | Settings on the border of the search |
|---|---|---|
| DROR | recall | 5 of 6 |
| DROR | f1 | 4 of 6 |
| LIDROR | recall | 6 of 6 |
| LIDROR | f1 | 6 of 6 |
| LIDROR, ranks | recall | 6 of 6 |
| LIDROR, ranks | f1 | 6 of 6 |
