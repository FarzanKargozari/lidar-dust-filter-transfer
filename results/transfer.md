# Transfer study

Brackets hold 95% intervals from resampling whole sessions.

## Tuned to remove 90% of dust

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls128 | 0.94 (0.85 to 0.98) | 0.32 (0.15 to 0.47) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | ls64 | 0.77 (0.67 to 0.97) | 0.29 (0.15 to 0.44) | 0.77 (0.43 to 0.97) |
| DROR | ls128 | m1 | 0.36 (0.14 to 0.95) | 0.04 (0.03 to 0.08) | 0.92 (0.73 to 1.00) |
| DROR | ls128 | ouster | 0.85 (0.83 to 1.00) | 0.18 (0.00 to 0.23) | 1.00 (0.99 to 1.00) |
| DROR | ls64 | ls128 | 0.99 (0.96 to 1.00) | 0.32 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ls64 | 0.95 (0.92 to 0.97) | 0.35 (0.17 to 0.54) | 0.85 (0.69 to 0.95) |
| DROR | ls64 | m1 | 0.44 (0.25 to 0.98) | 0.04 (0.03 to 0.09) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ouster | 0.91 (0.82 to 1.00) | 0.19 (0.00 to 0.25) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls128 | 0.96 (0.89 to 0.99) | 0.32 (0.15 to 0.47) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls64 | 0.99 (0.97 to 1.00) | 0.34 (0.15 to 0.54) | 0.93 (0.84 to 1.00) |
| DROR | m1 | m1 | 0.45 (0.17 to 1.00) | 0.05 (0.03 to 0.11) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 0.87 (0.83 to 1.00) | 0.18 (0.00 to 0.23) | 1.00 (1.00 to 1.00) |
| DROR | ouster | ls128 | 0.21 (0.04 to 0.73) | 0.10 (0.04 to 0.16) | 0.41 (0.07 to 0.93) |
| DROR | ouster | ls64 | 0.70 (0.15 to 0.97) | 0.33 (0.07 to 0.54) | 0.57 (0.02 to 1.00) |
| DROR | ouster | m1 | 0.23 (0.05 to 1.00) | 0.05 (0.02 to 0.11) | 0.40 (0.11 to 1.00) |
| DROR | ouster | ouster | 0.27 (0.07 to 1.00) | 0.07 (0.00 to 0.19) | 0.44 (0.30 to 0.74) |
| LIDROR | ls128 | ls128 | 0.84 (0.78 to 0.93) | 0.35 (0.17 to 0.47) | 0.95 (0.91 to 0.96) |
| LIDROR | ls128 | ls64 | 0.73 (0.60 to 0.98) | 0.29 (0.15 to 0.46) | 0.78 (0.30 to 0.99) |
| LIDROR | ls128 | m1 | 0.81 (0.57 to 0.87) | 0.09 (0.03 to 0.25) | 0.69 (0.13 to 0.96) |
| LIDROR | ls128 | ouster | 0.97 (0.68 to 0.98) | 0.35 (0.00 to 0.42) | 0.42 (0.35 to 0.47) |
| LIDROR | ls64 | ls128 | 0.78 (0.74 to 0.91) | 0.37 (0.23 to 0.50) | 0.63 (0.29 to 0.84) |
| LIDROR | ls64 | ls64 | 0.87 (0.83 to 0.94) | 0.37 (0.19 to 0.53) | 0.68 (0.52 to 0.88) |
| LIDROR | ls64 | m1 | 0.28 (0.15 to 0.66) | 0.04 (0.02 to 0.10) | 0.93 (0.75 to 0.98) |
| LIDROR | ls64 | ouster | 0.52 (0.06 to 0.94) | 0.36 (0.01 to 0.49) | 0.21 (0.17 to 0.24) |
| LIDROR | m1 | ls128 | 0.77 (0.72 to 0.93) | 0.33 (0.18 to 0.45) | 0.77 (0.61 to 0.83) |
| LIDROR | m1 | ls64 | 0.88 (0.85 to 0.94) | 0.34 (0.17 to 0.52) | 0.82 (0.73 to 0.88) |
| LIDROR | m1 | m1 | 0.69 (0.64 to 0.91) | 0.07 (0.03 to 0.21) | 0.96 (0.88 to 0.98) |
| LIDROR | m1 | ouster | 0.81 (0.78 to 0.94) | 0.44 (0.01 to 0.53) | 0.18 (0.14 to 0.29) |
| LIDROR | ouster | ls128 | 0.20 (0.06 to 0.63) | 0.12 (0.06 to 0.17) | 0.36 (0.07 to 0.81) |
| LIDROR | ouster | ls64 | 0.62 (0.19 to 0.85) | 0.32 (0.08 to 0.51) | 0.50 (0.05 to 0.89) |
| LIDROR | ouster | m1 | 0.21 (0.04 to 0.91) | 0.05 (0.01 to 0.11) | 0.39 (0.11 to 0.95) |
| LIDROR | ouster | ouster | 0.30 (0.13 to 0.95) | 0.17 (0.01 to 0.35) | 0.23 (0.18 to 0.34) |
| LIDROR, published settings | ls128 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls128 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls128 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls128 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ls64 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls64 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls64 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls64 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | m1 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | m1 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | m1 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ouster | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ouster | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ouster | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, ranks | ls128 | ls128 | 0.84 (0.78 to 0.93) | 0.35 (0.17 to 0.47) | 0.95 (0.91 to 0.96) |
| LIDROR, ranks | ls128 | ls64 | 0.67 (0.52 to 0.95) | 0.28 (0.15 to 0.46) | 0.71 (0.20 to 0.94) |
| LIDROR, ranks | ls128 | m1 | 0.71 (0.63 to 0.82) | 0.08 (0.03 to 0.25) | 0.78 (0.42 to 0.96) |
| LIDROR, ranks | ls128 | ouster | 0.99 (0.87 to 1.00) | 0.25 (0.00 to 0.30) | 0.73 (0.63 to 0.77) |
| LIDROR, ranks | ls64 | ls128 | 0.84 (0.79 to 0.94) | 0.35 (0.20 to 0.48) | 0.76 (0.47 to 0.95) |
| LIDROR, ranks | ls64 | ls64 | 0.87 (0.83 to 0.94) | 0.37 (0.19 to 0.53) | 0.68 (0.52 to 0.88) |
| LIDROR, ranks | ls64 | m1 | 0.36 (0.22 to 0.75) | 0.04 (0.03 to 0.15) | 0.93 (0.82 to 0.97) |
| LIDROR, ranks | ls64 | ouster | 0.96 (0.95 to 1.00) | 0.26 (0.00 to 0.34) | 0.72 (0.64 to 0.76) |
| LIDROR, ranks | m1 | ls128 | 0.86 (0.80 to 0.99) | 0.31 (0.16 to 0.45) | 0.95 (0.89 to 0.96) |
| LIDROR, ranks | m1 | ls64 | 0.92 (0.90 to 0.97) | 0.34 (0.17 to 0.51) | 0.92 (0.88 to 0.97) |
| LIDROR, ranks | m1 | m1 | 0.69 (0.64 to 0.91) | 0.07 (0.03 to 0.21) | 0.96 (0.88 to 0.98) |
| LIDROR, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.23 (0.00 to 0.31) | 0.77 (0.72 to 0.83) |
| LIDROR, ranks | ouster | ls128 | 0.19 (0.05 to 0.60) | 0.19 (0.08 to 0.30) | 0.19 (0.02 to 0.44) |
| LIDROR, ranks | ouster | ls64 | 0.55 (0.17 to 0.75) | 0.43 (0.13 to 0.66) | 0.24 (0.03 to 0.44) |
| LIDROR, ranks | ouster | m1 | 0.15 (0.03 to 0.71) | 0.07 (0.02 to 0.24) | 0.25 (0.08 to 0.59) |
| LIDROR, ranks | ouster | ouster | 0.30 (0.13 to 0.95) | 0.17 (0.01 to 0.35) | 0.23 (0.18 to 0.34) |
| boosted trees | ls128 | ls128 | 0.90 (0.81 to 0.93) | 0.93 (0.88 to 0.95) | 0.12 (0.01 to 0.34) |
| boosted trees | ls128 | ls64 | 0.90 (0.77 to 0.97) | 0.84 (0.62 to 0.93) | 0.49 (0.31 to 0.74) |
| boosted trees | ls128 | m1 | 0.98 (0.84 to 1.00) | 0.86 (0.70 to 0.93) | 0.10 (0.01 to 0.24) |
| boosted trees | ls128 | ouster | 0.97 (0.74 to 0.97) | 0.58 (0.01 to 0.71) | 0.54 (0.38 to 0.64) |
| boosted trees | ls64 | ls128 | 0.85 (0.80 to 0.90) | 0.85 (0.75 to 0.89) | 0.18 (0.01 to 0.53) |
| boosted trees | ls64 | ls64 | 0.95 (0.86 to 0.99) | 0.86 (0.72 to 0.91) | 0.38 (0.24 to 0.66) |
| boosted trees | ls64 | m1 | 0.47 (0.37 to 0.73) | 0.52 (0.48 to 0.63) | 0.17 (0.02 to 0.44) |
| boosted trees | ls64 | ouster | 0.86 (0.81 to 0.97) | 0.37 (0.00 to 0.50) | 0.34 (0.30 to 0.45) |
| boosted trees | m1 | ls128 | 0.64 (0.41 to 0.83) | 0.75 (0.57 to 0.86) | 0.20 (0.00 to 0.59) |
| boosted trees | m1 | ls64 | 0.78 (0.41 to 0.91) | 0.80 (0.49 to 0.88) | 0.25 (0.06 to 0.56) |
| boosted trees | m1 | m1 | 0.93 (0.58 to 0.99) | 0.78 (0.47 to 0.96) | 0.24 (0.01 to 0.38) |
| boosted trees | m1 | ouster | 0.91 (0.65 to 0.94) | 0.74 (0.01 to 0.86) | 0.49 (0.23 to 0.63) |
| boosted trees | ouster | ls128 | 0.84 (0.66 to 0.97) | 0.61 (0.37 to 0.73) | 0.43 (0.12 to 0.76) |
| boosted trees | ouster | ls64 | 0.69 (0.56 to 0.95) | 0.55 (0.32 to 0.69) | 0.54 (0.24 to 0.85) |
| boosted trees | ouster | m1 | 0.91 (0.65 to 0.96) | 0.21 (0.07 to 0.57) | 0.37 (0.00 to 0.61) |
| boosted trees | ouster | ouster | 0.96 (0.50 to 0.98) | 0.72 (0.01 to 0.85) | 0.60 (0.17 to 0.81) |
| boosted trees, no intensity | ls128 | ls128 | 0.89 (0.70 to 0.94) | 0.89 (0.74 to 0.94) | 0.25 (0.03 to 0.68) |
| boosted trees, no intensity | ls128 | ls64 | 0.89 (0.71 to 0.97) | 0.74 (0.42 to 0.88) | 0.61 (0.47 to 0.80) |
| boosted trees, no intensity | ls128 | m1 | 0.99 (0.95 to 1.00) | 0.62 (0.38 to 0.74) | 0.40 (0.13 to 0.66) |
| boosted trees, no intensity | ls128 | ouster | 0.99 (0.85 to 0.99) | 0.54 (0.01 to 0.63) | 0.70 (0.62 to 0.75) |
| boosted trees, no intensity | ls64 | ls128 | 0.79 (0.55 to 0.89) | 0.79 (0.59 to 0.87) | 0.21 (0.02 to 0.59) |
| boosted trees, no intensity | ls64 | ls64 | 0.93 (0.79 to 0.98) | 0.81 (0.59 to 0.89) | 0.52 (0.33 to 0.67) |
| boosted trees, no intensity | ls64 | m1 | 0.72 (0.63 to 0.94) | 0.60 (0.41 to 0.68) | 0.33 (0.03 to 0.57) |
| boosted trees, no intensity | ls64 | ouster | 0.99 (0.94 to 1.00) | 0.44 (0.01 to 0.61) | 0.55 (0.48 to 0.69) |
| boosted trees, no intensity | m1 | ls128 | 0.61 (0.36 to 0.79) | 0.73 (0.51 to 0.85) | 0.20 (0.00 to 0.61) |
| boosted trees, no intensity | m1 | ls64 | 0.75 (0.36 to 0.88) | 0.81 (0.47 to 0.88) | 0.23 (0.07 to 0.52) |
| boosted trees, no intensity | m1 | m1 | 0.93 (0.60 to 0.99) | 0.82 (0.54 to 0.96) | 0.19 (0.00 to 0.30) |
| boosted trees, no intensity | m1 | ouster | 0.92 (0.62 to 0.94) | 0.80 (0.02 to 0.88) | 0.56 (0.29 to 0.70) |
| boosted trees, no intensity | ouster | ls128 | 0.78 (0.34 to 0.93) | 0.67 (0.28 to 0.79) | 0.50 (0.26 to 0.78) |
| boosted trees, no intensity | ouster | ls64 | 0.37 (0.13 to 0.84) | 0.43 (0.20 to 0.66) | 0.36 (0.10 to 0.69) |
| boosted trees, no intensity | ouster | m1 | 0.83 (0.23 to 0.97) | 0.21 (0.07 to 0.62) | 0.27 (0.00 to 0.45) |
| boosted trees, no intensity | ouster | ouster | 0.98 (0.43 to 1.00) | 0.46 (0.01 to 0.52) | 0.72 (0.45 to 0.84) |
| boosted trees, ranks | ls128 | ls128 | 0.91 (0.83 to 0.93) | 0.93 (0.88 to 0.95) | 0.14 (0.01 to 0.41) |
| boosted trees, ranks | ls128 | ls64 | 0.89 (0.73 to 0.96) | 0.83 (0.61 to 0.92) | 0.46 (0.30 to 0.73) |
| boosted trees, ranks | ls128 | m1 | 0.99 (0.93 to 1.00) | 0.66 (0.39 to 0.86) | 0.36 (0.09 to 0.61) |
| boosted trees, ranks | ls128 | ouster | 0.98 (0.92 to 0.98) | 0.68 (0.02 to 0.77) | 0.52 (0.36 to 0.63) |
| boosted trees, ranks | ls64 | ls128 | 0.86 (0.79 to 0.94) | 0.81 (0.66 to 0.88) | 0.21 (0.02 to 0.58) |
| boosted trees, ranks | ls64 | ls64 | 0.96 (0.86 to 0.99) | 0.86 (0.72 to 0.90) | 0.37 (0.21 to 0.67) |
| boosted trees, ranks | ls64 | m1 | 0.67 (0.56 to 0.92) | 0.41 (0.24 to 0.66) | 0.46 (0.07 to 0.64) |
| boosted trees, ranks | ls64 | ouster | 0.95 (0.94 to 0.99) | 0.54 (0.01 to 0.78) | 0.45 (0.27 to 0.59) |
| boosted trees, ranks | m1 | ls128 | 0.59 (0.38 to 0.76) | 0.72 (0.54 to 0.83) | 0.19 (0.00 to 0.59) |
| boosted trees, ranks | m1 | ls64 | 0.76 (0.39 to 0.88) | 0.82 (0.51 to 0.89) | 0.22 (0.05 to 0.52) |
| boosted trees, ranks | m1 | m1 | 0.93 (0.58 to 0.99) | 0.78 (0.47 to 0.97) | 0.24 (0.01 to 0.39) |
| boosted trees, ranks | m1 | ouster | 0.93 (0.75 to 0.94) | 0.84 (0.03 to 0.91) | 0.45 (0.20 to 0.58) |
| boosted trees, ranks | ouster | ls128 | 0.78 (0.55 to 0.91) | 0.75 (0.54 to 0.80) | 0.35 (0.02 to 0.74) |
| boosted trees, ranks | ouster | ls64 | 0.51 (0.33 to 0.87) | 0.58 (0.46 to 0.72) | 0.28 (0.04 to 0.63) |
| boosted trees, ranks | ouster | m1 | 0.85 (0.39 to 0.95) | 0.24 (0.08 to 0.78) | 0.28 (0.00 to 0.45) |
| boosted trees, ranks | ouster | ouster | 0.96 (0.49 to 0.98) | 0.70 (0.01 to 0.83) | 0.60 (0.18 to 0.81) |
| intensity threshold | ls128 | ls128 | 0.85 (0.81 to 0.94) | 0.35 (0.17 to 0.48) | 0.95 (0.91 to 0.96) |
| intensity threshold | ls128 | ls64 | 0.86 (0.79 to 0.99) | 0.32 (0.16 to 0.54) | 0.85 (0.52 to 0.99) |
| intensity threshold | ls128 | m1 | 0.81 (0.60 to 0.88) | 0.09 (0.03 to 0.26) | 0.70 (0.13 to 0.96) |
| intensity threshold | ls128 | ouster | 0.97 (0.68 to 0.98) | 0.35 (0.00 to 0.42) | 0.42 (0.35 to 0.47) |
| intensity threshold | ls64 | ls128 | 0.78 (0.74 to 0.92) | 0.38 (0.23 to 0.50) | 0.63 (0.29 to 0.84) |
| intensity threshold | ls64 | ls64 | 0.87 (0.84 to 0.94) | 0.37 (0.19 to 0.54) | 0.71 (0.55 to 0.88) |
| intensity threshold | ls64 | m1 | 0.52 (0.28 to 0.69) | 0.07 (0.02 to 0.24) | 0.93 (0.75 to 0.98) |
| intensity threshold | ls64 | ouster | 0.52 (0.06 to 0.94) | 0.37 (0.01 to 0.49) | 0.21 (0.17 to 0.24) |
| intensity threshold | m1 | ls128 | 0.77 (0.72 to 0.93) | 0.33 (0.18 to 0.45) | 0.77 (0.61 to 0.83) |
| intensity threshold | m1 | ls64 | 0.88 (0.85 to 0.94) | 0.34 (0.17 to 0.52) | 0.82 (0.73 to 0.88) |
| intensity threshold | m1 | m1 | 0.69 (0.64 to 0.91) | 0.07 (0.03 to 0.21) | 0.96 (0.88 to 0.98) |
| intensity threshold | m1 | ouster | 0.81 (0.78 to 0.94) | 0.44 (0.01 to 0.53) | 0.18 (0.14 to 0.29) |
| intensity threshold | ouster | ls128 | 0.81 (0.76 to 0.94) | 0.32 (0.16 to 0.45) | 0.88 (0.75 to 0.92) |
| intensity threshold | ouster | ls64 | 0.90 (0.86 to 0.97) | 0.33 (0.16 to 0.51) | 0.88 (0.77 to 0.96) |
| intensity threshold | ouster | m1 | 0.69 (0.64 to 0.92) | 0.07 (0.03 to 0.21) | 0.96 (0.88 to 0.98) |
| intensity threshold | ouster | ouster | 0.82 (0.78 to 0.95) | 0.40 (0.01 to 0.51) | 0.31 (0.28 to 0.39) |
| intensity threshold, ranks | ls128 | ls128 | 0.85 (0.81 to 0.94) | 0.35 (0.17 to 0.48) | 0.95 (0.91 to 0.96) |
| intensity threshold, ranks | ls128 | ls64 | 0.76 (0.66 to 0.97) | 0.32 (0.16 to 0.53) | 0.74 (0.26 to 0.95) |
| intensity threshold, ranks | ls128 | m1 | 0.73 (0.67 to 0.86) | 0.09 (0.03 to 0.26) | 0.80 (0.46 to 0.96) |
| intensity threshold, ranks | ls128 | ouster | 0.99 (0.87 to 1.00) | 0.25 (0.00 to 0.30) | 0.73 (0.63 to 0.77) |
| intensity threshold, ranks | ls64 | ls128 | 0.84 (0.79 to 0.95) | 0.35 (0.20 to 0.48) | 0.76 (0.47 to 0.95) |
| intensity threshold, ranks | ls64 | ls64 | 0.87 (0.84 to 0.94) | 0.37 (0.19 to 0.54) | 0.71 (0.55 to 0.88) |
| intensity threshold, ranks | ls64 | m1 | 0.63 (0.58 to 0.77) | 0.08 (0.03 to 0.24) | 0.93 (0.82 to 0.97) |
| intensity threshold, ranks | ls64 | ouster | 0.98 (0.95 to 1.00) | 0.26 (0.00 to 0.35) | 0.72 (0.64 to 0.76) |
| intensity threshold, ranks | m1 | ls128 | 0.86 (0.80 to 0.99) | 0.31 (0.16 to 0.45) | 0.95 (0.89 to 0.96) |
| intensity threshold, ranks | m1 | ls64 | 0.92 (0.90 to 0.97) | 0.34 (0.17 to 0.51) | 0.92 (0.88 to 0.97) |
| intensity threshold, ranks | m1 | m1 | 0.69 (0.64 to 0.91) | 0.07 (0.03 to 0.21) | 0.96 (0.88 to 0.98) |
| intensity threshold, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.23 (0.00 to 0.31) | 0.77 (0.72 to 0.83) |
| intensity threshold, ranks | ouster | ls128 | 0.74 (0.69 to 0.88) | 0.50 (0.30 to 0.66) | 0.52 (0.26 to 0.67) |
| intensity threshold, ranks | ouster | ls64 | 0.80 (0.76 to 0.88) | 0.52 (0.30 to 0.68) | 0.40 (0.30 to 0.57) |
| intensity threshold, ranks | ouster | m1 | 0.44 (0.35 to 0.71) | 0.09 (0.04 to 0.27) | 0.70 (0.36 to 0.83) |
| intensity threshold, ranks | ouster | ouster | 0.82 (0.78 to 0.95) | 0.40 (0.01 to 0.51) | 0.31 (0.28 to 0.39) |
| no filter | ls128 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls64 | -0.18 (-0.27 to +0.03) | -0.06 (-0.11 to -0.00) | -0.08 (-0.27 to +0.10) |
| DROR | ls128 | m1 | -0.09 (-0.46 to -0.01) | -0.01 (-0.05 to -0.00) | -0.08 (-0.27 to -0.00) |
| DROR | ls128 | ouster | +0.58 (-0.07 to +0.76) | +0.10 (-0.02 to +0.18) | +0.56 (+0.25 to +0.70) |
| DROR | ls64 | ls128 | +0.04 (+0.01 to +0.11) | +0.01 (+0.00 to +0.02) | +0.00 (+0.00 to +0.00) |
| DROR | ls64 | m1 | -0.01 (-0.43 to +0.10) | -0.00 (-0.05 to +0.02) | -0.00 (-0.00 to +0.00) |
| DROR | ls64 | ouster | +0.64 (-0.18 to +0.87) | +0.11 (-0.04 to +0.21) | +0.56 (+0.26 to +0.70) |
| DROR | m1 | ls128 | +0.02 (+0.00 to +0.06) | -0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | m1 | ls64 | +0.04 (-0.00 to +0.07) | -0.02 (-0.06 to +0.01) | +0.08 (-0.11 to +0.28) |
| DROR | m1 | ouster | +0.60 (+0.00 to +0.76) | +0.11 (-0.01 to +0.18) | +0.56 (+0.26 to +0.70) |
| DROR | ouster | ls128 | -0.74 (-0.92 to -0.16) | -0.21 (-0.42 to -0.02) | -0.59 (-0.93 to -0.07) |
| DROR | ouster | ls64 | -0.25 (-0.81 to +0.04) | -0.02 (-0.19 to +0.08) | -0.29 (-0.92 to +0.25) |
| DROR | ouster | m1 | -0.23 (-0.72 to -0.00) | +0.00 (-0.02 to +0.02) | -0.60 (-0.89 to +0.00) |
| LIDROR | ls128 | ls64 | -0.13 (-0.23 to +0.06) | -0.08 (-0.12 to -0.03) | +0.10 (-0.31 to +0.41) |
| LIDROR | ls128 | m1 | +0.12 (-0.26 to +0.21) | +0.01 (-0.00 to +0.11) | -0.26 (-0.81 to -0.00) |
| LIDROR | ls128 | ouster | +0.66 (-0.17 to +0.84) | +0.18 (-0.07 to +0.31) | +0.19 (+0.06 to +0.24) |
| LIDROR | ls64 | ls128 | -0.06 (-0.10 to +0.04) | +0.03 (-0.08 to +0.16) | -0.32 (-0.63 to -0.12) |
| LIDROR | ls64 | m1 | -0.41 (-0.63 to -0.07) | -0.04 (-0.13 to -0.00) | -0.03 (-0.12 to -0.00) |
| LIDROR | ls64 | ouster | +0.21 (-0.90 to +0.51) | +0.19 (-0.30 to +0.38) | -0.02 (-0.15 to +0.03) |
| LIDROR | m1 | ls128 | -0.06 (-0.13 to +0.05) | -0.01 (-0.10 to +0.05) | -0.18 (-0.32 to -0.11) |
| LIDROR | m1 | ls64 | +0.02 (-0.01 to +0.05) | -0.02 (-0.07 to +0.01) | +0.15 (-0.00 to +0.29) |
| LIDROR | m1 | ouster | +0.50 (-0.06 to +0.65) | +0.27 (+0.00 to +0.41) | -0.04 (-0.08 to -0.02) |
| LIDROR | ouster | ls128 | -0.63 (-0.82 to -0.19) | -0.23 (-0.38 to -0.05) | -0.59 (-0.89 to -0.11) |
| LIDROR | ouster | ls64 | -0.24 (-0.75 to +0.02) | -0.05 (-0.21 to +0.04) | -0.18 (-0.83 to +0.37) |
| LIDROR | ouster | m1 | -0.48 (-0.60 to +0.00) | -0.03 (-0.16 to +0.02) | -0.57 (-0.86 to +0.00) |
| LIDROR, published settings | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ls128 | ls64 | -0.20 (-0.31 to +0.04) | -0.08 (-0.13 to -0.02) | +0.04 (-0.40 to +0.37) |
| LIDROR, ranks | ls128 | m1 | +0.02 (-0.18 to +0.07) | +0.01 (-0.00 to +0.10) | -0.17 (-0.52 to -0.01) |
| LIDROR, ranks | ls128 | ouster | +0.69 (+0.01 to +0.86) | +0.07 (-0.14 to +0.19) | +0.50 (+0.33 to +0.57) |
| LIDROR, ranks | ls64 | ls128 | +0.00 (-0.05 to +0.08) | +0.01 (-0.10 to +0.12) | -0.18 (-0.46 to -0.01) |
| LIDROR, ranks | ls64 | m1 | -0.33 (-0.44 to -0.03) | -0.03 (-0.12 to +0.03) | -0.03 (-0.08 to -0.00) |
| LIDROR, ranks | ls64 | ouster | +0.66 (-0.01 to +0.84) | +0.09 (-0.10 to +0.20) | +0.49 (+0.31 to +0.57) |
| LIDROR, ranks | m1 | ls128 | +0.03 (-0.03 to +0.16) | -0.04 (-0.11 to +0.01) | -0.00 (-0.02 to +0.01) |
| LIDROR, ranks | m1 | ls64 | +0.06 (+0.01 to +0.09) | -0.03 (-0.07 to +0.00) | +0.24 (+0.01 to +0.44) |
| LIDROR, ranks | m1 | ouster | +0.68 (+0.05 to +0.86) | +0.06 (-0.17 to +0.19) | +0.54 (+0.45 to +0.60) |
| LIDROR, ranks | ouster | ls128 | -0.64 (-0.83 to -0.22) | -0.15 (-0.35 to +0.06) | -0.76 (-0.93 to -0.48) |
| LIDROR, ranks | ouster | ls64 | -0.32 (-0.77 to -0.09) | +0.07 (-0.16 to +0.19) | -0.44 (-0.85 to -0.08) |
| LIDROR, ranks | ouster | m1 | -0.54 (-0.61 to -0.20) | -0.01 (-0.14 to +0.13) | -0.71 (-0.89 to -0.35) |
| boosted trees | ls128 | ls64 | -0.05 (-0.11 to -0.02) | -0.02 (-0.11 to +0.02) | +0.11 (+0.07 to +0.17) |
| boosted trees | ls128 | m1 | +0.05 (+0.01 to +0.28) | +0.09 (-0.06 to +0.26) | -0.14 (-0.34 to +0.21) |
| boosted trees | ls128 | ouster | +0.01 (-0.02 to +0.35) | -0.13 (-0.31 to +0.07) | -0.05 (-0.21 to +0.26) |
| boosted trees | ls64 | ls128 | -0.05 (-0.08 to +0.02) | -0.09 (-0.15 to -0.04) | +0.06 (-0.02 to +0.19) |
| boosted trees | ls64 | m1 | -0.46 (-0.60 to +0.11) | -0.26 (-0.46 to +0.05) | -0.07 (-0.32 to +0.42) |
| boosted trees | ls64 | ouster | -0.10 (-0.16 to +0.38) | -0.35 (-0.48 to -0.00) | -0.25 (-0.49 to +0.22) |
| boosted trees | m1 | ls128 | -0.26 (-0.45 to -0.07) | -0.18 (-0.34 to -0.07) | +0.08 (-0.03 to +0.25) |
| boosted trees | m1 | ls64 | -0.17 (-0.48 to -0.07) | -0.06 (-0.28 to +0.00) | -0.12 (-0.20 to +0.03) |
| boosted trees | m1 | ouster | -0.05 (-0.08 to +0.18) | +0.02 (-0.14 to +0.17) | -0.10 (-0.20 to +0.08) |
| boosted trees | ouster | ls128 | -0.06 (-0.24 to +0.11) | -0.33 (-0.52 to -0.20) | +0.32 (+0.10 to +0.44) |
| boosted trees | ouster | ls64 | -0.27 (-0.43 to +0.05) | -0.32 (-0.42 to -0.20) | +0.16 (-0.37 to +0.56) |
| boosted trees | ouster | m1 | -0.02 (-0.13 to +0.15) | -0.57 (-0.59 to -0.17) | +0.14 (-0.02 to +0.23) |
| boosted trees, no intensity | ls128 | ls64 | -0.04 (-0.10 to -0.01) | -0.07 (-0.17 to +0.00) | +0.09 (-0.06 to +0.22) |
| boosted trees, no intensity | ls128 | m1 | +0.06 (+0.01 to +0.37) | -0.20 (-0.36 to -0.05) | +0.21 (+0.01 to +0.65) |
| boosted trees, no intensity | ls128 | ouster | +0.01 (-0.01 to +0.46) | +0.09 (-0.04 to +0.15) | -0.01 (-0.12 to +0.23) |
| boosted trees, no intensity | ls64 | ls128 | -0.10 (-0.21 to -0.01) | -0.10 (-0.17 to -0.05) | -0.04 (-0.13 to +0.00) |
| boosted trees, no intensity | ls64 | m1 | -0.21 (-0.34 to +0.30) | -0.22 (-0.41 to +0.01) | +0.15 (-0.03 to +0.56) |
| boosted trees, no intensity | ls64 | ouster | +0.01 (-0.01 to +0.55) | -0.02 (-0.19 to +0.12) | -0.17 (-0.32 to +0.19) |
| boosted trees, no intensity | m1 | ls128 | -0.28 (-0.44 to -0.12) | -0.16 (-0.31 to -0.06) | -0.05 (-0.17 to -0.01) |
| boosted trees, no intensity | m1 | ls64 | -0.18 (-0.46 to -0.08) | -0.00 (-0.17 to +0.06) | -0.29 (-0.55 to -0.01) |
| boosted trees, no intensity | m1 | ouster | -0.06 (-0.09 to +0.21) | +0.34 (+0.01 to +0.39) | -0.15 (-0.23 to -0.06) |
| boosted trees, no intensity | ouster | ls128 | -0.10 (-0.49 to +0.06) | -0.22 (-0.50 to -0.13) | +0.26 (-0.00 to +0.36) |
| boosted trees, no intensity | ouster | ls64 | -0.56 (-0.85 to -0.00) | -0.38 (-0.65 to -0.06) | -0.16 (-0.56 to +0.35) |
| boosted trees, no intensity | ouster | m1 | -0.10 (-0.51 to -0.00) | -0.60 (-0.65 to -0.32) | +0.09 (-0.01 to +0.15) |
| boosted trees, ranks | ls128 | ls64 | -0.07 (-0.15 to -0.03) | -0.02 (-0.13 to +0.02) | +0.09 (+0.06 to +0.10) |
| boosted trees, ranks | ls128 | m1 | +0.06 (+0.01 to +0.35) | -0.12 (-0.20 to +0.01) | +0.12 (-0.11 to +0.60) |
| boosted trees, ranks | ls128 | ouster | +0.01 (-0.00 to +0.48) | -0.02 (-0.16 to +0.13) | -0.07 (-0.23 to +0.24) |
| boosted trees, ranks | ls64 | ls128 | -0.04 (-0.11 to +0.05) | -0.13 (-0.24 to -0.05) | +0.07 (+0.00 to +0.17) |
| boosted trees, ranks | ls64 | m1 | -0.26 (-0.41 to +0.27) | -0.37 (-0.43 to -0.15) | +0.22 (+0.05 to +0.62) |
| boosted trees, ranks | ls64 | ouster | -0.02 (-0.04 to +0.50) | -0.16 (-0.37 to +0.02) | -0.15 (-0.31 to +0.20) |
| boosted trees, ranks | m1 | ls128 | -0.32 (-0.48 to -0.16) | -0.21 (-0.36 to -0.10) | +0.05 (-0.02 to +0.17) |
| boosted trees, ranks | m1 | ls64 | -0.20 (-0.49 to -0.10) | -0.04 (-0.26 to +0.02) | -0.15 (-0.17 to -0.09) |
| boosted trees, ranks | m1 | ouster | -0.04 (-0.04 to +0.28) | +0.14 (+0.02 to +0.26) | -0.15 (-0.23 to +0.03) |
| boosted trees, ranks | ouster | ls128 | -0.13 (-0.33 to +0.01) | -0.18 (-0.35 to -0.14) | +0.21 (+0.01 to +0.35) |
| boosted trees, ranks | ouster | ls64 | -0.45 (-0.65 to -0.05) | -0.28 (-0.41 to -0.10) | -0.09 (-0.51 to +0.30) |
| boosted trees, ranks | ouster | m1 | -0.08 (-0.31 to -0.01) | -0.54 (-0.56 to -0.16) | +0.04 (-0.01 to +0.06) |
| intensity threshold | ls128 | ls64 | -0.01 (-0.05 to +0.08) | -0.05 (-0.07 to +0.01) | +0.14 (-0.20 to +0.43) |
| intensity threshold | ls128 | m1 | +0.12 (-0.21 to +0.22) | +0.02 (-0.00 to +0.12) | -0.26 (-0.81 to +0.00) |
| intensity threshold | ls128 | ouster | +0.15 (-0.19 to +0.18) | -0.05 (-0.10 to +0.03) | +0.11 (+0.01 to +0.17) |
| intensity threshold | ls64 | ls128 | -0.07 (-0.11 to -0.01) | +0.03 (-0.09 to +0.16) | -0.32 (-0.63 to -0.12) |
| intensity threshold | ls64 | m1 | -0.17 (-0.62 to -0.04) | -0.01 (-0.03 to +0.04) | -0.03 (-0.12 to -0.00) |
| intensity threshold | ls64 | ouster | -0.30 (-0.90 to -0.01) | -0.03 (-0.29 to +0.03) | -0.11 (-0.19 to -0.07) |
| intensity threshold | m1 | ls128 | -0.08 (-0.14 to +0.00) | -0.02 (-0.11 to +0.05) | -0.18 (-0.32 to -0.11) |
| intensity threshold | m1 | ls64 | +0.01 (-0.01 to +0.04) | -0.03 (-0.07 to +0.01) | +0.11 (-0.01 to +0.29) |
| intensity threshold | m1 | ouster | -0.01 (-0.06 to -0.00) | +0.05 (+0.00 to +0.08) | -0.13 (-0.17 to -0.05) |
| intensity threshold | ouster | ls128 | -0.05 (-0.07 to +0.01) | -0.03 (-0.11 to +0.02) | -0.07 (-0.17 to -0.03) |
| intensity threshold | ouster | ls64 | +0.03 (+0.01 to +0.07) | -0.04 (-0.08 to -0.01) | +0.16 (+0.03 to +0.39) |
| intensity threshold | ouster | m1 | +0.00 (+0.00 to +0.01) | -0.00 (-0.00 to -0.00) | +0.00 (+0.00 to +0.00) |
| intensity threshold, ranks | ls128 | ls64 | -0.11 (-0.19 to +0.05) | -0.05 (-0.09 to +0.01) | +0.03 (-0.45 to +0.39) |
| intensity threshold, ranks | ls128 | m1 | +0.04 (-0.10 to +0.07) | +0.01 (+0.00 to +0.11) | -0.16 (-0.48 to -0.01) |
| intensity threshold, ranks | ls128 | ouster | +0.18 (-0.00 to +0.21) | -0.15 (-0.21 to -0.00) | +0.42 (+0.28 to +0.46) |
| intensity threshold, ranks | ls64 | ls128 | -0.01 (-0.04 to +0.03) | +0.00 (-0.11 to +0.12) | -0.18 (-0.46 to -0.01) |
| intensity threshold, ranks | ls64 | m1 | -0.06 (-0.27 to -0.01) | +0.00 (-0.00 to +0.05) | -0.03 (-0.08 to -0.00) |
| intensity threshold, ranks | ls64 | ouster | +0.16 (-0.01 to +0.20) | -0.13 (-0.19 to -0.00) | +0.41 (+0.27 to +0.46) |
| intensity threshold, ranks | m1 | ls128 | +0.01 (-0.03 to +0.11) | -0.04 (-0.12 to +0.00) | -0.00 (-0.02 to +0.01) |
| intensity threshold, ranks | m1 | ls64 | +0.05 (+0.01 to +0.08) | -0.03 (-0.07 to +0.00) | +0.21 (+0.01 to +0.41) |
| intensity threshold, ranks | m1 | ouster | +0.17 (+0.04 to +0.21) | -0.17 (-0.21 to -0.00) | +0.46 (+0.41 to +0.49) |
| intensity threshold, ranks | ouster | ls128 | -0.12 (-0.18 to -0.03) | +0.15 (+0.03 to +0.29) | -0.43 (-0.67 to -0.28) |
| intensity threshold, ranks | ouster | ls64 | -0.08 (-0.09 to -0.04) | +0.15 (+0.05 to +0.24) | -0.31 (-0.51 to -0.04) |
| intensity threshold, ranks | ouster | m1 | -0.26 (-0.33 to -0.08) | +0.01 (+0.00 to +0.13) | -0.26 (-0.51 to -0.14) |
| no filter | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Tuned for the best F1

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls128 | 0.98 (0.94 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | ls64 | 0.78 (0.68 to 1.00) | 0.29 (0.16 to 0.44) | 0.84 (0.45 to 1.00) |
| DROR | ls128 | m1 | 0.91 (0.54 to 0.99) | 0.09 (0.03 to 0.23) | 0.92 (0.73 to 1.00) |
| DROR | ls128 | ouster | 0.99 (0.93 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (0.99 to 1.00) |
| DROR | ls64 | ls128 | 1.00 (0.98 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ls64 | 0.89 (0.84 to 0.98) | 0.34 (0.17 to 0.51) | 0.83 (0.56 to 1.00) |
| DROR | ls64 | m1 | 0.91 (0.54 to 0.99) | 0.09 (0.03 to 0.23) | 1.00 (0.99 to 1.00) |
| DROR | ls64 | ouster | 0.96 (0.82 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls128 | 1.00 (1.00 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls64 | 1.00 (1.00 to 1.00) | 0.34 (0.15 to 0.54) | 1.00 (1.00 to 1.00) |
| DROR | m1 | m1 | 1.00 (1.00 to 1.00) | 0.10 (0.04 to 0.23) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 1.00 (1.00 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (1.00 to 1.00) |
| DROR | ouster | ls128 | 0.19 (0.01 to 0.72) | 0.11 (0.02 to 0.16) | 0.36 (0.00 to 0.91) |
| DROR | ouster | ls64 | 0.69 (0.12 to 0.97) | 0.41 (0.10 to 0.60) | 0.56 (0.00 to 1.00) |
| DROR | ouster | m1 | 0.22 (0.04 to 1.00) | 0.08 (0.04 to 0.12) | 0.35 (0.03 to 1.00) |
| DROR | ouster | ouster | 0.22 (0.00 to 1.00) | 0.10 (0.00 to 0.23) | 0.15 (0.03 to 0.51) |
| LIDROR | ls128 | ls128 | 0.63 (0.54 to 0.75) | 0.71 (0.62 to 0.76) | 0.09 (0.04 to 0.15) |
| LIDROR | ls128 | ls64 | 0.58 (0.47 to 0.80) | 0.56 (0.46 to 0.66) | 0.22 (0.09 to 0.39) |
| LIDROR | ls128 | m1 | 0.05 (0.01 to 0.16) | 0.08 (0.02 to 0.18) | 0.04 (0.02 to 0.05) |
| LIDROR | ls128 | ouster | 0.00 (0.00 to 0.02) | 0.00 (0.00 to 0.03) | 0.00 (0.00 to 0.00) |
| LIDROR | ls64 | ls128 | 0.59 (0.51 to 0.67) | 0.70 (0.63 to 0.75) | 0.05 (0.02 to 0.07) |
| LIDROR | ls64 | ls64 | 0.56 (0.46 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| LIDROR | ls64 | m1 | 0.04 (0.01 to 0.15) | 0.07 (0.01 to 0.17) | 0.04 (0.01 to 0.05) |
| LIDROR | ls64 | ouster | 0.00 (0.00 to 0.02) | 0.00 (0.00 to 0.04) | 0.00 (0.00 to 0.00) |
| LIDROR | m1 | ls128 | 0.69 (0.65 to 0.84) | 0.45 (0.25 to 0.65) | 0.42 (0.21 to 0.68) |
| LIDROR | m1 | ls64 | 0.83 (0.81 to 0.89) | 0.47 (0.25 to 0.61) | 0.52 (0.37 to 0.66) |
| LIDROR | m1 | m1 | 0.19 (0.06 to 0.71) | 0.12 (0.06 to 0.25) | 0.27 (0.14 to 0.55) |
| LIDROR | m1 | ouster | 0.12 (0.00 to 0.86) | 0.16 (0.00 to 0.43) | 0.04 (0.01 to 0.13) |
| LIDROR | ouster | ls128 | 0.20 (0.05 to 0.61) | 0.14 (0.07 to 0.20) | 0.29 (0.02 to 0.73) |
| LIDROR | ouster | ls64 | 0.60 (0.18 to 0.81) | 0.36 (0.11 to 0.55) | 0.42 (0.04 to 0.75) |
| LIDROR | ouster | m1 | 0.19 (0.04 to 0.88) | 0.10 (0.04 to 0.17) | 0.25 (0.04 to 0.69) |
| LIDROR | ouster | ouster | 0.20 (0.01 to 0.87) | 0.21 (0.02 to 0.49) | 0.05 (0.01 to 0.18) |
| LIDROR, published settings | ls128 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls128 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls128 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls128 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ls64 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls64 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls64 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls64 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | m1 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | m1 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | m1 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ouster | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ouster | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ouster | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, ranks | ls128 | ls128 | 0.63 (0.54 to 0.75) | 0.71 (0.62 to 0.76) | 0.09 (0.04 to 0.15) |
| LIDROR, ranks | ls128 | ls64 | 0.36 (0.25 to 0.60) | 0.46 (0.37 to 0.58) | 0.08 (0.04 to 0.12) |
| LIDROR, ranks | ls128 | m1 | 0.21 (0.13 to 0.48) | 0.11 (0.07 to 0.35) | 0.23 (0.16 to 0.25) |
| LIDROR, ranks | ls128 | ouster | 0.50 (0.50 to 0.92) | 0.42 (0.02 to 0.46) | 0.09 (0.06 to 0.16) |
| LIDROR, ranks | ls64 | ls128 | 0.69 (0.62 to 0.78) | 0.75 (0.68 to 0.79) | 0.12 (0.02 to 0.20) |
| LIDROR, ranks | ls64 | ls64 | 0.56 (0.46 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| LIDROR, ranks | ls64 | m1 | 0.34 (0.22 to 0.51) | 0.12 (0.06 to 0.28) | 0.39 (0.25 to 0.43) |
| LIDROR, ranks | ls64 | ouster | 0.60 (0.18 to 0.93) | 0.44 (0.01 to 0.52) | 0.12 (0.08 to 0.19) |
| LIDROR, ranks | m1 | ls128 | 0.23 (0.10 to 0.62) | 0.25 (0.15 to 0.36) | 0.15 (0.01 to 0.36) |
| LIDROR, ranks | m1 | ls64 | 0.58 (0.28 to 0.73) | 0.57 (0.28 to 0.71) | 0.15 (0.01 to 0.27) |
| LIDROR, ranks | m1 | m1 | 0.19 (0.06 to 0.71) | 0.12 (0.06 to 0.25) | 0.27 (0.14 to 0.55) |
| LIDROR, ranks | m1 | ouster | 0.21 (0.01 to 0.94) | 0.20 (0.01 to 0.44) | 0.08 (0.03 to 0.23) |
| LIDROR, ranks | ouster | ls128 | 0.16 (0.02 to 0.58) | 0.21 (0.04 to 0.45) | 0.10 (0.00 to 0.25) |
| LIDROR, ranks | ouster | ls64 | 0.37 (0.11 to 0.53) | 0.45 (0.17 to 0.58) | 0.09 (0.01 to 0.18) |
| LIDROR, ranks | ouster | m1 | 0.13 (0.03 to 0.64) | 0.14 (0.04 to 0.32) | 0.14 (0.02 to 0.41) |
| LIDROR, ranks | ouster | ouster | 0.20 (0.01 to 0.87) | 0.21 (0.02 to 0.49) | 0.05 (0.01 to 0.18) |
| boosted trees | ls128 | ls128 | 0.93 (0.87 to 0.95) | 0.94 (0.90 to 0.96) | 0.15 (0.01 to 0.41) |
| boosted trees | ls128 | ls64 | 0.93 (0.84 to 0.97) | 0.83 (0.57 to 0.93) | 0.55 (0.42 to 0.72) |
| boosted trees | ls128 | m1 | 0.98 (0.86 to 1.00) | 0.82 (0.67 to 0.89) | 0.07 (0.01 to 0.12) |
| boosted trees | ls128 | ouster | 0.98 (0.74 to 0.98) | 0.54 (0.01 to 0.62) | 0.60 (0.46 to 0.68) |
| boosted trees | ls64 | ls128 | 0.84 (0.68 to 0.89) | 0.88 (0.79 to 0.92) | 0.21 (0.00 to 0.59) |
| boosted trees | ls64 | ls64 | 0.82 (0.76 to 0.93) | 0.84 (0.75 to 0.88) | 0.22 (0.10 to 0.36) |
| boosted trees | ls64 | m1 | 0.48 (0.21 to 0.63) | 0.54 (0.35 to 0.62) | 0.06 (0.00 to 0.10) |
| boosted trees | ls64 | ouster | 0.87 (0.23 to 0.92) | 0.45 (0.00 to 0.54) | 0.35 (0.22 to 0.40) |
| boosted trees | m1 | ls128 | 0.49 (0.35 to 0.63) | 0.65 (0.52 to 0.73) | 0.14 (0.00 to 0.45) |
| boosted trees | m1 | ls64 | 0.68 (0.33 to 0.84) | 0.77 (0.47 to 0.87) | 0.22 (0.09 to 0.48) |
| boosted trees | m1 | m1 | 0.92 (0.67 to 0.98) | 0.93 (0.75 to 0.97) | 0.07 (0.01 to 0.12) |
| boosted trees | m1 | ouster | 0.92 (0.54 to 0.92) | 0.81 (0.02 to 0.90) | 0.14 (0.10 to 0.18) |
| boosted trees | ouster | ls128 | 0.54 (0.44 to 0.65) | 0.53 (0.30 to 0.65) | 0.09 (0.00 to 0.17) |
| boosted trees | ouster | ls64 | 0.74 (0.66 to 0.81) | 0.63 (0.32 to 0.81) | 0.41 (0.38 to 0.46) |
| boosted trees | ouster | m1 | 0.80 (0.62 to 0.88) | 0.60 (0.29 to 0.88) | 0.08 (0.01 to 0.10) |
| boosted trees | ouster | ouster | 0.93 (0.64 to 0.95) | 0.91 (0.12 to 0.96) | 0.01 (0.00 to 0.02) |
| boosted trees, no intensity | ls128 | ls128 | 0.90 (0.73 to 0.95) | 0.91 (0.77 to 0.95) | 0.28 (0.06 to 0.71) |
| boosted trees, no intensity | ls128 | ls64 | 0.86 (0.72 to 0.92) | 0.73 (0.41 to 0.89) | 0.61 (0.48 to 0.74) |
| boosted trees, no intensity | ls128 | m1 | 0.99 (0.94 to 1.00) | 0.62 (0.42 to 0.75) | 0.37 (0.06 to 0.47) |
| boosted trees, no intensity | ls128 | ouster | 0.99 (0.81 to 0.99) | 0.56 (0.01 to 0.63) | 0.73 (0.63 to 0.78) |
| boosted trees, no intensity | ls64 | ls128 | 0.80 (0.54 to 0.87) | 0.84 (0.63 to 0.88) | 0.25 (0.02 to 0.68) |
| boosted trees, no intensity | ls64 | ls64 | 0.85 (0.77 to 0.92) | 0.80 (0.59 to 0.88) | 0.42 (0.27 to 0.64) |
| boosted trees, no intensity | ls64 | m1 | 0.70 (0.60 to 0.93) | 0.61 (0.47 to 0.73) | 0.28 (0.01 to 0.39) |
| boosted trees, no intensity | ls64 | ouster | 0.99 (0.77 to 1.00) | 0.51 (0.01 to 0.65) | 0.59 (0.46 to 0.70) |
| boosted trees, no intensity | m1 | ls128 | 0.47 (0.31 to 0.59) | 0.63 (0.47 to 0.70) | 0.15 (0.00 to 0.47) |
| boosted trees, no intensity | m1 | ls64 | 0.66 (0.27 to 0.85) | 0.76 (0.40 to 0.87) | 0.22 (0.09 to 0.50) |
| boosted trees, no intensity | m1 | m1 | 0.93 (0.70 to 0.98) | 0.93 (0.77 to 0.97) | 0.04 (0.00 to 0.07) |
| boosted trees, no intensity | m1 | ouster | 0.93 (0.50 to 0.94) | 0.82 (0.02 to 0.89) | 0.29 (0.20 to 0.34) |
| boosted trees, no intensity | ouster | ls128 | 0.19 (0.11 to 0.27) | 0.32 (0.18 to 0.42) | 0.03 (0.00 to 0.09) |
| boosted trees, no intensity | ouster | ls64 | 0.14 (0.07 to 0.21) | 0.24 (0.12 to 0.34) | 0.03 (0.01 to 0.06) |
| boosted trees, no intensity | ouster | m1 | 0.74 (0.12 to 0.91) | 0.83 (0.20 to 0.94) | 0.01 (0.00 to 0.02) |
| boosted trees, no intensity | ouster | ouster | 0.85 (0.31 to 0.89) | 0.85 (0.04 to 0.92) | 0.08 (0.05 to 0.12) |
| boosted trees, ranks | ls128 | ls128 | 0.93 (0.88 to 0.95) | 0.94 (0.90 to 0.96) | 0.17 (0.01 to 0.46) |
| boosted trees, ranks | ls128 | ls64 | 0.91 (0.81 to 0.95) | 0.81 (0.53 to 0.92) | 0.53 (0.42 to 0.71) |
| boosted trees, ranks | ls128 | m1 | 0.99 (0.94 to 1.00) | 0.59 (0.34 to 0.78) | 0.35 (0.07 to 0.49) |
| boosted trees, ranks | ls128 | ouster | 0.99 (0.90 to 0.99) | 0.62 (0.01 to 0.69) | 0.59 (0.46 to 0.66) |
| boosted trees, ranks | ls64 | ls128 | 0.86 (0.74 to 0.92) | 0.87 (0.77 to 0.90) | 0.22 (0.00 to 0.62) |
| boosted trees, ranks | ls64 | ls64 | 0.82 (0.75 to 0.93) | 0.83 (0.74 to 0.86) | 0.23 (0.09 to 0.41) |
| boosted trees, ranks | ls64 | m1 | 0.72 (0.48 to 0.86) | 0.44 (0.22 to 0.75) | 0.33 (0.02 to 0.47) |
| boosted trees, ranks | ls64 | ouster | 0.96 (0.84 to 0.97) | 0.66 (0.01 to 0.77) | 0.45 (0.23 to 0.56) |
| boosted trees, ranks | m1 | ls128 | 0.47 (0.34 to 0.58) | 0.63 (0.50 to 0.70) | 0.14 (0.00 to 0.45) |
| boosted trees, ranks | m1 | ls64 | 0.67 (0.30 to 0.84) | 0.77 (0.45 to 0.87) | 0.19 (0.04 to 0.49) |
| boosted trees, ranks | m1 | m1 | 0.93 (0.69 to 0.98) | 0.92 (0.76 to 0.97) | 0.08 (0.01 to 0.12) |
| boosted trees, ranks | m1 | ouster | 0.92 (0.61 to 0.93) | 0.89 (0.05 to 0.93) | 0.11 (0.09 to 0.14) |
| boosted trees, ranks | ouster | ls128 | 0.52 (0.39 to 0.57) | 0.68 (0.54 to 0.72) | 0.01 (0.00 to 0.04) |
| boosted trees, ranks | ouster | ls64 | 0.56 (0.48 to 0.65) | 0.71 (0.63 to 0.77) | 0.08 (0.04 to 0.13) |
| boosted trees, ranks | ouster | m1 | 0.53 (0.31 to 0.58) | 0.62 (0.42 to 0.72) | 0.02 (0.00 to 0.03) |
| boosted trees, ranks | ouster | ouster | 0.90 (0.65 to 0.95) | 0.92 (0.25 to 0.96) | 0.01 (0.00 to 0.01) |
| intensity threshold | ls128 | ls128 | 0.63 (0.55 to 0.76) | 0.71 (0.63 to 0.77) | 0.09 (0.04 to 0.15) |
| intensity threshold | ls128 | ls64 | 0.60 (0.50 to 0.80) | 0.57 (0.47 to 0.67) | 0.23 (0.10 to 0.39) |
| intensity threshold | ls128 | m1 | 0.05 (0.01 to 0.16) | 0.08 (0.02 to 0.19) | 0.04 (0.02 to 0.05) |
| intensity threshold | ls128 | ouster | 0.00 (0.00 to 0.02) | 0.00 (0.00 to 0.03) | 0.00 (0.00 to 0.00) |
| intensity threshold | ls64 | ls128 | 0.59 (0.52 to 0.67) | 0.70 (0.63 to 0.75) | 0.05 (0.02 to 0.07) |
| intensity threshold | ls64 | ls64 | 0.57 (0.47 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| intensity threshold | ls64 | m1 | 0.04 (0.01 to 0.15) | 0.07 (0.01 to 0.17) | 0.04 (0.01 to 0.05) |
| intensity threshold | ls64 | ouster | 0.00 (0.00 to 0.02) | 0.00 (0.00 to 0.04) | 0.00 (0.00 to 0.00) |
| intensity threshold | m1 | ls128 | 0.69 (0.65 to 0.84) | 0.45 (0.25 to 0.65) | 0.42 (0.21 to 0.68) |
| intensity threshold | m1 | ls64 | 0.83 (0.81 to 0.89) | 0.47 (0.25 to 0.61) | 0.52 (0.37 to 0.66) |
| intensity threshold | m1 | m1 | 0.19 (0.06 to 0.71) | 0.12 (0.06 to 0.25) | 0.27 (0.14 to 0.55) |
| intensity threshold | m1 | ouster | 0.12 (0.00 to 0.86) | 0.16 (0.00 to 0.43) | 0.04 (0.01 to 0.13) |
| intensity threshold | ouster | ls128 | 0.73 (0.67 to 0.89) | 0.43 (0.23 to 0.63) | 0.40 (0.18 to 0.74) |
| intensity threshold | ouster | ls64 | 0.84 (0.82 to 0.91) | 0.44 (0.22 to 0.62) | 0.71 (0.56 to 0.79) |
| intensity threshold | ouster | m1 | 0.23 (0.06 to 0.88) | 0.11 (0.06 to 0.17) | 0.30 (0.13 to 0.69) |
| intensity threshold | ouster | ouster | 0.21 (0.03 to 0.87) | 0.23 (0.02 to 0.49) | 0.05 (0.02 to 0.18) |
| intensity threshold, ranks | ls128 | ls128 | 0.63 (0.55 to 0.76) | 0.71 (0.63 to 0.77) | 0.09 (0.04 to 0.15) |
| intensity threshold, ranks | ls128 | ls64 | 0.37 (0.26 to 0.60) | 0.46 (0.38 to 0.58) | 0.08 (0.04 to 0.12) |
| intensity threshold, ranks | ls128 | m1 | 0.21 (0.13 to 0.49) | 0.12 (0.08 to 0.35) | 0.23 (0.16 to 0.25) |
| intensity threshold, ranks | ls128 | ouster | 0.50 (0.50 to 0.92) | 0.42 (0.02 to 0.46) | 0.09 (0.06 to 0.16) |
| intensity threshold, ranks | ls64 | ls128 | 0.69 (0.62 to 0.78) | 0.75 (0.68 to 0.79) | 0.12 (0.02 to 0.20) |
| intensity threshold, ranks | ls64 | ls64 | 0.57 (0.47 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| intensity threshold, ranks | ls64 | m1 | 0.34 (0.22 to 0.52) | 0.13 (0.06 to 0.28) | 0.39 (0.25 to 0.43) |
| intensity threshold, ranks | ls64 | ouster | 0.60 (0.18 to 0.93) | 0.44 (0.01 to 0.52) | 0.12 (0.08 to 0.19) |
| intensity threshold, ranks | m1 | ls128 | 0.23 (0.10 to 0.62) | 0.25 (0.15 to 0.36) | 0.15 (0.01 to 0.36) |
| intensity threshold, ranks | m1 | ls64 | 0.58 (0.28 to 0.73) | 0.57 (0.28 to 0.71) | 0.15 (0.01 to 0.27) |
| intensity threshold, ranks | m1 | m1 | 0.19 (0.06 to 0.71) | 0.12 (0.06 to 0.25) | 0.27 (0.14 to 0.55) |
| intensity threshold, ranks | m1 | ouster | 0.21 (0.01 to 0.94) | 0.20 (0.01 to 0.44) | 0.08 (0.03 to 0.23) |
| intensity threshold, ranks | ouster | ls128 | 0.19 (0.05 to 0.59) | 0.24 (0.09 to 0.46) | 0.10 (0.00 to 0.25) |
| intensity threshold, ranks | ouster | ls64 | 0.38 (0.15 to 0.53) | 0.46 (0.21 to 0.59) | 0.10 (0.02 to 0.18) |
| intensity threshold, ranks | ouster | m1 | 0.14 (0.04 to 0.64) | 0.16 (0.06 to 0.32) | 0.15 (0.04 to 0.41) |
| intensity threshold, ranks | ouster | ouster | 0.21 (0.03 to 0.87) | 0.23 (0.02 to 0.49) | 0.05 (0.02 to 0.18) |
| no filter | ls128 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls64 | -0.10 (-0.17 to +0.04) | -0.04 (-0.09 to -0.00) | +0.01 (-0.11 to +0.10) |
| DROR | ls128 | m1 | -0.09 (-0.46 to -0.01) | -0.01 (-0.05 to -0.00) | -0.08 (-0.27 to -0.00) |
| DROR | ls128 | ouster | +0.77 (-0.06 to +1.00) | +0.10 (-0.07 to +0.24) | +0.85 (+0.49 to +0.97) |
| DROR | ls64 | ls128 | +0.01 (-0.00 to +0.04) | +0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | ls64 | m1 | -0.09 (-0.46 to -0.00) | -0.01 (-0.05 to -0.00) | -0.00 (-0.01 to +0.00) |
| DROR | ls64 | ouster | +0.75 (-0.17 to +1.00) | +0.09 (-0.08 to +0.24) | +0.85 (+0.49 to +0.97) |
| DROR | m1 | ls128 | +0.02 (+0.00 to +0.06) | -0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | m1 | ls64 | +0.11 (+0.02 to +0.16) | +0.00 (-0.04 to +0.04) | +0.17 (+0.00 to +0.44) |
| DROR | m1 | ouster | +0.78 (+0.00 to +1.00) | +0.10 (-0.06 to +0.24) | +0.85 (+0.49 to +0.97) |
| DROR | ouster | ls128 | -0.80 (-0.99 to -0.21) | -0.22 (-0.45 to -0.02) | -0.64 (-1.00 to -0.09) |
| DROR | ouster | ls64 | -0.20 (-0.86 to +0.14) | +0.07 (-0.16 to +0.23) | -0.28 (-1.00 to +0.37) |
| DROR | ouster | m1 | -0.78 (-0.95 to -0.00) | -0.01 (-0.16 to +0.07) | -0.65 (-0.97 to +0.00) |
| LIDROR | ls128 | ls64 | +0.01 (-0.02 to +0.15) | -0.02 (-0.05 to +0.04) | +0.06 (-0.00 to +0.09) |
| LIDROR | ls128 | m1 | -0.14 (-0.60 to -0.04) | -0.05 (-0.14 to +0.04) | -0.24 (-0.53 to -0.10) |
| LIDROR | ls128 | ouster | -0.20 (-0.87 to -0.01) | -0.21 (-0.49 to +0.01) | -0.05 (-0.18 to -0.01) |
| LIDROR | ls64 | ls128 | -0.04 (-0.12 to -0.01) | -0.01 (-0.02 to +0.02) | -0.04 (-0.12 to -0.00) |
| LIDROR | ls64 | m1 | -0.15 (-0.62 to -0.04) | -0.05 (-0.17 to +0.04) | -0.24 (-0.54 to -0.10) |
| LIDROR | ls64 | ouster | -0.20 (-0.87 to -0.01) | -0.21 (-0.49 to +0.01) | -0.05 (-0.18 to -0.01) |
| LIDROR | m1 | ls128 | +0.06 (-0.02 to +0.16) | -0.26 (-0.42 to -0.08) | +0.33 (+0.16 to +0.54) |
| LIDROR | m1 | ls64 | +0.27 (+0.11 to +0.37) | -0.10 (-0.29 to +0.03) | +0.35 (+0.06 to +0.59) |
| LIDROR | m1 | ouster | -0.08 (-0.33 to +0.10) | -0.06 (-0.08 to +0.01) | -0.01 (-0.05 to +0.00) |
| LIDROR | ouster | ls128 | -0.43 (-0.59 to -0.08) | -0.56 (-0.65 to -0.47) | +0.20 (-0.05 to +0.59) |
| LIDROR | ouster | ls64 | +0.03 (-0.57 to +0.35) | -0.22 (-0.50 to -0.02) | +0.25 (-0.26 to +0.69) |
| LIDROR | ouster | m1 | +0.00 (-0.16 to +0.26) | -0.02 (-0.09 to -0.01) | -0.03 (-0.12 to +0.13) |
| LIDROR, published settings | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ls128 | ls64 | -0.20 (-0.24 to -0.05) | -0.12 (-0.21 to +0.04) | -0.08 (-0.19 to +0.01) |
| LIDROR, ranks | ls128 | m1 | +0.02 (-0.32 to +0.10) | -0.01 (-0.06 to +0.11) | -0.05 (-0.31 to +0.08) |
| LIDROR, ranks | ls128 | ouster | +0.30 (-0.37 to +0.48) | +0.20 (-0.13 to +0.43) | +0.04 (-0.03 to +0.08) |
| LIDROR, ranks | ls64 | ls128 | +0.06 (-0.03 to +0.12) | +0.04 (+0.00 to +0.08) | +0.03 (-0.11 to +0.13) |
| LIDROR, ranks | ls64 | m1 | +0.15 (-0.39 to +0.28) | +0.00 (-0.09 to +0.17) | +0.11 (-0.19 to +0.26) |
| LIDROR, ranks | ls64 | ouster | +0.40 (-0.69 to +0.69) | +0.22 (-0.32 to +0.49) | +0.07 (-0.04 to +0.12) |
| LIDROR, ranks | m1 | ls128 | -0.39 (-0.58 to -0.06) | -0.46 (-0.61 to -0.30) | +0.05 (-0.06 to +0.23) |
| LIDROR, ranks | m1 | ls64 | +0.02 (-0.48 to +0.26) | -0.00 (-0.25 to +0.14) | -0.02 (-0.30 to +0.21) |
| LIDROR, ranks | m1 | ouster | +0.01 (-0.00 to +0.18) | -0.01 (-0.07 to +0.00) | +0.02 (+0.01 to +0.05) |
| LIDROR, ranks | ouster | ls128 | -0.47 (-0.64 to -0.10) | -0.50 (-0.69 to -0.21) | +0.01 (-0.07 to +0.12) |
| LIDROR, ranks | ouster | ls64 | -0.20 (-0.65 to +0.06) | -0.12 (-0.44 to +0.03) | -0.08 (-0.30 to +0.12) |
| LIDROR, ranks | ouster | m1 | -0.07 (-0.21 to -0.01) | +0.02 (-0.02 to +0.10) | -0.13 (-0.15 to -0.07) |
| boosted trees | ls128 | ls64 | +0.11 (-0.05 to +0.20) | -0.01 (-0.18 to +0.07) | +0.33 (+0.17 to +0.52) |
| boosted trees | ls128 | m1 | +0.05 (+0.01 to +0.20) | -0.10 (-0.15 to +0.03) | -0.00 (-0.05 to +0.11) |
| boosted trees | ls128 | ouster | +0.05 (+0.04 to +0.14) | -0.37 (-0.50 to -0.11) | +0.60 (+0.45 to +0.67) |
| boosted trees | ls64 | ls128 | -0.09 (-0.22 to -0.05) | -0.06 (-0.12 to -0.03) | +0.05 (-0.05 to +0.18) |
| boosted trees | ls64 | m1 | -0.44 (-0.59 to -0.17) | -0.38 (-0.52 to -0.32) | -0.01 (-0.01 to -0.00) |
| boosted trees | ls64 | ouster | -0.06 (-0.48 to -0.03) | -0.46 (-0.58 to -0.12) | +0.34 (+0.20 to +0.39) |
| boosted trees | m1 | ls128 | -0.44 (-0.56 to -0.30) | -0.30 (-0.42 to -0.21) | -0.01 (-0.05 to +0.04) |
| boosted trees | m1 | ls64 | -0.14 (-0.56 to +0.08) | -0.06 (-0.33 to +0.04) | +0.00 (-0.23 to +0.28) |
| boosted trees | m1 | ouster | -0.01 (-0.11 to +0.04) | -0.09 (-0.39 to +0.08) | +0.14 (+0.09 to +0.17) |
| boosted trees | ouster | ls128 | -0.39 (-0.47 to -0.27) | -0.41 (-0.61 to -0.30) | -0.06 (-0.30 to +0.10) |
| boosted trees | ouster | ls64 | -0.08 (-0.22 to -0.01) | -0.21 (-0.43 to -0.05) | +0.19 (+0.05 to +0.30) |
| boosted trees | ouster | m1 | -0.12 (-0.26 to -0.01) | -0.33 (-0.56 to -0.07) | +0.00 (-0.02 to +0.04) |
| boosted trees, no intensity | ls128 | ls64 | +0.01 (-0.11 to +0.06) | -0.06 (-0.18 to +0.02) | +0.18 (-0.02 to +0.46) |
| boosted trees, no intensity | ls128 | m1 | +0.06 (+0.01 to +0.25) | -0.31 (-0.43 to -0.17) | +0.33 (+0.06 to +0.46) |
| boosted trees, no intensity | ls128 | ouster | +0.14 (+0.10 to +0.50) | -0.29 (-0.38 to -0.02) | +0.64 (+0.54 to +0.70) |
| boosted trees, no intensity | ls64 | ls128 | -0.10 (-0.22 to -0.04) | -0.07 (-0.15 to -0.05) | -0.03 (-0.14 to +0.02) |
| boosted trees, no intensity | ls64 | m1 | -0.24 (-0.37 to +0.16) | -0.32 (-0.39 to -0.06) | +0.23 (+0.01 to +0.32) |
| boosted trees, no intensity | ls64 | ouster | +0.14 (+0.10 to +0.48) | -0.34 (-0.39 to -0.03) | +0.50 (+0.41 to +0.58) |
| boosted trees, no intensity | m1 | ls128 | -0.43 (-0.52 to -0.30) | -0.28 (-0.39 to -0.20) | -0.13 (-0.27 to -0.06) |
| boosted trees, no intensity | m1 | ls64 | -0.20 (-0.57 to -0.01) | -0.04 (-0.28 to +0.05) | -0.20 (-0.54 to +0.22) |
| boosted trees, no intensity | m1 | ouster | +0.08 (+0.05 to +0.21) | -0.03 (-0.16 to +0.17) | +0.21 (+0.12 to +0.26) |
| boosted trees, no intensity | ouster | ls128 | -0.70 (-0.78 to -0.59) | -0.59 (-0.69 to -0.48) | -0.24 (-0.62 to -0.05) |
| boosted trees, no intensity | ouster | ls64 | -0.72 (-0.77 to -0.67) | -0.56 (-0.67 to -0.37) | -0.40 (-0.62 to -0.22) |
| boosted trees, no intensity | ouster | m1 | -0.19 (-0.71 to -0.07) | -0.10 (-0.68 to -0.02) | -0.03 (-0.05 to -0.00) |
| boosted trees, ranks | ls128 | ls64 | +0.09 (-0.09 to +0.19) | -0.02 (-0.21 to +0.07) | +0.29 (+0.08 to +0.52) |
| boosted trees, ranks | ls128 | m1 | +0.06 (+0.01 to +0.26) | -0.34 (-0.48 to -0.11) | +0.27 (+0.06 to +0.48) |
| boosted trees, ranks | ls128 | ouster | +0.09 (+0.04 to +0.28) | -0.30 (-0.45 to -0.16) | +0.58 (+0.45 to +0.66) |
| boosted trees, ranks | ls64 | ls128 | -0.07 (-0.16 to -0.01) | -0.08 (-0.15 to -0.04) | +0.05 (-0.04 to +0.17) |
| boosted trees, ranks | ls64 | m1 | -0.21 (-0.37 to +0.07) | -0.48 (-0.62 to -0.13) | +0.26 (+0.01 to +0.35) |
| boosted trees, ranks | ls64 | ouster | +0.06 (+0.02 to +0.27) | -0.25 (-0.45 to -0.01) | +0.44 (+0.22 to +0.55) |
| boosted trees, ranks | m1 | ls128 | -0.47 (-0.57 to -0.35) | -0.32 (-0.44 to -0.24) | -0.03 (-0.05 to -0.01) |
| boosted trees, ranks | m1 | ls64 | -0.15 (-0.59 to +0.08) | -0.06 (-0.34 to +0.04) | -0.04 (-0.31 to +0.29) |
| boosted trees, ranks | m1 | ouster | +0.03 (-0.04 to +0.22) | -0.03 (-0.42 to +0.13) | +0.10 (+0.08 to +0.14) |
| boosted trees, ranks | ouster | ls128 | -0.42 (-0.50 to -0.37) | -0.27 (-0.36 to -0.22) | -0.15 (-0.42 to -0.01) |
| boosted trees, ranks | ouster | ls64 | -0.25 (-0.36 to -0.22) | -0.12 (-0.17 to -0.05) | -0.15 (-0.29 to -0.04) |
| boosted trees, ranks | ouster | m1 | -0.40 (-0.52 to -0.26) | -0.31 (-0.44 to -0.23) | -0.05 (-0.08 to +0.00) |
| intensity threshold | ls128 | ls64 | +0.03 (+0.00 to +0.15) | -0.00 (-0.03 to +0.05) | +0.06 (+0.00 to +0.09) |
| intensity threshold | ls128 | m1 | -0.14 (-0.60 to -0.04) | -0.04 (-0.14 to +0.04) | -0.24 (-0.53 to -0.10) |
| intensity threshold | ls128 | ouster | -0.21 (-0.87 to -0.03) | -0.22 (-0.49 to +0.01) | -0.05 (-0.18 to -0.01) |
| intensity threshold | ls64 | ls128 | -0.04 (-0.13 to -0.01) | -0.01 (-0.02 to +0.01) | -0.04 (-0.12 to -0.00) |
| intensity threshold | ls64 | m1 | -0.15 (-0.62 to -0.04) | -0.05 (-0.17 to +0.04) | -0.24 (-0.54 to -0.10) |
| intensity threshold | ls64 | ouster | -0.21 (-0.87 to -0.03) | -0.22 (-0.49 to +0.01) | -0.05 (-0.18 to -0.01) |
| intensity threshold | m1 | ls128 | +0.06 (-0.02 to +0.15) | -0.26 (-0.42 to -0.08) | +0.33 (+0.16 to +0.54) |
| intensity threshold | m1 | ls64 | +0.26 (+0.11 to +0.36) | -0.11 (-0.29 to +0.02) | +0.35 (+0.06 to +0.59) |
| intensity threshold | m1 | ouster | -0.09 (-0.33 to +0.08) | -0.07 (-0.09 to +0.01) | -0.01 (-0.05 to +0.00) |
| intensity threshold | ouster | ls128 | +0.10 (+0.06 to +0.15) | -0.28 (-0.44 to -0.08) | +0.31 (+0.12 to +0.60) |
| intensity threshold | ouster | ls64 | +0.28 (+0.12 to +0.37) | -0.14 (-0.31 to -0.00) | +0.54 (+0.38 to +0.70) |
| intensity threshold | ouster | m1 | +0.04 (-0.01 to +0.27) | -0.01 (-0.09 to +0.01) | +0.03 (-0.03 to +0.13) |
| intensity threshold, ranks | ls128 | ls64 | -0.20 (-0.24 to -0.05) | -0.11 (-0.20 to +0.04) | -0.08 (-0.19 to +0.01) |
| intensity threshold, ranks | ls128 | m1 | +0.02 (-0.32 to +0.10) | -0.01 (-0.06 to +0.11) | -0.05 (-0.31 to +0.08) |
| intensity threshold, ranks | ls128 | ouster | +0.29 (-0.37 to +0.47) | +0.19 (-0.13 to +0.40) | +0.04 (-0.04 to +0.08) |
| intensity threshold, ranks | ls64 | ls128 | +0.06 (-0.03 to +0.11) | +0.04 (+0.00 to +0.08) | +0.03 (-0.11 to +0.13) |
| intensity threshold, ranks | ls64 | m1 | +0.15 (-0.39 to +0.28) | +0.01 (-0.09 to +0.18) | +0.11 (-0.19 to +0.26) |
| intensity threshold, ranks | ls64 | ouster | +0.39 (-0.69 to +0.68) | +0.21 (-0.32 to +0.47) | +0.07 (-0.04 to +0.12) |
| intensity threshold, ranks | m1 | ls128 | -0.40 (-0.58 to -0.08) | -0.46 (-0.61 to -0.30) | +0.05 (-0.06 to +0.23) |
| intensity threshold, ranks | m1 | ls64 | +0.01 (-0.48 to +0.25) | -0.00 (-0.25 to +0.14) | -0.02 (-0.30 to +0.21) |
| intensity threshold, ranks | m1 | ouster | +0.00 (-0.01 to +0.17) | -0.03 (-0.07 to -0.00) | +0.02 (+0.01 to +0.05) |
| intensity threshold, ranks | ouster | ls128 | -0.44 (-0.60 to -0.10) | -0.46 (-0.63 to -0.21) | +0.01 (-0.07 to +0.12) |
| intensity threshold, ranks | ouster | ls64 | -0.19 (-0.60 to +0.05) | -0.11 (-0.41 to +0.04) | -0.07 (-0.28 to +0.11) |
| intensity threshold, ranks | ouster | m1 | -0.05 (-0.14 to -0.01) | +0.04 (-0.00 to +0.13) | -0.12 (-0.15 to -0.06) |
| no filter | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Neighbour filter search

| Method | Goal | Settings on the border of the search |
|---|---|---|
| DROR | recall | 7 of 16 |
| DROR | f1 | 13 of 16 |
| LIDROR | recall | 10 of 16 |
| LIDROR | f1 | 13 of 16 |
| LIDROR, ranks | recall | 10 of 16 |
| LIDROR, ranks | f1 | 13 of 16 |
