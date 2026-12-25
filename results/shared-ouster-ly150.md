# Shared scenes: ouster and ly150

Brackets hold 95% intervals from resampling whole sessions.

## Tuned to remove 90% of dust

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ly150 | 0.99 (0.97 to 1.00) | 0.09 (0.01 to 0.13) | 0.99 (0.98 to 1.00) |
| DROR | ly150 | ouster | 1.00 (1.00 to 1.00) | 0.24 (0.00 to 0.29) | 1.00 (1.00 to 1.00) |
| DROR | ouster | ly150 | 0.29 (0.12 to 1.00) | 0.03 (0.01 to 0.06) | 0.82 (0.19 to 1.00) |
| DROR | ouster | ouster | 0.14 (0.14 to 1.00) | 0.04 (0.00 to 0.05) | 0.94 (0.82 to 1.00) |
| LIDROR | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| LIDROR | ly150 | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.18 (0.00 to 0.49) |
| LIDROR | ouster | ly150 | 0.18 (0.00 to 0.98) | 0.04 (0.00 to 0.06) | 0.64 (0.00 to 0.88) |
| LIDROR | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.18 (0.00 to 0.48) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | ouster | 0.01 (0.00 to 0.44) | 0.02 (0.00 to 0.02) | 0.01 (0.01 to 0.02) |
| LIDROR, published settings | ouster | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ouster | ouster | 0.01 (0.00 to 0.44) | 0.02 (0.00 to 0.02) | 0.01 (0.01 to 0.02) |
| LIDROR, ranks | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| LIDROR, ranks | ly150 | ouster | 0.14 (0.00 to 1.00) | 0.11 (0.00 to 0.21) | 0.54 (0.07 to 0.98) |
| LIDROR, ranks | ouster | ly150 | 0.18 (0.00 to 0.98) | 0.06 (0.00 to 0.15) | 0.45 (0.00 to 0.66) |
| LIDROR, ranks | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.18 (0.00 to 0.48) |
| boosted trees | ly150 | ly150 | 0.73 (0.68 to 0.94) | 0.83 (0.81 to 0.91) | 0.00 (0.00 to 0.00) |
| boosted trees | ly150 | ouster | 0.78 (0.78 to 1.00) | 0.41 (0.00 to 0.48) | 0.50 (0.02 to 0.68) |
| boosted trees | ouster | ly150 | 0.40 (0.13 to 0.42) | 0.57 (0.23 to 0.59) | 0.00 (0.00 to 0.00) |
| boosted trees | ouster | ouster | 0.06 (0.00 to 0.88) | 0.11 (0.00 to 0.84) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ly150 | ly150 | 0.85 (0.70 to 0.86) | 0.88 (0.54 to 0.91) | 0.07 (0.04 to 0.09) |
| boosted trees, no intensity | ly150 | ouster | 1.00 (1.00 to 1.00) | 0.38 (0.00 to 0.45) | 0.71 (0.36 to 0.80) |
| boosted trees, no intensity | ouster | ly150 | 0.05 (0.03 to 0.13) | 0.09 (0.06 to 0.23) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ouster | ouster | 0.42 (0.00 to 0.84) | 0.58 (0.00 to 0.58) | 0.06 (0.00 to 0.06) |
| boosted trees, ranks | ly150 | ly150 | 0.73 (0.69 to 0.91) | 0.83 (0.81 to 0.90) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ly150 | ouster | 0.81 (0.81 to 1.00) | 0.38 (0.00 to 0.44) | 0.51 (0.02 to 0.69) |
| boosted trees, ranks | ouster | ly150 | 0.34 (0.13 to 0.40) | 0.50 (0.23 to 0.57) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ouster | ouster | 0.06 (0.00 to 0.94) | 0.12 (0.00 to 0.92) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| intensity threshold | ly150 | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.18 (0.00 to 0.49) |
| intensity threshold | ouster | ly150 | 0.80 (0.77 to 0.98) | 0.13 (0.01 to 0.41) | 0.71 (0.31 to 0.88) |
| intensity threshold | ouster | ouster | 0.34 (0.00 to 1.00) | 0.29 (0.00 to 0.39) | 0.22 (0.12 to 0.48) |
| intensity threshold, ranks | ly150 | ly150 | 0.74 (0.69 to 0.98) | 0.14 (0.01 to 0.64) | 0.66 (0.08 to 0.88) |
| intensity threshold, ranks | ly150 | ouster | 0.14 (0.00 to 1.00) | 0.11 (0.00 to 0.21) | 0.54 (0.07 to 0.98) |
| intensity threshold, ranks | ouster | ly150 | 0.78 (0.74 to 0.98) | 0.21 (0.01 to 0.51) | 0.50 (0.21 to 0.66) |
| intensity threshold, ranks | ouster | ouster | 0.34 (0.00 to 1.00) | 0.29 (0.00 to 0.39) | 0.22 (0.12 to 0.48) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ouster | +0.86 (+0.00 to +0.86) | +0.19 (+0.00 to +0.23) | +0.06 (+0.00 to +0.18) |
| DROR | ouster | ly150 | -0.71 (-0.88 to +0.03) | -0.06 (-0.10 to +0.00) | -0.17 (-0.81 to +0.02) |
| LIDROR | ly150 | ouster | -0.00 (-0.00 to +0.00) | -0.00 (-0.00 to +0.00) | -0.00 (-0.01 to +0.02) |
| LIDROR | ouster | ly150 | -0.56 (-0.69 to +0.00) | -0.10 (-0.64 to +0.00) | -0.02 (-0.08 to +0.01) |
| LIDROR, published settings | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ly150 | ouster | +0.14 (+0.00 to +0.14) | +0.11 (-0.00 to +0.21) | +0.36 (+0.07 to +0.50) |
| LIDROR, ranks | ouster | ly150 | -0.56 (-0.69 to +0.00) | -0.07 (-0.64 to +0.09) | -0.21 (-0.37 to -0.08) |
| boosted trees | ly150 | ouster | +0.72 (+0.08 to +1.00) | +0.29 (-0.84 to +0.37) | +0.49 (+0.02 to +0.68) |
| boosted trees | ouster | ly150 | -0.33 (-0.65 to -0.26) | -0.26 (-0.65 to -0.22) | +0.00 (-0.00 to +0.00) |
| boosted trees, no intensity | ly150 | ouster | +0.58 (+0.16 to +1.00) | -0.19 (-0.20 to +0.00) | +0.66 (+0.36 to +0.74) |
| boosted trees, no intensity | ouster | ly150 | -0.80 (-0.83 to -0.58) | -0.79 (-0.85 to -0.32) | -0.07 (-0.09 to -0.04) |
| boosted trees, ranks | ly150 | ouster | +0.74 (+0.03 to +1.00) | +0.26 (-0.92 to +0.32) | +0.51 (+0.02 to +0.69) |
| boosted trees, ranks | ouster | ly150 | -0.39 (-0.63 to -0.36) | -0.33 (-0.64 to -0.32) | +0.00 (+0.00 to +0.00) |
| intensity threshold | ly150 | ouster | -0.34 (-0.34 to +0.00) | -0.29 (-0.39 to +0.00) | -0.04 (-0.12 to +0.02) |
| intensity threshold | ouster | ly150 | +0.06 (-0.00 to +0.08) | -0.00 (-0.23 to +0.00) | +0.05 (-0.03 to +0.22) |
| intensity threshold, ranks | ly150 | ouster | -0.20 (-0.20 to +0.00) | -0.18 (-0.19 to +0.00) | +0.32 (-0.05 to +0.50) |
| intensity threshold, ranks | ouster | ly150 | +0.04 (-0.02 to +0.05) | +0.08 (-0.13 to +0.14) | -0.16 (-0.37 to +0.13) |
| no filter | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Tuned for the best F1

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ly150 | 0.20 (0.01 to 1.00) | 0.04 (0.01 to 0.06) | 0.77 (0.00 to 1.00) |
| DROR | ly150 | ouster | 0.01 (0.01 to 1.00) | 0.01 (0.00 to 0.02) | 0.73 (0.12 to 1.00) |
| DROR | ouster | ly150 | 0.29 (0.12 to 1.00) | 0.03 (0.01 to 0.06) | 0.82 (0.19 to 1.00) |
| DROR | ouster | ouster | 0.14 (0.14 to 1.00) | 0.04 (0.00 to 0.05) | 0.94 (0.82 to 1.00) |
| LIDROR | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| LIDROR | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| LIDROR | ouster | ly150 | 0.18 (0.00 to 0.98) | 0.05 (0.00 to 0.11) | 0.50 (0.00 to 0.73) |
| LIDROR | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.10 (0.00 to 0.28) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | ouster | 0.01 (0.00 to 0.44) | 0.02 (0.00 to 0.02) | 0.01 (0.01 to 0.02) |
| LIDROR, published settings | ouster | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ouster | ouster | 0.01 (0.00 to 0.44) | 0.02 (0.00 to 0.02) | 0.01 (0.01 to 0.02) |
| LIDROR, ranks | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| LIDROR, ranks | ly150 | ouster | 0.14 (0.00 to 0.44) | 0.21 (0.00 to 0.21) | 0.03 (0.01 to 0.07) |
| LIDROR, ranks | ouster | ly150 | 0.18 (0.00 to 0.98) | 0.09 (0.00 to 0.26) | 0.37 (0.00 to 0.55) |
| LIDROR, ranks | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.00) | 0.10 (0.00 to 0.28) |
| boosted trees | ly150 | ly150 | 0.87 (0.84 to 0.97) | 0.90 (0.90 to 0.93) | 0.00 (0.00 to 0.01) |
| boosted trees | ly150 | ouster | 0.98 (0.98 to 1.00) | 0.41 (0.00 to 0.47) | 0.55 (0.06 to 0.72) |
| boosted trees | ouster | ly150 | 0.42 (0.27 to 0.47) | 0.59 (0.38 to 0.64) | 0.01 (0.00 to 0.01) |
| boosted trees | ouster | ouster | 0.06 (0.00 to 0.92) | 0.11 (0.00 to 0.61) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ly150 | ly150 | 0.79 (0.79 to 0.80) | 0.84 (0.43 to 0.88) | 0.12 (0.01 to 0.18) |
| boosted trees, no intensity | ly150 | ouster | 1.00 (1.00 to 1.00) | 0.40 (0.00 to 0.47) | 0.70 (0.32 to 0.87) |
| boosted trees, no intensity | ouster | ly150 | 0.06 (0.03 to 0.20) | 0.12 (0.06 to 0.34) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | ouster | ouster | 0.42 (0.00 to 0.83) | 0.58 (0.00 to 0.58) | 0.06 (0.00 to 0.06) |
| boosted trees, ranks | ly150 | ly150 | 0.84 (0.81 to 0.97) | 0.89 (0.88 to 0.93) | 0.00 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | ouster | 0.98 (0.98 to 1.00) | 0.40 (0.00 to 0.47) | 0.55 (0.05 to 0.72) |
| boosted trees, ranks | ouster | ly150 | 0.36 (0.26 to 0.53) | 0.53 (0.40 to 0.70) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ouster | ouster | 0.06 (0.00 to 1.00) | 0.12 (0.00 to 0.66) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| intensity threshold | ouster | ly150 | 0.80 (0.77 to 0.98) | 0.18 (0.01 to 0.41) | 0.57 (0.31 to 0.73) |
| intensity threshold | ouster | ouster | 0.34 (0.00 to 1.00) | 0.31 (0.00 to 0.39) | 0.14 (0.12 to 0.28) |
| intensity threshold, ranks | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold, ranks | ly150 | ouster | 0.14 (0.00 to 0.44) | 0.21 (0.00 to 0.21) | 0.03 (0.01 to 0.07) |
| intensity threshold, ranks | ouster | ly150 | 0.78 (0.74 to 0.98) | 0.27 (0.02 to 0.51) | 0.42 (0.21 to 0.55) |
| intensity threshold, ranks | ouster | ouster | 0.34 (0.00 to 1.00) | 0.31 (0.00 to 0.39) | 0.14 (0.12 to 0.28) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ly150 | ouster | -0.13 (-0.13 to +0.00) | -0.03 (-0.04 to +0.00) | -0.21 (-0.69 to +0.00) |
| DROR | ouster | ly150 | +0.09 (+0.00 to +0.11) | -0.00 (-0.01 to +0.02) | +0.04 (+0.00 to +0.18) |
| LIDROR | ly150 | ouster | -0.00 (-1.00 to +0.00) | -0.00 (-0.00 to +0.00) | -0.10 (-0.28 to +0.00) |
| LIDROR | ouster | ly150 | -0.55 (-0.69 to +0.03) | -0.64 (-0.88 to -0.59) | +0.47 (-0.08 to +0.72) |
| LIDROR, published settings | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ly150 | ouster | +0.14 (-0.56 to +0.14) | +0.21 (+0.00 to +0.21) | -0.08 (-0.25 to +0.07) |
| LIDROR, ranks | ouster | ly150 | -0.56 (-0.69 to +0.03) | -0.61 (-0.85 to -0.53) | +0.35 (-0.08 to +0.54) |
| boosted trees | ly150 | ouster | +0.92 (+0.06 to +1.00) | +0.29 (-0.61 to +0.36) | +0.55 (+0.05 to +0.72) |
| boosted trees | ouster | ly150 | -0.44 (-0.66 to -0.43) | -0.31 (-0.55 to -0.25) | +0.00 (-0.00 to +0.01) |
| boosted trees, no intensity | ly150 | ouster | +0.58 (+0.17 to +1.00) | -0.18 (-0.18 to +0.00) | +0.65 (+0.32 to +0.81) |
| boosted trees, no intensity | ouster | ly150 | -0.73 (-0.76 to -0.60) | -0.73 (-0.82 to -0.21) | -0.12 (-0.18 to -0.01) |
| boosted trees, ranks | ly150 | ouster | +0.92 (+0.00 to +1.00) | +0.28 (-0.66 to +0.35) | +0.55 (+0.04 to +0.72) |
| boosted trees, ranks | ouster | ly150 | -0.48 (-0.68 to -0.44) | -0.36 (-0.52 to -0.20) | -0.00 (-0.01 to -0.00) |
| intensity threshold | ly150 | ouster | -0.34 (-1.00 to +0.00) | -0.31 (-0.39 to +0.00) | -0.14 (-0.28 to -0.12) |
| intensity threshold | ouster | ly150 | +0.07 (+0.03 to +0.08) | -0.51 (-0.88 to -0.23) | +0.54 (+0.22 to +0.72) |
| intensity threshold, ranks | ly150 | ouster | -0.20 (-0.56 to +0.00) | -0.11 (-0.17 to +0.01) | -0.11 (-0.25 to -0.05) |
| intensity threshold, ranks | ouster | ly150 | +0.04 (+0.02 to +0.05) | -0.42 (-0.85 to -0.13) | +0.39 (+0.13 to +0.54) |
| no filter | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Neighbour filter search

| Method | Goal | Settings on the border of the search |
|---|---|---|
| DROR | recall | 5 of 6 |
| DROR | f1 | 4 of 6 |
| LIDROR | recall | 6 of 6 |
| LIDROR | f1 | 6 of 6 |
| LIDROR, ranks | recall | 6 of 6 |
| LIDROR, ranks | f1 | 6 of 6 |
