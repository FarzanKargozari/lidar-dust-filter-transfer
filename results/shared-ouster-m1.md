# Shared scenes: ouster and m1

Brackets hold 95% intervals from resampling whole sessions.

## Tuned to remove 90% of dust

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | m1 | m1 | 1.00 (1.00 to 1.00) | 0.10 (0.03 to 0.25) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 1.00 (1.00 to 1.00) | 0.23 (0.00 to 0.28) | 1.00 (1.00 to 1.00) |
| DROR | ouster | m1 | 0.33 (0.03 to 1.00) | 0.04 (0.01 to 0.11) | 0.93 (0.35 to 1.00) |
| DROR | ouster | ouster | 0.15 (0.14 to 1.00) | 0.04 (0.00 to 0.05) | 0.95 (0.82 to 1.00) |
| LIDROR | m1 | m1 | 0.70 (0.66 to 0.88) | 0.08 (0.02 to 0.24) | 0.95 (0.89 to 0.99) |
| LIDROR | m1 | ouster | 0.82 (0.82 to 1.00) | 0.48 (0.00 to 0.55) | 0.21 (0.16 to 0.49) |
| LIDROR | ouster | m1 | 0.25 (0.02 to 0.90) | 0.03 (0.02 to 0.11) | 0.87 (0.03 to 0.99) |
| LIDROR | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.03) | 0.19 (0.03 to 0.65) |
| LIDROR, published settings | m1 | m1 | 0.04 (0.00 to 0.15) | 0.04 (0.01 to 0.08) | 0.11 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.01 (0.01 to 0.76) | 0.02 (0.01 to 0.17) | 0.02 (0.01 to 0.10) |
| LIDROR, published settings | ouster | m1 | 0.04 (0.00 to 0.15) | 0.04 (0.01 to 0.08) | 0.11 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.01 (0.01 to 0.76) | 0.02 (0.01 to 0.17) | 0.02 (0.01 to 0.10) |
| LIDROR, ranks | m1 | m1 | 0.70 (0.66 to 0.88) | 0.08 (0.02 to 0.24) | 0.95 (0.89 to 0.99) |
| LIDROR, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.26 (0.00 to 0.32) | 0.82 (0.74 to 0.97) |
| LIDROR, ranks | ouster | m1 | 0.18 (0.01 to 0.55) | 0.04 (0.02 to 0.17) | 0.64 (0.03 to 0.77) |
| LIDROR, ranks | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.03) | 0.19 (0.03 to 0.65) |
| boosted trees | m1 | m1 | 0.89 (0.61 to 0.98) | 0.93 (0.74 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees | m1 | ouster | 0.89 (0.08 to 0.90) | 0.91 (0.02 to 0.91) | 0.05 (0.00 to 0.06) |
| boosted trees | ouster | m1 | 0.21 (0.01 to 0.75) | 0.33 (0.01 to 0.85) | 0.01 (0.00 to 0.02) |
| boosted trees | ouster | ouster | 0.02 (0.02 to 0.94) | 0.04 (0.04 to 0.76) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | m1 | m1 | 0.91 (0.66 to 0.99) | 0.93 (0.77 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | m1 | ouster | 0.91 (0.04 to 0.92) | 0.92 (0.00 to 0.92) | 0.08 (0.00 to 0.11) |
| boosted trees, no intensity | ouster | m1 | 0.22 (0.01 to 0.80) | 0.36 (0.01 to 0.89) | 0.01 (0.00 to 0.02) |
| boosted trees, no intensity | ouster | ouster | 0.06 (0.06 to 0.53) | 0.11 (0.07 to 0.13) | 0.02 (0.00 to 0.02) |
| boosted trees, ranks | m1 | m1 | 0.89 (0.61 to 0.98) | 0.93 (0.74 to 0.98) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | m1 | ouster | 0.89 (0.16 to 0.89) | 0.92 (0.05 to 0.92) | 0.04 (0.00 to 0.05) |
| boosted trees, ranks | ouster | m1 | 0.15 (0.01 to 0.63) | 0.25 (0.01 to 0.77) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ouster | ouster | 0.02 (0.02 to 0.92) | 0.04 (0.04 to 0.62) | 0.00 (0.00 to 0.00) |
| intensity threshold | m1 | m1 | 0.70 (0.66 to 0.88) | 0.08 (0.02 to 0.24) | 0.95 (0.89 to 0.99) |
| intensity threshold | m1 | ouster | 0.82 (0.82 to 1.00) | 0.48 (0.00 to 0.55) | 0.21 (0.16 to 0.49) |
| intensity threshold | ouster | m1 | 0.25 (0.03 to 0.90) | 0.03 (0.02 to 0.11) | 0.89 (0.15 to 0.99) |
| intensity threshold | ouster | ouster | 0.11 (0.11 to 1.00) | 0.11 (0.00 to 0.16) | 0.21 (0.09 to 0.65) |
| intensity threshold, ranks | m1 | m1 | 0.70 (0.66 to 0.88) | 0.08 (0.02 to 0.24) | 0.95 (0.89 to 0.99) |
| intensity threshold, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.26 (0.00 to 0.32) | 0.82 (0.74 to 0.97) |
| intensity threshold, ranks | ouster | m1 | 0.18 (0.02 to 0.55) | 0.04 (0.03 to 0.17) | 0.65 (0.09 to 0.77) |
| intensity threshold, ranks | ouster | ouster | 0.11 (0.11 to 1.00) | 0.11 (0.00 to 0.16) | 0.21 (0.09 to 0.65) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | m1 | ouster | +0.85 (+0.00 to +0.86) | +0.19 (+0.00 to +0.23) | +0.05 (+0.00 to +0.18) |
| DROR | ouster | m1 | -0.66 (-0.97 to +0.00) | -0.06 (-0.24 to +0.00) | -0.07 (-0.65 to +0.00) |
| LIDROR | m1 | ouster | +0.81 (+0.00 to +0.82) | +0.48 (+0.00 to +0.55) | +0.02 (-0.16 to +0.25) |
| LIDROR | ouster | m1 | -0.45 (-0.66 to +0.02) | -0.04 (-0.21 to -0.00) | -0.08 (-0.85 to +0.06) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | m1 | ouster | +0.99 (+0.00 to +0.99) | +0.26 (-0.01 to +0.32) | +0.63 (+0.32 to +0.71) |
| LIDROR, ranks | ouster | m1 | -0.52 (-0.67 to -0.11) | -0.03 (-0.22 to +0.05) | -0.31 (-0.86 to -0.21) |
| boosted trees | m1 | ouster | +0.87 (-0.66 to +0.88) | +0.87 (-0.74 to +0.88) | +0.05 (-0.00 to +0.06) |
| boosted trees | ouster | m1 | -0.68 (-0.96 to -0.05) | -0.60 (-0.96 to -0.04) | +0.01 (+0.00 to +0.02) |
| boosted trees, no intensity | m1 | ouster | +0.86 (-0.49 to +0.86) | +0.81 (-0.07 to +0.81) | +0.06 (+0.00 to +0.10) |
| boosted trees, no intensity | ouster | m1 | -0.69 (-0.97 to -0.01) | -0.57 (-0.96 to -0.00) | +0.01 (-0.00 to +0.01) |
| boosted trees, ranks | m1 | ouster | +0.87 (-0.50 to +0.87) | +0.88 (-0.58 to +0.88) | +0.04 (-0.00 to +0.05) |
| boosted trees, ranks | ouster | m1 | -0.74 (-0.96 to -0.17) | -0.67 (-0.96 to -0.12) | -0.00 (-0.00 to +0.00) |
| intensity threshold | m1 | ouster | +0.71 (+0.00 to +0.71) | +0.37 (+0.00 to +0.39) | +0.00 (-0.16 to +0.19) |
| intensity threshold | ouster | m1 | -0.44 (-0.65 to +0.02) | -0.04 (-0.21 to -0.00) | -0.06 (-0.74 to +0.06) |
| intensity threshold, ranks | m1 | ouster | +0.88 (+0.00 to +0.88) | +0.15 (-0.01 to +0.15) | +0.62 (+0.32 to +0.66) |
| intensity threshold, ranks | ouster | m1 | -0.52 (-0.66 to -0.11) | -0.03 (-0.22 to +0.05) | -0.30 (-0.79 to -0.21) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Tuned for the best F1

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | m1 | m1 | 1.00 (1.00 to 1.00) | 0.10 (0.03 to 0.25) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 1.00 (1.00 to 1.00) | 0.23 (0.00 to 0.28) | 1.00 (1.00 to 1.00) |
| DROR | ouster | m1 | 0.33 (0.03 to 1.00) | 0.04 (0.01 to 0.11) | 0.93 (0.35 to 1.00) |
| DROR | ouster | ouster | 0.15 (0.14 to 1.00) | 0.04 (0.00 to 0.05) | 0.95 (0.82 to 1.00) |
| LIDROR | m1 | m1 | 0.20 (0.01 to 0.79) | 0.06 (0.01 to 0.12) | 0.35 (0.05 to 0.52) |
| LIDROR | m1 | ouster | 0.00 (0.00 to 0.99) | 0.00 (0.00 to 0.04) | 0.04 (0.01 to 0.14) |
| LIDROR | ouster | m1 | 0.24 (0.02 to 0.87) | 0.03 (0.02 to 0.12) | 0.83 (0.03 to 0.98) |
| LIDROR | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.04) | 0.11 (0.02 to 0.47) |
| LIDROR, published settings | m1 | m1 | 0.04 (0.00 to 0.15) | 0.04 (0.01 to 0.08) | 0.11 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.01 (0.01 to 0.76) | 0.02 (0.01 to 0.17) | 0.02 (0.01 to 0.10) |
| LIDROR, published settings | ouster | m1 | 0.04 (0.00 to 0.15) | 0.04 (0.01 to 0.08) | 0.11 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.01 (0.01 to 0.76) | 0.02 (0.01 to 0.17) | 0.02 (0.01 to 0.10) |
| LIDROR, ranks | m1 | m1 | 0.20 (0.01 to 0.79) | 0.06 (0.01 to 0.12) | 0.35 (0.05 to 0.52) |
| LIDROR, ranks | m1 | ouster | 0.03 (0.03 to 0.99) | 0.03 (0.00 to 0.05) | 0.11 (0.04 to 0.41) |
| LIDROR, ranks | ouster | m1 | 0.16 (0.01 to 0.50) | 0.06 (0.02 to 0.19) | 0.46 (0.03 to 0.52) |
| LIDROR, ranks | ouster | ouster | 0.00 (0.00 to 1.00) | 0.00 (0.00 to 0.04) | 0.11 (0.02 to 0.47) |
| boosted trees | m1 | m1 | 0.95 (0.77 to 0.99) | 0.95 (0.83 to 0.98) | 0.01 (0.00 to 0.02) |
| boosted trees | m1 | ouster | 0.91 (0.17 to 0.92) | 0.88 (0.01 to 0.90) | 0.15 (0.00 to 0.18) |
| boosted trees | ouster | m1 | 0.22 (0.01 to 0.77) | 0.20 (0.01 to 0.79) | 0.12 (0.00 to 0.18) |
| boosted trees | ouster | ouster | 0.02 (0.02 to 0.99) | 0.04 (0.04 to 0.53) | 0.00 (0.00 to 0.01) |
| boosted trees, no intensity | m1 | m1 | 0.95 (0.77 to 0.99) | 0.94 (0.81 to 0.98) | 0.02 (0.00 to 0.03) |
| boosted trees, no intensity | m1 | ouster | 0.92 (0.22 to 0.92) | 0.89 (0.01 to 0.92) | 0.21 (0.03 to 0.27) |
| boosted trees, no intensity | ouster | m1 | 0.26 (0.01 to 0.84) | 0.40 (0.01 to 0.90) | 0.03 (0.00 to 0.05) |
| boosted trees, no intensity | ouster | ouster | 0.06 (0.06 to 0.91) | 0.11 (0.05 to 0.19) | 0.05 (0.00 to 0.08) |
| boosted trees, ranks | m1 | m1 | 0.95 (0.78 to 0.99) | 0.95 (0.83 to 0.98) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | m1 | ouster | 0.91 (0.31 to 0.91) | 0.90 (0.01 to 0.92) | 0.11 (0.00 to 0.14) |
| boosted trees, ranks | ouster | m1 | 0.21 (0.01 to 0.72) | 0.29 (0.01 to 0.83) | 0.02 (0.00 to 0.03) |
| boosted trees, ranks | ouster | ouster | 0.02 (0.02 to 0.99) | 0.04 (0.04 to 0.58) | 0.00 (0.00 to 0.01) |
| intensity threshold | m1 | m1 | 0.20 (0.01 to 0.79) | 0.06 (0.01 to 0.12) | 0.35 (0.05 to 0.52) |
| intensity threshold | m1 | ouster | 0.00 (0.00 to 0.99) | 0.00 (0.00 to 0.04) | 0.04 (0.01 to 0.14) |
| intensity threshold | ouster | m1 | 0.25 (0.02 to 0.87) | 0.03 (0.02 to 0.12) | 0.85 (0.15 to 0.98) |
| intensity threshold | ouster | ouster | 0.11 (0.11 to 1.00) | 0.13 (0.00 to 0.17) | 0.13 (0.07 to 0.47) |
| intensity threshold, ranks | m1 | m1 | 0.20 (0.01 to 0.79) | 0.06 (0.01 to 0.12) | 0.35 (0.05 to 0.52) |
| intensity threshold, ranks | m1 | ouster | 0.03 (0.03 to 0.99) | 0.03 (0.00 to 0.05) | 0.11 (0.04 to 0.41) |
| intensity threshold, ranks | ouster | m1 | 0.16 (0.02 to 0.50) | 0.06 (0.03 to 0.19) | 0.47 (0.09 to 0.52) |
| intensity threshold, ranks | ouster | ouster | 0.11 (0.11 to 1.00) | 0.13 (0.00 to 0.17) | 0.13 (0.07 to 0.47) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | m1 | ouster | +0.85 (+0.00 to +0.86) | +0.19 (+0.00 to +0.23) | +0.05 (+0.00 to +0.18) |
| DROR | ouster | m1 | -0.66 (-0.97 to +0.00) | -0.06 (-0.24 to +0.00) | -0.07 (-0.65 to +0.00) |
| LIDROR | m1 | ouster | -0.00 (-0.55 to +0.00) | -0.00 (-0.01 to +0.00) | -0.07 (-0.33 to +0.00) |
| LIDROR | ouster | m1 | +0.04 (-0.00 to +0.19) | -0.03 (-0.04 to +0.02) | +0.48 (-0.04 to +0.73) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | m1 | ouster | +0.03 (-0.15 to +0.03) | +0.03 (-0.02 to +0.05) | -0.00 (-0.10 to +0.14) |
| LIDROR, ranks | ouster | m1 | -0.05 (-0.36 to +0.03) | -0.01 (-0.01 to +0.07) | +0.11 (-0.04 to +0.42) |
| boosted trees | m1 | ouster | +0.90 (-0.27 to +0.90) | +0.85 (-0.48 to +0.87) | +0.14 (-0.00 to +0.17) |
| boosted trees | ouster | m1 | -0.72 (-0.97 to -0.12) | -0.75 (-0.96 to -0.15) | +0.10 (-0.00 to +0.17) |
| boosted trees, no intensity | m1 | ouster | +0.86 (-0.23 to +0.86) | +0.79 (-0.13 to +0.81) | +0.16 (+0.03 to +0.19) |
| boosted trees, no intensity | ouster | m1 | -0.70 (-0.97 to -0.07) | -0.54 (-0.96 to -0.03) | +0.01 (-0.00 to +0.02) |
| boosted trees, ranks | m1 | ouster | +0.89 (-0.26 to +0.89) | +0.86 (-0.47 to +0.88) | +0.11 (-0.00 to +0.13) |
| boosted trees, ranks | ouster | m1 | -0.74 (-0.97 to -0.19) | -0.66 (-0.96 to -0.11) | +0.01 (-0.00 to +0.02) |
| intensity threshold | m1 | ouster | -0.11 (-0.55 to +0.00) | -0.13 (-0.16 to +0.00) | -0.09 (-0.33 to -0.05) |
| intensity threshold | ouster | m1 | +0.04 (+0.00 to +0.19) | -0.03 (-0.04 to +0.02) | +0.49 (+0.08 to +0.73) |
| intensity threshold, ranks | m1 | ouster | -0.08 (-0.15 to +0.00) | -0.10 (-0.12 to +0.00) | -0.02 (-0.14 to +0.09) |
| intensity threshold, ranks | ouster | m1 | -0.05 (-0.35 to +0.03) | -0.00 (-0.01 to +0.07) | +0.12 (-0.00 to +0.42) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Neighbour filter search

| Method | Goal | Settings on the border of the search |
|---|---|---|
| DROR | recall | 7 of 8 |
| DROR | f1 | 7 of 8 |
| LIDROR | recall | 8 of 8 |
| LIDROR | f1 | 8 of 8 |
| LIDROR, ranks | recall | 8 of 8 |
| LIDROR, ranks | f1 | 8 of 8 |
