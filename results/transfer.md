# Transfer

Brackets hold 95% intervals from resampling whole sessions.

## Tuned to remove 90% of dust

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls128 | 0.94 (0.85 to 0.98) | 0.32 (0.15 to 0.47) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | ls64 | 0.77 (0.67 to 0.97) | 0.29 (0.15 to 0.44) | 0.77 (0.43 to 0.97) |
| DROR | ls128 | ly150 | 0.88 (0.85 to 1.00) | 0.08 (0.01 to 0.12) | 0.97 (0.82 to 1.00) |
| DROR | ls128 | ly300 | 0.99 (0.97 to 0.99) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | m1 | 0.35 (0.13 to 0.96) | 0.04 (0.03 to 0.07) | 1.00 (0.97 to 1.00) |
| DROR | ls128 | ouster | 0.85 (0.83 to 1.00) | 0.18 (0.00 to 0.23) | 0.99 (0.96 to 1.00) |
| DROR | ls64 | ls128 | 0.99 (0.96 to 1.00) | 0.32 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ls64 | 0.95 (0.92 to 0.97) | 0.35 (0.17 to 0.54) | 0.85 (0.69 to 0.95) |
| DROR | ls64 | ly150 | 0.99 (0.99 to 1.00) | 0.09 (0.01 to 0.13) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ly300 | 0.99 (0.98 to 1.00) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | m1 | 0.45 (0.25 to 0.98) | 0.05 (0.03 to 0.09) | 1.00 (0.99 to 1.00) |
| DROR | ls64 | ouster | 0.94 (0.93 to 1.00) | 0.19 (0.00 to 0.25) | 1.00 (1.00 to 1.00) |
| DROR | ly150 | ls128 | 0.64 (0.36 to 0.96) | 0.24 (0.12 to 0.41) | 0.94 (0.86 to 0.99) |
| DROR | ly150 | ls64 | 0.80 (0.63 to 0.87) | 0.34 (0.14 to 0.51) | 0.52 (0.24 to 0.85) |
| DROR | ly150 | ly150 | 0.40 (0.26 to 1.00) | 0.04 (0.01 to 0.06) | 0.85 (0.40 to 0.98) |
| DROR | ly150 | ly300 | 0.79 (0.64 to 0.93) | 0.16 (0.07 to 0.29) | 0.91 (0.81 to 1.00) |
| DROR | ly150 | m1 | 0.29 (0.06 to 0.88) | 0.03 (0.02 to 0.06) | 0.92 (0.80 to 0.99) |
| DROR | ly150 | ouster | 0.40 (0.28 to 1.00) | 0.09 (0.00 to 0.15) | 0.98 (0.95 to 1.00) |
| DROR | ly300 | ls128 | 0.98 (0.94 to 1.00) | 0.32 (0.15 to 0.47) | 1.00 (1.00 to 1.00) |
| DROR | ly300 | ls64 | 0.97 (0.91 to 1.00) | 0.34 (0.15 to 0.54) | 0.96 (0.80 to 1.00) |
| DROR | ly300 | ly150 | 1.00 (1.00 to 1.00) | 0.09 (0.01 to 0.13) | 0.99 (0.99 to 1.00) |
| DROR | ly300 | ly300 | 0.97 (0.94 to 1.00) | 0.19 (0.09 to 0.33) | 1.00 (1.00 to 1.00) |
| DROR | ly300 | m1 | 0.99 (0.97 to 1.00) | 0.10 (0.04 to 0.23) | 0.99 (0.98 to 1.00) |
| DROR | ly300 | ouster | 0.96 (0.82 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls128 | 0.96 (0.89 to 1.00) | 0.32 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls64 | 0.97 (0.95 to 0.99) | 0.33 (0.15 to 0.53) | 0.86 (0.72 to 1.00) |
| DROR | m1 | ly150 | 0.90 (0.88 to 1.00) | 0.08 (0.01 to 0.12) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ly300 | 1.00 (0.99 to 1.00) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | m1 | m1 | 0.38 (0.15 to 0.99) | 0.04 (0.03 to 0.08) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 0.87 (0.83 to 1.00) | 0.18 (0.00 to 0.23) | 1.00 (1.00 to 1.00) |
| DROR | ouster | ls128 | 0.53 (0.09 to 0.96) | 0.24 (0.05 to 0.39) | 0.46 (0.12 to 1.00) |
| DROR | ouster | ls64 | 0.22 (0.05 to 0.78) | 0.11 (0.05 to 0.16) | 0.68 (0.05 to 1.00) |
| DROR | ouster | ly150 | 0.83 (0.07 to 1.00) | 0.11 (0.01 to 0.13) | 0.26 (0.03 to 1.00) |
| DROR | ouster | ly300 | 0.53 (0.19 to 0.97) | 0.14 (0.05 to 0.26) | 0.55 (0.13 to 1.00) |
| DROR | ouster | m1 | 0.69 (0.10 to 0.98) | 0.13 (0.01 to 0.24) | 0.42 (0.10 to 1.00) |
| DROR | ouster | ouster | 0.81 (0.10 to 1.00) | 0.19 (0.00 to 0.26) | 0.48 (0.29 to 0.84) |
| LIDROR | ls128 | ls128 | 0.84 (0.78 to 0.93) | 0.35 (0.17 to 0.47) | 0.95 (0.91 to 0.96) |
| LIDROR | ls128 | ls64 | 0.73 (0.60 to 0.98) | 0.29 (0.15 to 0.46) | 0.78 (0.30 to 0.99) |
| LIDROR | ls128 | ly150 | 0.83 (0.77 to 0.98) | 0.10 (0.01 to 0.72) | 0.79 (0.04 to 0.94) |
| LIDROR | ls128 | ly300 | 0.75 (0.66 to 0.80) | 0.34 (0.21 to 0.45) | 0.06 (0.01 to 0.14) |
| LIDROR | ls128 | m1 | 0.74 (0.34 to 0.88) | 0.08 (0.02 to 0.24) | 0.92 (0.51 to 0.98) |
| LIDROR | ls128 | ouster | 0.95 (0.79 to 0.96) | 0.33 (0.00 to 0.42) | 0.33 (0.12 to 0.50) |
| LIDROR | ls64 | ls128 | 0.78 (0.74 to 0.91) | 0.37 (0.23 to 0.50) | 0.63 (0.29 to 0.84) |
| LIDROR | ls64 | ls64 | 0.87 (0.83 to 0.94) | 0.37 (0.19 to 0.53) | 0.68 (0.52 to 0.88) |
| LIDROR | ls64 | ly150 | 0.82 (0.79 to 0.98) | 0.15 (0.01 to 0.29) | 0.67 (0.31 to 0.85) |
| LIDROR | ls64 | ly300 | 0.60 (0.48 to 0.67) | 0.41 (0.28 to 0.50) | 0.04 (0.01 to 0.07) |
| LIDROR | ls64 | m1 | 0.30 (0.17 to 0.69) | 0.04 (0.02 to 0.15) | 0.72 (0.21 to 0.96) |
| LIDROR | ls64 | ouster | 0.71 (0.64 to 0.95) | 0.44 (0.01 to 0.51) | 0.19 (0.12 to 0.26) |
| LIDROR | ly150 | ls128 | 0.50 (0.29 to 0.79) | 0.26 (0.14 to 0.41) | 0.67 (0.35 to 0.83) |
| LIDROR | ly150 | ls64 | 0.85 (0.67 to 0.94) | 0.40 (0.19 to 0.55) | 0.63 (0.20 to 0.95) |
| LIDROR | ly150 | ly150 | 0.37 (0.23 to 0.96) | 0.09 (0.03 to 0.25) | 0.37 (0.06 to 0.66) |
| LIDROR | ly150 | ly300 | 0.38 (0.26 to 0.52) | 0.28 (0.18 to 0.39) | 0.05 (0.00 to 0.12) |
| LIDROR | ly150 | m1 | 0.26 (0.06 to 0.81) | 0.06 (0.04 to 0.10) | 0.62 (0.40 to 0.96) |
| LIDROR | ly150 | ouster | 0.10 (0.01 to 0.95) | 0.09 (0.01 to 0.27) | 0.15 (0.08 to 0.31) |
| LIDROR | ly300 | ls128 | 0.91 (0.77 to 1.00) | 0.31 (0.16 to 0.43) | 0.89 (0.80 to 0.98) |
| LIDROR | ly300 | ls64 | 0.99 (0.97 to 1.00) | 0.34 (0.16 to 0.54) | 0.99 (0.96 to 1.00) |
| LIDROR | ly300 | ly150 | 0.92 (0.90 to 1.00) | 0.08 (0.01 to 0.12) | 0.87 (0.80 to 1.00) |
| LIDROR | ly300 | ly300 | 0.74 (0.62 to 0.88) | 0.19 (0.09 to 0.32) | 0.91 (0.74 to 1.00) |
| LIDROR | ly300 | m1 | 0.92 (0.73 to 0.99) | 0.09 (0.03 to 0.23) | 0.99 (0.99 to 1.00) |
| LIDROR | ly300 | ouster | 0.98 (0.93 to 1.00) | 0.24 (0.00 to 0.32) | 0.57 (0.31 to 0.87) |
| LIDROR | m1 | ls128 | 0.77 (0.72 to 0.93) | 0.33 (0.18 to 0.45) | 0.77 (0.62 to 0.84) |
| LIDROR | m1 | ls64 | 0.88 (0.85 to 0.94) | 0.34 (0.17 to 0.52) | 0.83 (0.72 to 0.88) |
| LIDROR | m1 | ly150 | 0.83 (0.81 to 0.98) | 0.14 (0.01 to 0.24) | 0.62 (0.33 to 0.73) |
| LIDROR | m1 | ly300 | 0.62 (0.55 to 0.68) | 0.39 (0.26 to 0.49) | 0.05 (0.02 to 0.08) |
| LIDROR | m1 | m1 | 0.69 (0.64 to 0.90) | 0.08 (0.03 to 0.22) | 0.96 (0.87 to 0.98) |
| LIDROR | m1 | ouster | 0.80 (0.78 to 0.94) | 0.44 (0.01 to 0.53) | 0.19 (0.14 to 0.29) |
| LIDROR | ouster | ls128 | 0.44 (0.09 to 0.79) | 0.24 (0.06 to 0.39) | 0.39 (0.09 to 0.86) |
| LIDROR | ouster | ls64 | 0.21 (0.04 to 0.74) | 0.11 (0.05 to 0.17) | 0.64 (0.05 to 0.93) |
| LIDROR | ouster | ly150 | 0.68 (0.07 to 0.82) | 0.13 (0.01 to 0.17) | 0.17 (0.02 to 0.66) |
| LIDROR | ouster | ly300 | 0.38 (0.13 to 0.69) | 0.25 (0.10 to 0.38) | 0.03 (0.02 to 0.08) |
| LIDROR | ouster | m1 | 0.60 (0.08 to 0.85) | 0.12 (0.01 to 0.22) | 0.41 (0.10 to 0.95) |
| LIDROR | ouster | ouster | 0.73 (0.09 to 0.94) | 0.35 (0.01 to 0.49) | 0.22 (0.15 to 0.36) |
| LIDROR, published settings | ls128 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls128 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls128 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ls128 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ls128 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls128 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ls64 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls64 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls64 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ls64 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ls64 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls64 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ly150 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ly150 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ly150 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ly150 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ly300 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ly300 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ly300 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly300 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ly300 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ly300 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | m1 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | m1 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | m1 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | m1 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | m1 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ouster | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ouster | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ouster | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ouster | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ouster | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, ranks | ls128 | ls128 | 0.84 (0.78 to 0.93) | 0.35 (0.17 to 0.47) | 0.95 (0.91 to 0.96) |
| LIDROR, ranks | ls128 | ls64 | 0.67 (0.52 to 0.95) | 0.28 (0.15 to 0.46) | 0.71 (0.20 to 0.94) |
| LIDROR, ranks | ls128 | ly150 | 0.83 (0.78 to 0.98) | 0.11 (0.01 to 0.29) | 0.76 (0.17 to 0.89) |
| LIDROR, ranks | ls128 | ly300 | 0.91 (0.85 to 0.95) | 0.24 (0.12 to 0.37) | 0.50 (0.07 to 0.98) |
| LIDROR, ranks | ls128 | m1 | 0.65 (0.37 to 0.77) | 0.08 (0.02 to 0.24) | 0.92 (0.61 to 0.97) |
| LIDROR, ranks | ls128 | ouster | 0.98 (0.93 to 0.99) | 0.24 (0.00 to 0.30) | 0.56 (0.23 to 0.80) |
| LIDROR, ranks | ls64 | ls128 | 0.84 (0.79 to 0.94) | 0.35 (0.20 to 0.48) | 0.76 (0.47 to 0.95) |
| LIDROR, ranks | ls64 | ls64 | 0.87 (0.83 to 0.94) | 0.37 (0.19 to 0.53) | 0.68 (0.52 to 0.88) |
| LIDROR, ranks | ls64 | ly150 | 0.85 (0.83 to 0.98) | 0.10 (0.01 to 0.15) | 0.79 (0.50 to 0.89) |
| LIDROR, ranks | ls64 | ly300 | 0.89 (0.84 to 0.94) | 0.24 (0.12 to 0.34) | 0.85 (0.64 to 0.89) |
| LIDROR, ranks | ls64 | m1 | 0.34 (0.20 to 0.75) | 0.04 (0.02 to 0.14) | 0.86 (0.65 to 0.97) |
| LIDROR, ranks | ls64 | ouster | 0.97 (0.89 to 1.00) | 0.26 (0.00 to 0.32) | 0.69 (0.58 to 0.76) |
| LIDROR, ranks | ly150 | ls128 | 0.47 (0.22 to 0.82) | 0.26 (0.13 to 0.48) | 0.45 (0.17 to 0.84) |
| LIDROR, ranks | ly150 | ls64 | 0.77 (0.54 to 0.88) | 0.44 (0.20 to 0.60) | 0.51 (0.06 to 0.88) |
| LIDROR, ranks | ly150 | ly150 | 0.37 (0.23 to 0.96) | 0.09 (0.03 to 0.25) | 0.37 (0.06 to 0.66) |
| LIDROR, ranks | ly150 | ly300 | 0.41 (0.25 to 0.58) | 0.16 (0.07 to 0.33) | 0.51 (0.02 to 0.94) |
| LIDROR, ranks | ly150 | m1 | 0.25 (0.06 to 0.80) | 0.07 (0.04 to 0.11) | 0.50 (0.29 to 0.92) |
| LIDROR, ranks | ly150 | ouster | 0.21 (0.10 to 1.00) | 0.12 (0.00 to 0.27) | 0.35 (0.15 to 0.71) |
| LIDROR, ranks | ly300 | ls128 | 0.78 (0.70 to 0.97) | 0.33 (0.18 to 0.50) | 0.50 (0.28 to 0.86) |
| LIDROR, ranks | ly300 | ls64 | 0.88 (0.84 to 0.93) | 0.41 (0.21 to 0.61) | 0.79 (0.55 to 0.88) |
| LIDROR, ranks | ly300 | ly150 | 0.85 (0.83 to 0.97) | 0.11 (0.02 to 0.15) | 0.58 (0.49 to 0.74) |
| LIDROR, ranks | ly300 | ly300 | 0.74 (0.62 to 0.88) | 0.19 (0.09 to 0.32) | 0.91 (0.74 to 1.00) |
| LIDROR, ranks | ly300 | m1 | 0.64 (0.57 to 0.90) | 0.13 (0.06 to 0.23) | 0.67 (0.54 to 0.89) |
| LIDROR, ranks | ly300 | ouster | 0.95 (0.81 to 1.00) | 0.27 (0.00 to 0.36) | 0.48 (0.24 to 0.75) |
| LIDROR, ranks | m1 | ls128 | 0.87 (0.80 to 0.98) | 0.31 (0.16 to 0.45) | 0.95 (0.89 to 0.97) |
| LIDROR, ranks | m1 | ls64 | 0.91 (0.88 to 0.97) | 0.34 (0.16 to 0.51) | 0.90 (0.85 to 0.98) |
| LIDROR, ranks | m1 | ly150 | 0.85 (0.83 to 0.98) | 0.09 (0.01 to 0.14) | 0.84 (0.68 to 0.90) |
| LIDROR, ranks | m1 | ly300 | 0.91 (0.86 to 0.96) | 0.20 (0.10 to 0.33) | 0.92 (0.83 to 0.96) |
| LIDROR, ranks | m1 | m1 | 0.69 (0.64 to 0.90) | 0.08 (0.03 to 0.22) | 0.96 (0.87 to 0.98) |
| LIDROR, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.23 (0.00 to 0.31) | 0.78 (0.72 to 0.84) |
| LIDROR, ranks | ouster | ls128 | 0.41 (0.08 to 0.75) | 0.37 (0.09 to 0.57) | 0.19 (0.02 to 0.45) |
| LIDROR, ranks | ouster | ls64 | 0.19 (0.04 to 0.68) | 0.17 (0.05 to 0.31) | 0.39 (0.03 to 0.60) |
| LIDROR, ranks | ouster | ly150 | 0.66 (0.07 to 0.80) | 0.23 (0.02 to 0.28) | 0.11 (0.01 to 0.44) |
| LIDROR, ranks | ouster | ly300 | 0.41 (0.14 to 0.75) | 0.22 (0.09 to 0.35) | 0.06 (0.03 to 0.14) |
| LIDROR, ranks | ouster | m1 | 0.31 (0.06 to 0.46) | 0.14 (0.02 to 0.27) | 0.24 (0.07 to 0.58) |
| LIDROR, ranks | ouster | ouster | 0.73 (0.09 to 0.94) | 0.35 (0.01 to 0.49) | 0.22 (0.15 to 0.36) |
| boosted trees | ls128 | ls128 | 0.90 (0.82 to 0.93) | 0.93 (0.88 to 0.95) | 0.12 (0.01 to 0.34) |
| boosted trees | ls128 | ls64 | 0.92 (0.80 to 0.97) | 0.84 (0.58 to 0.93) | 0.49 (0.32 to 0.74) |
| boosted trees | ls128 | ly150 | 0.91 (0.89 to 0.98) | 0.91 (0.67 to 0.94) | 0.07 (0.04 to 0.08) |
| boosted trees | ls128 | ly300 | 0.48 (0.36 to 0.59) | 0.61 (0.47 to 0.70) | 0.04 (0.00 to 0.08) |
| boosted trees | ls128 | m1 | 0.96 (0.77 to 0.99) | 0.85 (0.70 to 0.92) | 0.04 (0.01 to 0.04) |
| boosted trees | ls128 | ouster | 0.97 (0.69 to 0.97) | 0.60 (0.01 to 0.71) | 0.58 (0.36 to 0.69) |
| boosted trees | ls64 | ls128 | 0.85 (0.80 to 0.91) | 0.83 (0.72 to 0.89) | 0.19 (0.01 to 0.55) |
| boosted trees | ls64 | ls64 | 0.95 (0.86 to 0.99) | 0.86 (0.72 to 0.91) | 0.36 (0.22 to 0.65) |
| boosted trees | ls64 | ly150 | 0.88 (0.86 to 0.97) | 0.82 (0.47 to 0.92) | 0.13 (0.02 to 0.16) |
| boosted trees | ls64 | ly300 | 0.35 (0.28 to 0.43) | 0.48 (0.38 to 0.56) | 0.03 (0.00 to 0.10) |
| boosted trees | ls64 | m1 | 0.44 (0.30 to 0.83) | 0.50 (0.43 to 0.65) | 0.07 (0.01 to 0.10) |
| boosted trees | ls64 | ouster | 0.82 (0.64 to 0.86) | 0.38 (0.00 to 0.50) | 0.47 (0.29 to 0.74) |
| boosted trees | ly150 | ls128 | 0.54 (0.12 to 0.79) | 0.62 (0.16 to 0.79) | 0.12 (0.00 to 0.38) |
| boosted trees | ly150 | ls64 | 0.36 (0.15 to 0.83) | 0.37 (0.18 to 0.72) | 0.22 (0.10 to 0.43) |
| boosted trees | ly150 | ly150 | 0.73 (0.70 to 0.90) | 0.83 (0.80 to 0.89) | 0.01 (0.00 to 0.02) |
| boosted trees | ly150 | ly300 | 0.35 (0.22 to 0.50) | 0.42 (0.21 to 0.59) | 0.04 (0.00 to 0.08) |
| boosted trees | ly150 | m1 | 0.64 (0.13 to 0.84) | 0.37 (0.16 to 0.64) | 0.08 (0.00 to 0.14) |
| boosted trees | ly150 | ouster | 0.83 (0.30 to 0.99) | 0.36 (0.00 to 0.44) | 0.35 (0.13 to 0.54) |
| boosted trees | ly300 | ls128 | 0.97 (0.87 to 1.00) | 0.47 (0.25 to 0.66) | 0.54 (0.23 to 0.89) |
| boosted trees | ly300 | ls64 | 0.99 (0.95 to 1.00) | 0.44 (0.21 to 0.69) | 0.96 (0.88 to 0.99) |
| boosted trees | ly300 | ly150 | 0.97 (0.76 to 0.98) | 0.20 (0.19 to 0.51) | 0.35 (0.11 to 0.84) |
| boosted trees | ly300 | ly300 | 0.78 (0.62 to 0.91) | 0.76 (0.58 to 0.86) | 0.07 (0.04 to 0.17) |
| boosted trees | ly300 | m1 | 0.96 (0.96 to 0.99) | 0.19 (0.11 to 0.27) | 0.67 (0.48 to 0.98) |
| boosted trees | ly300 | ouster | 1.00 (0.98 to 1.00) | 0.23 (0.00 to 0.31) | 0.71 (0.53 to 0.95) |
| boosted trees | m1 | ls128 | 0.46 (0.22 to 0.67) | 0.61 (0.36 to 0.73) | 0.07 (0.00 to 0.21) |
| boosted trees | m1 | ls64 | 0.70 (0.24 to 0.92) | 0.77 (0.37 to 0.89) | 0.26 (0.02 to 0.63) |
| boosted trees | m1 | ly150 | 0.65 (0.16 to 0.93) | 0.77 (0.27 to 0.86) | 0.01 (0.00 to 0.06) |
| boosted trees | m1 | ly300 | 0.24 (0.14 to 0.36) | 0.25 (0.11 to 0.43) | 0.09 (0.00 to 0.17) |
| boosted trees | m1 | m1 | 0.90 (0.65 to 0.98) | 0.91 (0.76 to 0.97) | 0.01 (0.00 to 0.05) |
| boosted trees | m1 | ouster | 0.91 (0.25 to 0.92) | 0.77 (0.01 to 0.90) | 0.26 (0.03 to 0.62) |
| boosted trees | ouster | ls128 | 0.85 (0.68 to 0.94) | 0.58 (0.41 to 0.76) | 0.24 (0.01 to 0.54) |
| boosted trees | ouster | ls64 | 0.92 (0.69 to 0.98) | 0.66 (0.35 to 0.84) | 0.61 (0.15 to 0.89) |
| boosted trees | ouster | ly150 | 0.81 (0.79 to 0.90) | 0.48 (0.40 to 0.51) | 0.19 (0.17 to 0.22) |
| boosted trees | ouster | ly300 | 0.52 (0.38 to 0.61) | 0.60 (0.45 to 0.69) | 0.06 (0.02 to 0.11) |
| boosted trees | ouster | m1 | 0.85 (0.76 to 0.94) | 0.26 (0.11 to 0.56) | 0.30 (0.04 to 0.43) |
| boosted trees | ouster | ouster | 0.94 (0.53 to 0.99) | 0.60 (0.01 to 0.72) | 0.44 (0.21 to 0.69) |
| boosted trees, no intensity | ls128 | ls128 | 0.89 (0.70 to 0.95) | 0.89 (0.74 to 0.94) | 0.25 (0.04 to 0.69) |
| boosted trees, no intensity | ls128 | ls64 | 0.89 (0.72 to 0.97) | 0.74 (0.41 to 0.88) | 0.62 (0.48 to 0.81) |
| boosted trees, no intensity | ls128 | ly150 | 0.90 (0.73 to 0.97) | 0.82 (0.48 to 0.92) | 0.14 (0.12 to 0.22) |
| boosted trees, no intensity | ls128 | ly300 | 0.64 (0.50 to 0.79) | 0.69 (0.49 to 0.83) | 0.15 (0.01 to 0.27) |
| boosted trees, no intensity | ls128 | m1 | 0.99 (0.95 to 1.00) | 0.62 (0.44 to 0.73) | 0.35 (0.12 to 0.56) |
| boosted trees, no intensity | ls128 | ouster | 0.99 (0.84 to 0.99) | 0.51 (0.01 to 0.62) | 0.75 (0.65 to 0.84) |
| boosted trees, no intensity | ls64 | ls128 | 0.79 (0.54 to 0.89) | 0.80 (0.59 to 0.87) | 0.20 (0.02 to 0.57) |
| boosted trees, no intensity | ls64 | ls64 | 0.93 (0.78 to 0.98) | 0.81 (0.60 to 0.88) | 0.53 (0.33 to 0.68) |
| boosted trees, no intensity | ls64 | ly150 | 0.68 (0.63 to 0.93) | 0.72 (0.40 to 0.77) | 0.16 (0.01 to 0.27) |
| boosted trees, no intensity | ls64 | ly300 | 0.59 (0.48 to 0.72) | 0.70 (0.57 to 0.80) | 0.04 (0.00 to 0.17) |
| boosted trees, no intensity | ls64 | m1 | 0.74 (0.65 to 0.95) | 0.62 (0.50 to 0.70) | 0.27 (0.03 to 0.33) |
| boosted trees, no intensity | ls64 | ouster | 0.99 (0.97 to 0.99) | 0.46 (0.01 to 0.62) | 0.63 (0.47 to 0.91) |
| boosted trees, no intensity | ly150 | ls128 | 0.93 (0.73 to 0.99) | 0.73 (0.51 to 0.82) | 0.30 (0.07 to 0.77) |
| boosted trees, no intensity | ly150 | ls64 | 0.98 (0.95 to 0.99) | 0.65 (0.34 to 0.84) | 0.74 (0.65 to 0.85) |
| boosted trees, no intensity | ly150 | ly150 | 0.93 (0.82 to 0.95) | 0.84 (0.36 to 0.90) | 0.20 (0.10 to 0.24) |
| boosted trees, no intensity | ly150 | ly300 | 0.75 (0.62 to 0.89) | 0.79 (0.61 to 0.90) | 0.08 (0.02 to 0.21) |
| boosted trees, no intensity | ly150 | m1 | 0.99 (0.96 to 1.00) | 0.32 (0.14 to 0.57) | 0.39 (0.20 to 0.47) |
| boosted trees, no intensity | ly150 | ouster | 1.00 (0.95 to 1.00) | 0.30 (0.00 to 0.37) | 0.86 (0.74 to 0.91) |
| boosted trees, no intensity | ly300 | ls128 | 0.95 (0.79 to 0.99) | 0.57 (0.31 to 0.78) | 0.39 (0.15 to 0.87) |
| boosted trees, no intensity | ly300 | ls64 | 0.99 (0.97 to 1.00) | 0.56 (0.29 to 0.76) | 0.85 (0.78 to 0.92) |
| boosted trees, no intensity | ly300 | ly150 | 0.96 (0.75 to 0.98) | 0.38 (0.25 to 0.42) | 0.32 (0.22 to 0.62) |
| boosted trees, no intensity | ly300 | ly300 | 0.83 (0.69 to 0.94) | 0.53 (0.28 to 0.75) | 0.52 (0.42 to 0.71) |
| boosted trees, no intensity | ly300 | m1 | 0.99 (0.99 to 1.00) | 0.32 (0.17 to 0.49) | 0.57 (0.47 to 0.75) |
| boosted trees, no intensity | ly300 | ouster | 0.98 (0.95 to 1.00) | 0.23 (0.00 to 0.29) | 0.87 (0.78 to 0.98) |
| boosted trees, no intensity | m1 | ls128 | 0.44 (0.22 to 0.64) | 0.58 (0.36 to 0.70) | 0.11 (0.00 to 0.36) |
| boosted trees, no intensity | m1 | ls64 | 0.63 (0.14 to 0.87) | 0.73 (0.24 to 0.86) | 0.21 (0.01 to 0.62) |
| boosted trees, no intensity | m1 | ly150 | 0.51 (0.24 to 0.86) | 0.64 (0.38 to 0.75) | 0.02 (0.00 to 0.13) |
| boosted trees, no intensity | m1 | ly300 | 0.29 (0.21 to 0.39) | 0.41 (0.30 to 0.51) | 0.08 (0.00 to 0.20) |
| boosted trees, no intensity | m1 | m1 | 0.92 (0.71 to 0.98) | 0.87 (0.64 to 0.95) | 0.03 (0.00 to 0.16) |
| boosted trees, no intensity | m1 | ouster | 0.92 (0.24 to 0.93) | 0.73 (0.00 to 0.90) | 0.38 (0.15 to 0.72) |
| boosted trees, no intensity | ouster | ls128 | 0.52 (0.15 to 0.91) | 0.49 (0.24 to 0.79) | 0.25 (0.01 to 0.66) |
| boosted trees, no intensity | ouster | ls64 | 0.81 (0.32 to 0.96) | 0.76 (0.38 to 0.84) | 0.32 (0.03 to 0.87) |
| boosted trees, no intensity | ouster | ly150 | 0.29 (0.15 to 0.87) | 0.23 (0.18 to 0.30) | 0.24 (0.09 to 0.29) |
| boosted trees, no intensity | ouster | ly300 | 0.42 (0.14 to 0.68) | 0.48 (0.16 to 0.70) | 0.15 (0.06 to 0.23) |
| boosted trees, no intensity | ouster | m1 | 0.42 (0.17 to 0.93) | 0.17 (0.13 to 0.28) | 0.24 (0.00 to 0.37) |
| boosted trees, no intensity | ouster | ouster | 0.91 (0.46 to 0.99) | 0.53 (0.01 to 0.67) | 0.68 (0.39 to 0.83) |
| boosted trees, ranks | ls128 | ls128 | 0.91 (0.83 to 0.93) | 0.93 (0.88 to 0.95) | 0.13 (0.01 to 0.39) |
| boosted trees, ranks | ls128 | ls64 | 0.89 (0.75 to 0.96) | 0.83 (0.59 to 0.92) | 0.46 (0.30 to 0.73) |
| boosted trees, ranks | ls128 | ly150 | 0.94 (0.91 to 0.97) | 0.88 (0.46 to 0.94) | 0.16 (0.12 to 0.19) |
| boosted trees, ranks | ls128 | ly300 | 0.61 (0.50 to 0.72) | 0.72 (0.59 to 0.81) | 0.01 (0.00 to 0.03) |
| boosted trees, ranks | ls128 | m1 | 0.99 (0.93 to 1.00) | 0.67 (0.42 to 0.85) | 0.26 (0.07 to 0.32) |
| boosted trees, ranks | ls128 | ouster | 0.98 (0.85 to 0.98) | 0.67 (0.01 to 0.76) | 0.58 (0.41 to 0.67) |
| boosted trees, ranks | ls64 | ls128 | 0.86 (0.80 to 0.93) | 0.81 (0.65 to 0.88) | 0.20 (0.02 to 0.56) |
| boosted trees, ranks | ls64 | ls64 | 0.96 (0.86 to 0.99) | 0.86 (0.71 to 0.90) | 0.37 (0.22 to 0.65) |
| boosted trees, ranks | ls64 | ly150 | 0.85 (0.82 to 0.97) | 0.73 (0.23 to 0.85) | 0.26 (0.09 to 0.34) |
| boosted trees, ranks | ls64 | ly300 | 0.61 (0.51 to 0.70) | 0.72 (0.59 to 0.79) | 0.02 (0.00 to 0.08) |
| boosted trees, ranks | ls64 | m1 | 0.68 (0.55 to 0.95) | 0.42 (0.26 to 0.63) | 0.36 (0.05 to 0.45) |
| boosted trees, ranks | ls64 | ouster | 0.95 (0.92 to 0.98) | 0.55 (0.01 to 0.76) | 0.52 (0.30 to 0.80) |
| boosted trees, ranks | ly150 | ls128 | 0.61 (0.15 to 0.81) | 0.63 (0.18 to 0.78) | 0.12 (0.00 to 0.38) |
| boosted trees, ranks | ly150 | ls64 | 0.37 (0.16 to 0.83) | 0.37 (0.19 to 0.71) | 0.28 (0.11 to 0.47) |
| boosted trees, ranks | ly150 | ly150 | 0.75 (0.72 to 0.91) | 0.83 (0.82 to 0.88) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | ly300 | 0.40 (0.30 to 0.51) | 0.55 (0.43 to 0.66) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | m1 | 0.70 (0.24 to 0.88) | 0.38 (0.21 to 0.56) | 0.09 (0.02 to 0.14) |
| boosted trees, ranks | ly150 | ouster | 0.93 (0.85 to 0.99) | 0.38 (0.01 to 0.46) | 0.35 (0.14 to 0.56) |
| boosted trees, ranks | ly300 | ls128 | 0.92 (0.79 to 0.97) | 0.60 (0.34 to 0.81) | 0.14 (0.01 to 0.39) |
| boosted trees, ranks | ly300 | ls64 | 0.97 (0.92 to 0.99) | 0.60 (0.30 to 0.79) | 0.78 (0.65 to 0.88) |
| boosted trees, ranks | ly300 | ly150 | 0.96 (0.80 to 0.98) | 0.51 (0.39 to 0.72) | 0.11 (0.04 to 0.33) |
| boosted trees, ranks | ly300 | ly300 | 0.77 (0.61 to 0.90) | 0.76 (0.58 to 0.85) | 0.07 (0.03 to 0.17) |
| boosted trees, ranks | ly300 | m1 | 0.90 (0.88 to 0.98) | 0.36 (0.21 to 0.47) | 0.45 (0.25 to 0.74) |
| boosted trees, ranks | ly300 | ouster | 0.99 (0.96 to 1.00) | 0.26 (0.00 to 0.34) | 0.58 (0.36 to 0.90) |
| boosted trees, ranks | m1 | ls128 | 0.41 (0.22 to 0.61) | 0.57 (0.36 to 0.70) | 0.05 (0.00 to 0.17) |
| boosted trees, ranks | m1 | ls64 | 0.66 (0.17 to 0.89) | 0.76 (0.28 to 0.89) | 0.20 (0.00 to 0.58) |
| boosted trees, ranks | m1 | ly150 | 0.59 (0.24 to 0.91) | 0.74 (0.38 to 0.90) | 0.01 (0.00 to 0.05) |
| boosted trees, ranks | m1 | ly300 | 0.27 (0.18 to 0.38) | 0.41 (0.30 to 0.54) | 0.01 (0.00 to 0.02) |
| boosted trees, ranks | m1 | m1 | 0.90 (0.64 to 0.98) | 0.91 (0.76 to 0.96) | 0.01 (0.01 to 0.06) |
| boosted trees, ranks | m1 | ouster | 0.92 (0.25 to 0.93) | 0.82 (0.01 to 0.93) | 0.27 (0.04 to 0.61) |
| boosted trees, ranks | ouster | ls128 | 0.63 (0.43 to 0.80) | 0.59 (0.38 to 0.77) | 0.08 (0.00 to 0.24) |
| boosted trees, ranks | ouster | ls64 | 0.88 (0.59 to 0.96) | 0.84 (0.70 to 0.87) | 0.31 (0.04 to 0.83) |
| boosted trees, ranks | ouster | ly150 | 0.72 (0.68 to 0.91) | 0.59 (0.25 to 0.74) | 0.09 (0.04 to 0.26) |
| boosted trees, ranks | ouster | ly300 | 0.44 (0.30 to 0.57) | 0.52 (0.31 to 0.67) | 0.12 (0.00 to 0.23) |
| boosted trees, ranks | ouster | m1 | 0.70 (0.50 to 0.83) | 0.35 (0.18 to 0.71) | 0.15 (0.01 to 0.22) |
| boosted trees, ranks | ouster | ouster | 0.95 (0.47 to 0.98) | 0.67 (0.01 to 0.82) | 0.45 (0.19 to 0.68) |
| intensity threshold | ls128 | ls128 | 0.85 (0.81 to 0.94) | 0.35 (0.17 to 0.48) | 0.95 (0.91 to 0.96) |
| intensity threshold | ls128 | ls64 | 0.86 (0.79 to 0.99) | 0.32 (0.16 to 0.54) | 0.85 (0.52 to 0.99) |
| intensity threshold | ls128 | ly150 | 0.86 (0.84 to 0.98) | 0.11 (0.01 to 0.75) | 0.79 (0.04 to 0.94) |
| intensity threshold | ls128 | ly300 | 0.75 (0.66 to 0.80) | 0.34 (0.21 to 0.45) | 0.06 (0.01 to 0.14) |
| intensity threshold | ls128 | m1 | 0.75 (0.37 to 0.88) | 0.08 (0.02 to 0.24) | 0.92 (0.51 to 0.99) |
| intensity threshold | ls128 | ouster | 0.97 (0.79 to 0.98) | 0.33 (0.00 to 0.43) | 0.33 (0.12 to 0.50) |
| intensity threshold | ls64 | ls128 | 0.78 (0.74 to 0.92) | 0.38 (0.23 to 0.50) | 0.63 (0.29 to 0.84) |
| intensity threshold | ls64 | ls64 | 0.87 (0.84 to 0.94) | 0.37 (0.19 to 0.54) | 0.71 (0.55 to 0.88) |
| intensity threshold | ls64 | ly150 | 0.82 (0.80 to 0.98) | 0.15 (0.01 to 0.29) | 0.67 (0.31 to 0.85) |
| intensity threshold | ls64 | ly300 | 0.60 (0.48 to 0.67) | 0.41 (0.28 to 0.50) | 0.04 (0.01 to 0.07) |
| intensity threshold | ls64 | m1 | 0.61 (0.54 to 0.82) | 0.08 (0.03 to 0.28) | 0.72 (0.21 to 0.96) |
| intensity threshold | ls64 | ouster | 0.71 (0.64 to 0.95) | 0.44 (0.01 to 0.51) | 0.19 (0.12 to 0.26) |
| intensity threshold | ly150 | ls128 | 0.71 (0.65 to 0.88) | 0.35 (0.18 to 0.57) | 0.66 (0.34 to 0.83) |
| intensity threshold | ly150 | ls64 | 0.89 (0.88 to 0.94) | 0.42 (0.21 to 0.56) | 0.70 (0.38 to 0.95) |
| intensity threshold | ly150 | ly150 | 0.74 (0.69 to 0.96) | 0.18 (0.03 to 0.64) | 0.37 (0.08 to 0.66) |
| intensity threshold | ly150 | ly300 | 0.36 (0.23 to 0.52) | 0.28 (0.17 to 0.39) | 0.05 (0.00 to 0.12) |
| intensity threshold | ly150 | m1 | 0.26 (0.06 to 0.81) | 0.06 (0.04 to 0.10) | 0.62 (0.39 to 0.96) |
| intensity threshold | ly150 | ouster | 0.09 (0.00 to 0.95) | 0.09 (0.00 to 0.27) | 0.15 (0.08 to 0.31) |
| intensity threshold | ly300 | ls128 | 0.91 (0.77 to 1.00) | 0.31 (0.16 to 0.43) | 0.89 (0.80 to 0.98) |
| intensity threshold | ly300 | ls64 | 0.99 (0.97 to 1.00) | 0.34 (0.16 to 0.54) | 0.99 (0.96 to 1.00) |
| intensity threshold | ly300 | ly150 | 0.92 (0.90 to 1.00) | 0.08 (0.01 to 0.12) | 0.87 (0.80 to 1.00) |
| intensity threshold | ly300 | ly300 | 0.74 (0.62 to 0.88) | 0.19 (0.09 to 0.32) | 0.91 (0.74 to 1.00) |
| intensity threshold | ly300 | m1 | 0.92 (0.73 to 0.99) | 0.09 (0.03 to 0.23) | 0.99 (0.99 to 1.00) |
| intensity threshold | ly300 | ouster | 0.98 (0.93 to 1.00) | 0.24 (0.00 to 0.32) | 0.57 (0.31 to 0.87) |
| intensity threshold | m1 | ls128 | 0.77 (0.72 to 0.93) | 0.33 (0.18 to 0.45) | 0.77 (0.62 to 0.84) |
| intensity threshold | m1 | ls64 | 0.88 (0.85 to 0.94) | 0.34 (0.17 to 0.52) | 0.83 (0.72 to 0.88) |
| intensity threshold | m1 | ly150 | 0.83 (0.81 to 0.98) | 0.14 (0.01 to 0.24) | 0.62 (0.33 to 0.73) |
| intensity threshold | m1 | ly300 | 0.62 (0.55 to 0.68) | 0.39 (0.26 to 0.49) | 0.05 (0.02 to 0.08) |
| intensity threshold | m1 | m1 | 0.69 (0.64 to 0.90) | 0.08 (0.03 to 0.22) | 0.96 (0.87 to 0.98) |
| intensity threshold | m1 | ouster | 0.80 (0.78 to 0.94) | 0.44 (0.01 to 0.53) | 0.19 (0.14 to 0.29) |
| intensity threshold | ouster | ls128 | 0.79 (0.74 to 0.95) | 0.31 (0.17 to 0.43) | 0.81 (0.70 to 0.87) |
| intensity threshold | ouster | ls64 | 0.92 (0.91 to 0.97) | 0.34 (0.16 to 0.51) | 0.93 (0.91 to 0.95) |
| intensity threshold | ouster | ly150 | 0.85 (0.82 to 0.98) | 0.10 (0.01 to 0.17) | 0.73 (0.66 to 0.78) |
| intensity threshold | ouster | ly300 | 0.64 (0.56 to 0.72) | 0.36 (0.23 to 0.48) | 0.08 (0.02 to 0.14) |
| intensity threshold | ouster | m1 | 0.84 (0.71 to 0.92) | 0.08 (0.03 to 0.22) | 0.97 (0.93 to 0.98) |
| intensity threshold | ouster | ouster | 0.90 (0.88 to 0.95) | 0.41 (0.01 to 0.51) | 0.27 (0.20 to 0.39) |
| intensity threshold, ranks | ls128 | ls128 | 0.85 (0.81 to 0.94) | 0.35 (0.17 to 0.48) | 0.95 (0.91 to 0.96) |
| intensity threshold, ranks | ls128 | ls64 | 0.76 (0.66 to 0.97) | 0.32 (0.16 to 0.53) | 0.74 (0.26 to 0.95) |
| intensity threshold, ranks | ls128 | ly150 | 0.85 (0.84 to 0.98) | 0.11 (0.01 to 0.30) | 0.77 (0.19 to 0.89) |
| intensity threshold, ranks | ls128 | ly300 | 0.91 (0.86 to 0.95) | 0.24 (0.12 to 0.37) | 0.50 (0.07 to 0.98) |
| intensity threshold, ranks | ls128 | m1 | 0.68 (0.51 to 0.79) | 0.08 (0.03 to 0.25) | 0.92 (0.61 to 0.98) |
| intensity threshold, ranks | ls128 | ouster | 0.99 (0.96 to 1.00) | 0.24 (0.00 to 0.31) | 0.56 (0.23 to 0.80) |
| intensity threshold, ranks | ls64 | ls128 | 0.84 (0.79 to 0.95) | 0.35 (0.20 to 0.48) | 0.76 (0.47 to 0.95) |
| intensity threshold, ranks | ls64 | ls64 | 0.87 (0.84 to 0.94) | 0.37 (0.19 to 0.54) | 0.71 (0.55 to 0.88) |
| intensity threshold, ranks | ls64 | ly150 | 0.85 (0.83 to 0.98) | 0.10 (0.01 to 0.15) | 0.79 (0.50 to 0.89) |
| intensity threshold, ranks | ls64 | ly300 | 0.89 (0.84 to 0.94) | 0.24 (0.12 to 0.34) | 0.85 (0.64 to 0.89) |
| intensity threshold, ranks | ls64 | m1 | 0.66 (0.62 to 0.86) | 0.08 (0.03 to 0.25) | 0.86 (0.65 to 0.97) |
| intensity threshold, ranks | ls64 | ouster | 0.99 (0.89 to 1.00) | 0.26 (0.00 to 0.32) | 0.69 (0.58 to 0.76) |
| intensity threshold, ranks | ly150 | ls128 | 0.52 (0.32 to 0.83) | 0.29 (0.15 to 0.51) | 0.45 (0.17 to 0.84) |
| intensity threshold, ranks | ly150 | ls64 | 0.77 (0.53 to 0.88) | 0.45 (0.20 to 0.60) | 0.50 (0.05 to 0.88) |
| intensity threshold, ranks | ly150 | ly150 | 0.74 (0.69 to 0.96) | 0.18 (0.03 to 0.64) | 0.37 (0.08 to 0.66) |
| intensity threshold, ranks | ly150 | ly300 | 0.42 (0.29 to 0.59) | 0.16 (0.07 to 0.34) | 0.51 (0.02 to 0.94) |
| intensity threshold, ranks | ly150 | m1 | 0.25 (0.07 to 0.81) | 0.07 (0.04 to 0.11) | 0.50 (0.29 to 0.92) |
| intensity threshold, ranks | ly150 | ouster | 0.25 (0.15 to 1.00) | 0.14 (0.00 to 0.28) | 0.35 (0.15 to 0.71) |
| intensity threshold, ranks | ly300 | ls128 | 0.78 (0.70 to 0.97) | 0.33 (0.18 to 0.50) | 0.50 (0.28 to 0.86) |
| intensity threshold, ranks | ly300 | ls64 | 0.88 (0.84 to 0.93) | 0.41 (0.21 to 0.61) | 0.79 (0.55 to 0.88) |
| intensity threshold, ranks | ly300 | ly150 | 0.85 (0.83 to 0.97) | 0.11 (0.02 to 0.15) | 0.58 (0.49 to 0.74) |
| intensity threshold, ranks | ly300 | ly300 | 0.74 (0.62 to 0.88) | 0.19 (0.09 to 0.32) | 0.91 (0.74 to 1.00) |
| intensity threshold, ranks | ly300 | m1 | 0.64 (0.57 to 0.90) | 0.13 (0.06 to 0.23) | 0.67 (0.54 to 0.89) |
| intensity threshold, ranks | ly300 | ouster | 0.95 (0.81 to 1.00) | 0.27 (0.00 to 0.36) | 0.48 (0.24 to 0.75) |
| intensity threshold, ranks | m1 | ls128 | 0.87 (0.80 to 0.98) | 0.31 (0.16 to 0.45) | 0.95 (0.89 to 0.97) |
| intensity threshold, ranks | m1 | ls64 | 0.91 (0.88 to 0.97) | 0.34 (0.16 to 0.51) | 0.90 (0.85 to 0.98) |
| intensity threshold, ranks | m1 | ly150 | 0.85 (0.83 to 0.98) | 0.09 (0.01 to 0.14) | 0.84 (0.68 to 0.90) |
| intensity threshold, ranks | m1 | ly300 | 0.91 (0.86 to 0.96) | 0.20 (0.10 to 0.33) | 0.92 (0.83 to 0.96) |
| intensity threshold, ranks | m1 | m1 | 0.69 (0.64 to 0.90) | 0.08 (0.03 to 0.22) | 0.96 (0.87 to 0.98) |
| intensity threshold, ranks | m1 | ouster | 0.99 (0.99 to 1.00) | 0.23 (0.00 to 0.31) | 0.78 (0.72 to 0.84) |
| intensity threshold, ranks | ouster | ls128 | 0.74 (0.68 to 0.89) | 0.48 (0.29 to 0.64) | 0.32 (0.19 to 0.46) |
| intensity threshold, ranks | ouster | ls64 | 0.82 (0.79 to 0.88) | 0.52 (0.31 to 0.67) | 0.54 (0.47 to 0.63) |
| intensity threshold, ranks | ouster | ly150 | 0.82 (0.80 to 0.98) | 0.18 (0.02 to 0.28) | 0.49 (0.31 to 0.55) |
| intensity threshold, ranks | ouster | ly300 | 0.72 (0.63 to 0.79) | 0.33 (0.19 to 0.45) | 0.15 (0.07 to 0.25) |
| intensity threshold, ranks | ouster | m1 | 0.48 (0.43 to 0.72) | 0.12 (0.05 to 0.27) | 0.58 (0.43 to 0.62) |
| intensity threshold, ranks | ouster | ouster | 0.90 (0.88 to 0.95) | 0.41 (0.01 to 0.51) | 0.27 (0.20 to 0.39) |
| no filter | ls128 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls64 | -0.18 (-0.27 to +0.03) | -0.06 (-0.11 to -0.00) | -0.08 (-0.27 to +0.10) |
| DROR | ls128 | ly150 | +0.48 (-0.12 to +0.62) | +0.04 (-0.00 to +0.07) | +0.12 (-0.17 to +0.60) |
| DROR | ls128 | ly300 | +0.01 (-0.01 to +0.04) | +0.00 (-0.00 to +0.01) | -0.00 (-0.00 to +0.00) |
| DROR | ls128 | m1 | -0.03 (-0.15 to -0.00) | -0.00 (-0.01 to -0.00) | -0.00 (-0.03 to -0.00) |
| DROR | ls128 | ouster | +0.04 (-0.17 to +0.84) | -0.01 (-0.05 to +0.14) | +0.51 (+0.15 to +0.70) |
| DROR | ls64 | ls128 | +0.04 (+0.01 to +0.11) | +0.01 (+0.00 to +0.02) | +0.00 (+0.00 to +0.00) |
| DROR | ls64 | ly150 | +0.59 (+0.00 to +0.73) | +0.05 (-0.00 to +0.08) | +0.15 (+0.02 to +0.60) |
| DROR | ls64 | ly300 | +0.02 (-0.01 to +0.04) | +0.00 (-0.00 to +0.01) | +0.00 (+0.00 to +0.00) |
| DROR | ls64 | m1 | +0.07 (-0.04 to +0.11) | +0.01 (-0.00 to +0.03) | -0.00 (-0.01 to +0.00) |
| DROR | ls64 | ouster | +0.13 (-0.06 to +0.84) | +0.01 (-0.03 to +0.14) | +0.52 (+0.16 to +0.71) |
| DROR | ly150 | ls128 | -0.31 (-0.58 to +0.01) | -0.08 (-0.18 to -0.00) | -0.06 (-0.14 to -0.01) |
| DROR | ly150 | ls64 | -0.15 (-0.32 to -0.07) | -0.02 (-0.03 to -0.00) | -0.33 (-0.70 to -0.02) |
| DROR | ly150 | ly300 | -0.18 (-0.36 to -0.04) | -0.03 (-0.07 to -0.00) | -0.09 (-0.19 to +0.00) |
| DROR | ly150 | m1 | -0.10 (-0.23 to -0.07) | -0.01 (-0.02 to -0.00) | -0.08 (-0.20 to -0.01) |
| DROR | ly150 | ouster | -0.41 (-0.72 to +0.72) | -0.10 (-0.18 to +0.12) | +0.50 (+0.11 to +0.69) |
| DROR | ly300 | ls128 | +0.04 (-0.03 to +0.15) | +0.00 (-0.01 to +0.02) | -0.00 (-0.00 to +0.00) |
| DROR | ly300 | ls64 | +0.02 (-0.06 to +0.07) | -0.02 (-0.06 to +0.01) | +0.11 (-0.06 to +0.27) |
| DROR | ly300 | ly150 | +0.60 (-0.00 to +0.74) | +0.05 (-0.00 to +0.08) | +0.14 (+0.01 to +0.60) |
| DROR | ly300 | m1 | +0.61 (-0.02 to +0.85) | +0.06 (+0.00 to +0.19) | -0.01 (-0.02 to +0.00) |
| DROR | ly300 | ouster | +0.15 (+0.00 to +0.73) | +0.01 (-0.02 to +0.12) | +0.52 (+0.16 to +0.71) |
| DROR | m1 | ls128 | +0.02 (+0.00 to +0.06) | +0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | m1 | ls64 | +0.02 (-0.00 to +0.07) | -0.02 (-0.07 to +0.00) | +0.01 (-0.10 to +0.14) |
| DROR | m1 | ly150 | +0.50 (+0.00 to +0.62) | +0.04 (-0.00 to +0.07) | +0.15 (+0.02 to +0.60) |
| DROR | m1 | ly300 | +0.02 (-0.01 to +0.06) | +0.00 (-0.00 to +0.01) | +0.00 (+0.00 to +0.00) |
| DROR | m1 | ouster | +0.06 (-0.17 to +0.90) | -0.01 (-0.05 to +0.15) | +0.52 (+0.16 to +0.71) |
| DROR | ouster | ls128 | -0.41 (-0.88 to +0.04) | -0.07 (-0.32 to +0.03) | -0.54 (-0.88 to +0.00) |
| DROR | ouster | ls64 | -0.73 (-0.91 to -0.18) | -0.24 (-0.47 to -0.03) | -0.17 (-0.69 to +0.09) |
| DROR | ouster | ly150 | +0.43 (-0.90 to +0.74) | +0.07 (-0.04 to +0.08) | -0.59 (-0.96 to +0.60) |
| DROR | ouster | ly300 | -0.44 (-0.77 to -0.02) | -0.05 (-0.18 to +0.05) | -0.45 (-0.87 to +0.00) |
| DROR | ouster | m1 | +0.31 (-0.80 to +0.80) | +0.09 (-0.02 to +0.19) | -0.58 (-0.90 to -0.00) |
| LIDROR | ls128 | ls64 | -0.13 (-0.23 to +0.06) | -0.08 (-0.12 to -0.03) | +0.10 (-0.31 to +0.41) |
| LIDROR | ls128 | ly150 | +0.47 (-0.17 to +0.61) | +0.01 (-0.13 to +0.66) | +0.42 (-0.62 to +0.87) |
| LIDROR | ls128 | ly300 | +0.01 (-0.13 to +0.09) | +0.16 (+0.08 to +0.24) | -0.85 (-0.98 to -0.54) |
| LIDROR | ls128 | m1 | +0.06 (-0.54 to +0.22) | +0.01 (-0.02 to +0.05) | -0.04 (-0.38 to +0.06) |
| LIDROR | ls128 | ouster | +0.22 (-0.11 to +0.82) | -0.02 (-0.10 to +0.24) | +0.11 (-0.11 to +0.25) |
| LIDROR | ls64 | ls128 | -0.06 (-0.10 to +0.04) | +0.03 (-0.08 to +0.16) | -0.32 (-0.63 to -0.12) |
| LIDROR | ls64 | ly150 | +0.45 (-0.03 to +0.56) | +0.06 (-0.02 to +0.12) | +0.30 (-0.35 to +0.45) |
| LIDROR | ls64 | ly300 | -0.14 (-0.35 to -0.02) | +0.23 (+0.11 to +0.31) | -0.87 (-0.96 to -0.70) |
| LIDROR | ls64 | m1 | -0.38 (-0.53 to -0.06) | -0.04 (-0.13 to +0.03) | -0.24 (-0.72 to -0.01) |
| LIDROR | ls64 | ouster | -0.02 (-0.26 to +0.86) | +0.09 (-0.02 to +0.39) | -0.03 (-0.17 to +0.05) |
| LIDROR | ly150 | ls128 | -0.34 (-0.56 to +0.01) | -0.09 (-0.17 to +0.02) | -0.28 (-0.60 to -0.10) |
| LIDROR | ly150 | ls64 | -0.02 (-0.24 to +0.08) | +0.03 (-0.06 to +0.11) | -0.04 (-0.66 to +0.43) |
| LIDROR | ly150 | ly300 | -0.36 (-0.59 to -0.17) | +0.10 (+0.00 to +0.19) | -0.86 (-0.94 to -0.68) |
| LIDROR | ly150 | m1 | -0.43 (-0.59 to -0.05) | -0.02 (-0.17 to +0.03) | -0.33 (-0.52 to +0.02) |
| LIDROR | ly150 | ouster | -0.63 (-0.89 to +0.33) | -0.26 (-0.47 to +0.22) | -0.07 (-0.19 to +0.04) |
| LIDROR | ly300 | ls128 | +0.07 (-0.11 to +0.21) | -0.04 (-0.13 to +0.03) | -0.06 (-0.16 to +0.07) |
| LIDROR | ly300 | ls64 | +0.12 (+0.03 to +0.17) | -0.02 (-0.06 to +0.03) | +0.31 (+0.08 to +0.48) |
| LIDROR | ly300 | ly150 | +0.55 (+0.01 to +0.66) | -0.01 (-0.13 to +0.00) | +0.51 (+0.34 to +0.94) |
| LIDROR | ly300 | m1 | +0.23 (+0.02 to +0.32) | +0.01 (-0.01 to +0.02) | +0.04 (+0.01 to +0.13) |
| LIDROR | ly300 | ouster | +0.25 (+0.06 to +0.84) | -0.11 (-0.22 to +0.24) | +0.36 (+0.14 to +0.62) |
| LIDROR | m1 | ls128 | -0.06 (-0.13 to +0.05) | -0.01 (-0.10 to +0.05) | -0.17 (-0.30 to -0.11) |
| LIDROR | m1 | ls64 | +0.02 (-0.01 to +0.05) | -0.03 (-0.07 to +0.01) | +0.15 (-0.00 to +0.30) |
| LIDROR | m1 | ly150 | +0.46 (-0.01 to +0.57) | +0.05 (-0.02 to +0.08) | +0.25 (-0.33 to +0.45) |
| LIDROR | m1 | ly300 | -0.12 (-0.23 to -0.05) | +0.20 (+0.11 to +0.28) | -0.86 (-0.95 to -0.67) |
| LIDROR | m1 | ouster | +0.07 (-0.12 to +0.80) | +0.09 (+0.00 to +0.37) | -0.03 (-0.09 to +0.01) |
| LIDROR | ouster | ls128 | -0.40 (-0.76 to -0.08) | -0.10 (-0.33 to +0.03) | -0.56 (-0.86 to -0.07) |
| LIDROR | ouster | ls64 | -0.66 (-0.83 to -0.16) | -0.25 (-0.46 to -0.05) | -0.04 (-0.66 to +0.31) |
| LIDROR | ouster | ly150 | +0.31 (-0.87 to +0.59) | +0.04 (-0.08 to +0.05) | -0.19 (-0.64 to +0.61) |
| LIDROR | ouster | ly300 | -0.36 (-0.51 to -0.18) | +0.06 (-0.13 to +0.20) | -0.87 (-0.97 to -0.66) |
| LIDROR | ouster | m1 | -0.09 (-0.70 to +0.19) | +0.05 (-0.05 to +0.07) | -0.55 (-0.88 to +0.04) |
| LIDROR, published settings | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ls128 | ls64 | -0.20 (-0.31 to +0.04) | -0.08 (-0.13 to -0.02) | +0.04 (-0.40 to +0.37) |
| LIDROR, ranks | ls128 | ly150 | +0.46 (-0.16 to +0.60) | +0.02 (-0.12 to +0.23) | +0.40 (-0.49 to +0.79) |
| LIDROR, ranks | ls128 | ly300 | +0.17 (+0.03 to +0.27) | +0.05 (-0.02 to +0.16) | -0.41 (-0.92 to +0.19) |
| LIDROR, ranks | ls128 | m1 | -0.04 (-0.50 to +0.07) | +0.00 (-0.02 to +0.04) | -0.04 (-0.27 to +0.01) |
| LIDROR, ranks | ls128 | ouster | +0.25 (+0.03 to +0.84) | -0.11 (-0.20 to +0.16) | +0.35 (+0.00 to +0.59) |
| LIDROR, ranks | ls64 | ls128 | +0.00 (-0.05 to +0.08) | +0.01 (-0.10 to +0.12) | -0.18 (-0.46 to -0.01) |
| LIDROR, ranks | ls64 | ly150 | +0.48 (-0.02 to +0.59) | +0.00 (-0.11 to +0.02) | +0.43 (-0.16 to +0.69) |
| LIDROR, ranks | ls64 | ly300 | +0.15 (-0.00 to +0.27) | +0.05 (-0.02 to +0.09) | -0.06 (-0.25 to +0.06) |
| LIDROR, ranks | ls64 | m1 | -0.35 (-0.50 to -0.02) | -0.03 (-0.13 to +0.03) | -0.10 (-0.30 to -0.01) |
| LIDROR, ranks | ls64 | ouster | +0.24 (+0.02 to +0.91) | -0.10 (-0.19 to +0.17) | +0.47 (+0.28 to +0.59) |
| LIDROR, ranks | ly150 | ls128 | -0.37 (-0.63 to +0.03) | -0.09 (-0.20 to +0.08) | -0.50 (-0.78 to -0.07) |
| LIDROR, ranks | ly150 | ls64 | -0.09 (-0.38 to +0.05) | +0.08 (-0.06 to +0.24) | -0.17 (-0.81 to +0.37) |
| LIDROR, ranks | ly150 | ly300 | -0.33 (-0.60 to -0.11) | -0.03 (-0.08 to +0.04) | -0.40 (-0.80 to -0.03) |
| LIDROR, ranks | ly150 | m1 | -0.44 (-0.59 to -0.08) | -0.00 (-0.16 to +0.05) | -0.46 (-0.67 to -0.02) |
| LIDROR, ranks | ly150 | ouster | -0.52 (-0.80 to +0.53) | -0.24 (-0.39 to +0.20) | +0.13 (-0.08 to +0.47) |
| LIDROR, ranks | ly300 | ls128 | -0.05 (-0.17 to +0.13) | -0.01 (-0.11 to +0.11) | -0.44 (-0.68 to -0.07) |
| LIDROR, ranks | ly300 | ls64 | +0.02 (-0.09 to +0.07) | +0.04 (-0.04 to +0.18) | +0.11 (-0.25 to +0.33) |
| LIDROR, ranks | ly300 | ly150 | +0.48 (+0.01 to +0.59) | +0.01 (-0.10 to +0.02) | +0.22 (+0.08 to +0.66) |
| LIDROR, ranks | ly300 | m1 | -0.05 (-0.11 to -0.00) | +0.05 (+0.00 to +0.07) | -0.28 (-0.43 to -0.01) |
| LIDROR, ranks | ly300 | ouster | +0.22 (+0.06 to +0.72) | -0.08 (-0.18 to +0.25) | +0.26 (+0.06 to +0.51) |
| LIDROR, ranks | m1 | ls128 | +0.03 (-0.03 to +0.15) | -0.04 (-0.11 to +0.01) | +0.00 (-0.02 to +0.02) |
| LIDROR, ranks | m1 | ls64 | +0.05 (+0.02 to +0.08) | -0.03 (-0.07 to -0.00) | +0.23 (+0.01 to +0.42) |
| LIDROR, ranks | m1 | ly150 | +0.48 (+0.00 to +0.60) | -0.00 (-0.11 to +0.01) | +0.47 (+0.02 to +0.71) |
| LIDROR, ranks | m1 | ly300 | +0.17 (+0.03 to +0.28) | +0.01 (-0.03 to +0.05) | +0.01 (-0.11 to +0.16) |
| LIDROR, ranks | m1 | ouster | +0.26 (+0.06 to +0.91) | -0.12 (-0.20 to +0.14) | +0.56 (+0.42 to +0.66) |
| LIDROR, ranks | ouster | ls128 | -0.42 (-0.77 to -0.12) | +0.03 (-0.29 to +0.24) | -0.76 (-0.94 to -0.47) |
| LIDROR, ranks | ouster | ls64 | -0.68 (-0.83 to -0.23) | -0.20 (-0.45 to +0.09) | -0.28 (-0.68 to -0.08) |
| LIDROR, ranks | ouster | ly150 | +0.29 (-0.87 to +0.57) | +0.14 (-0.03 to +0.14) | -0.25 (-0.65 to +0.38) |
| LIDROR, ranks | ouster | ly300 | -0.33 (-0.50 to -0.12) | +0.03 (-0.14 to +0.16) | -0.84 (-0.96 to -0.53) |
| LIDROR, ranks | ouster | m1 | -0.38 (-0.73 to -0.22) | +0.07 (-0.02 to +0.10) | -0.71 (-0.90 to -0.35) |
| boosted trees | ls128 | ls64 | -0.04 (-0.08 to -0.01) | -0.02 (-0.13 to +0.03) | +0.13 (+0.09 to +0.18) |
| boosted trees | ls128 | ly150 | +0.17 (+0.08 to +0.20) | +0.08 (-0.13 to +0.13) | +0.06 (+0.03 to +0.06) |
| boosted trees | ls128 | ly300 | -0.31 (-0.42 to -0.23) | -0.15 (-0.22 to -0.05) | -0.03 (-0.10 to +0.00) |
| boosted trees | ls128 | m1 | +0.06 (-0.02 to +0.26) | -0.06 (-0.08 to -0.03) | +0.02 (-0.04 to +0.04) |
| boosted trees | ls128 | ouster | +0.03 (-0.02 to +0.22) | -0.01 (-0.09 to +0.03) | +0.13 (-0.02 to +0.23) |
| boosted trees | ls64 | ls128 | -0.05 (-0.08 to +0.02) | -0.10 (-0.19 to -0.04) | +0.07 (-0.02 to +0.21) |
| boosted trees | ls64 | ly150 | +0.15 (+0.07 to +0.17) | -0.00 (-0.33 to +0.10) | +0.12 (+0.02 to +0.15) |
| boosted trees | ls64 | ly300 | -0.43 (-0.62 to -0.28) | -0.27 (-0.37 to -0.14) | -0.04 (-0.08 to -0.03) |
| boosted trees | ls64 | m1 | -0.46 (-0.66 to -0.01) | -0.42 (-0.52 to -0.18) | +0.06 (-0.02 to +0.09) |
| boosted trees | ls64 | ouster | -0.12 (-0.13 to +0.15) | -0.22 (-0.32 to -0.00) | +0.03 (-0.06 to +0.18) |
| boosted trees | ly150 | ls128 | -0.36 (-0.76 to -0.10) | -0.32 (-0.74 to -0.15) | +0.00 (-0.03 to +0.04) |
| boosted trees | ly150 | ls64 | -0.59 (-0.84 to -0.09) | -0.49 (-0.67 to -0.18) | -0.14 (-0.50 to +0.17) |
| boosted trees | ly150 | ly300 | -0.43 (-0.69 to -0.23) | -0.34 (-0.50 to -0.18) | -0.03 (-0.12 to +0.00) |
| boosted trees | ly150 | m1 | -0.26 (-0.75 to +0.18) | -0.54 (-0.68 to -0.32) | +0.07 (-0.04 to +0.13) |
| boosted trees | ly150 | ouster | -0.11 (-0.27 to +0.01) | -0.24 (-0.36 to -0.00) | -0.10 (-0.52 to +0.20) |
| boosted trees | ly300 | ls128 | +0.06 (+0.03 to +0.11) | -0.46 (-0.64 to -0.28) | +0.42 (+0.21 to +0.68) |
| boosted trees | ly300 | ls64 | +0.03 (-0.00 to +0.13) | -0.42 (-0.57 to -0.20) | +0.60 (+0.30 to +0.75) |
| boosted trees | ly300 | ly150 | +0.24 (-0.03 to +0.27) | -0.63 (-0.68 to -0.30) | +0.34 (+0.09 to +0.84) |
| boosted trees | ly300 | m1 | +0.07 (-0.02 to +0.32) | -0.72 (-0.75 to -0.62) | +0.66 (+0.48 to +0.97) |
| boosted trees | ly300 | ouster | +0.05 (-0.01 to +0.47) | -0.37 (-0.48 to -0.00) | +0.27 (+0.12 to +0.55) |
| boosted trees | m1 | ls128 | -0.44 (-0.63 to -0.25) | -0.32 (-0.53 to -0.20) | -0.05 (-0.13 to -0.01) |
| boosted trees | m1 | ls64 | -0.26 (-0.68 to -0.06) | -0.09 (-0.46 to +0.02) | -0.11 (-0.23 to +0.00) |
| boosted trees | m1 | ly150 | -0.08 (-0.63 to +0.03) | -0.06 (-0.54 to -0.03) | +0.00 (-0.02 to +0.05) |
| boosted trees | m1 | ly300 | -0.55 (-0.64 to -0.44) | -0.51 (-0.60 to -0.36) | +0.01 (-0.06 to +0.07) |
| boosted trees | m1 | ouster | -0.03 (-0.28 to -0.01) | +0.17 (-0.00 to +0.21) | -0.18 (-0.31 to -0.03) |
| boosted trees | ouster | ls128 | -0.06 (-0.18 to +0.04) | -0.35 (-0.50 to -0.16) | +0.12 (-0.02 to +0.21) |
| boosted trees | ouster | ls64 | -0.03 (-0.19 to +0.02) | -0.20 (-0.44 to -0.03) | +0.25 (-0.07 to +0.56) |
| boosted trees | ouster | ly150 | +0.08 (-0.03 to +0.12) | -0.34 (-0.49 to -0.30) | +0.18 (+0.16 to +0.22) |
| boosted trees | ouster | ly300 | -0.26 (-0.45 to -0.14) | -0.16 (-0.28 to -0.06) | -0.01 (-0.08 to +0.01) |
| boosted trees | ouster | m1 | -0.05 (-0.15 to +0.23) | -0.66 (-0.71 to -0.37) | +0.29 (+0.03 to +0.42) |
| boosted trees, no intensity | ls128 | ls64 | -0.03 (-0.09 to -0.01) | -0.07 (-0.18 to +0.01) | +0.09 (-0.04 to +0.18) |
| boosted trees, no intensity | ls128 | ly150 | -0.03 (-0.09 to +0.10) | -0.02 (-0.11 to +0.12) | -0.06 (-0.11 to +0.12) |
| boosted trees, no intensity | ls128 | ly300 | -0.19 (-0.31 to -0.12) | +0.16 (+0.01 to +0.30) | -0.37 (-0.51 to -0.19) |
| boosted trees, no intensity | ls128 | m1 | +0.08 (+0.01 to +0.26) | -0.25 (-0.32 to -0.16) | +0.32 (+0.02 to +0.53) |
| boosted trees, no intensity | ls128 | ouster | +0.08 (-0.00 to +0.39) | -0.02 (-0.13 to +0.09) | +0.07 (-0.05 to +0.31) |
| boosted trees, no intensity | ls64 | ls128 | -0.10 (-0.22 to -0.02) | -0.10 (-0.17 to -0.05) | -0.05 (-0.15 to -0.01) |
| boosted trees, no intensity | ls64 | ly150 | -0.25 (-0.32 to +0.07) | -0.12 (-0.13 to +0.04) | -0.04 (-0.15 to +0.17) |
| boosted trees, no intensity | ls64 | ly300 | -0.24 (-0.35 to -0.16) | +0.17 (-0.02 to +0.35) | -0.48 (-0.55 to -0.38) |
| boosted trees, no intensity | ls64 | m1 | -0.17 (-0.33 to +0.18) | -0.25 (-0.29 to -0.12) | +0.24 (-0.11 to +0.32) |
| boosted trees, no intensity | ls64 | ouster | +0.08 (-0.01 to +0.51) | -0.07 (-0.19 to +0.03) | -0.05 (-0.27 to +0.29) |
| boosted trees, no intensity | ly150 | ls128 | +0.04 (-0.01 to +0.06) | -0.17 (-0.29 to -0.07) | +0.05 (+0.02 to +0.11) |
| boosted trees, no intensity | ly150 | ls64 | +0.05 (+0.01 to +0.17) | -0.16 (-0.27 to -0.04) | +0.21 (-0.03 to +0.51) |
| boosted trees, no intensity | ly150 | ly300 | -0.08 (-0.21 to -0.01) | +0.26 (+0.10 to +0.39) | -0.44 (-0.52 to -0.33) |
| boosted trees, no intensity | ly150 | m1 | +0.08 (+0.01 to +0.27) | -0.55 (-0.67 to -0.20) | +0.36 (+0.07 to +0.44) |
| boosted trees, no intensity | ly150 | ouster | +0.09 (+0.01 to +0.50) | -0.23 (-0.33 to -0.00) | +0.18 (+0.07 to +0.39) |
| boosted trees, no intensity | ly300 | ls128 | +0.05 (+0.03 to +0.12) | -0.33 (-0.49 to -0.11) | +0.14 (+0.08 to +0.27) |
| boosted trees, no intensity | ly300 | ls64 | +0.06 (+0.01 to +0.19) | -0.25 (-0.33 to -0.11) | +0.32 (+0.18 to +0.48) |
| boosted trees, no intensity | ly300 | ly150 | +0.03 (-0.07 to +0.12) | -0.47 (-0.48 to -0.00) | +0.12 (-0.02 to +0.52) |
| boosted trees, no intensity | ly300 | m1 | +0.07 (+0.01 to +0.28) | -0.55 (-0.59 to -0.44) | +0.53 (+0.44 to +0.73) |
| boosted trees, no intensity | ly300 | ouster | +0.08 (-0.04 to +0.53) | -0.30 (-0.42 to -0.00) | +0.19 (+0.01 to +0.53) |
| boosted trees, no intensity | m1 | ls128 | -0.45 (-0.59 to -0.23) | -0.31 (-0.47 to -0.15) | -0.14 (-0.34 to -0.04) |
| boosted trees, no intensity | m1 | ls64 | -0.30 (-0.69 to -0.11) | -0.08 (-0.45 to +0.02) | -0.32 (-0.62 to -0.00) |
| boosted trees, no intensity | m1 | ly150 | -0.42 (-0.57 to -0.00) | -0.20 (-0.29 to +0.11) | -0.18 (-0.24 to +0.03) |
| boosted trees, no intensity | m1 | ly300 | -0.54 (-0.66 to -0.43) | -0.13 (-0.33 to +0.09) | -0.45 (-0.52 to -0.34) |
| boosted trees, no intensity | m1 | ouster | +0.01 (-0.26 to +0.05) | +0.20 (-0.00 to +0.32) | -0.30 (-0.57 to +0.01) |
| boosted trees, no intensity | ouster | ls128 | -0.37 (-0.73 to +0.01) | -0.40 (-0.67 to -0.10) | +0.00 (-0.15 to +0.08) |
| boosted trees, no intensity | ouster | ls64 | -0.12 (-0.49 to +0.00) | -0.05 (-0.26 to +0.02) | -0.21 (-0.54 to +0.32) |
| boosted trees, no intensity | ouster | ly150 | -0.64 (-0.79 to +0.00) | -0.61 (-0.72 to -0.18) | +0.04 (-0.07 to +0.19) |
| boosted trees, no intensity | ouster | ly300 | -0.41 (-0.77 to -0.13) | -0.06 (-0.32 to +0.14) | -0.37 (-0.54 to -0.21) |
| boosted trees, no intensity | ouster | m1 | -0.50 (-0.79 to +0.14) | -0.70 (-0.78 to -0.38) | +0.21 (-0.01 to +0.34) |
| boosted trees, ranks | ls128 | ls64 | -0.06 (-0.13 to -0.03) | -0.02 (-0.12 to +0.02) | +0.09 (+0.08 to +0.11) |
| boosted trees, ranks | ls128 | ly150 | +0.19 (+0.07 to +0.21) | +0.05 (-0.36 to +0.12) | +0.15 (+0.11 to +0.18) |
| boosted trees, ranks | ls128 | ly300 | -0.16 (-0.31 to -0.07) | -0.04 (-0.12 to +0.07) | -0.06 (-0.14 to -0.03) |
| boosted trees, ranks | ls128 | m1 | +0.09 (+0.01 to +0.32) | -0.24 (-0.37 to -0.08) | +0.25 (+0.04 to +0.31) |
| boosted trees, ranks | ls128 | ouster | +0.03 (-0.01 to +0.38) | -0.00 (-0.07 to +0.08) | +0.13 (-0.03 to +0.26) |
| boosted trees, ranks | ls64 | ls128 | -0.04 (-0.10 to +0.06) | -0.13 (-0.25 to -0.05) | +0.06 (+0.00 to +0.17) |
| boosted trees, ranks | ls64 | ly150 | +0.10 (+0.06 to +0.10) | -0.11 (-0.58 to +0.03) | +0.25 (+0.09 to +0.33) |
| boosted trees, ranks | ls64 | ly300 | -0.16 (-0.34 to -0.03) | -0.04 (-0.13 to +0.07) | -0.04 (-0.09 to -0.03) |
| boosted trees, ranks | ls64 | m1 | -0.22 (-0.42 to +0.24) | -0.49 (-0.56 to -0.25) | +0.35 (+0.00 to +0.44) |
| boosted trees, ranks | ls64 | ouster | +0.00 (-0.01 to +0.48) | -0.11 (-0.22 to +0.00) | +0.07 (+0.02 to +0.20) |
| boosted trees, ranks | ly150 | ls128 | -0.30 (-0.71 to -0.10) | -0.31 (-0.70 to -0.15) | -0.01 (-0.02 to -0.00) |
| boosted trees, ranks | ly150 | ls64 | -0.58 (-0.82 to -0.09) | -0.49 (-0.66 to -0.18) | -0.09 (-0.51 to +0.17) |
| boosted trees, ranks | ly150 | ly300 | -0.37 (-0.57 to -0.22) | -0.21 (-0.33 to -0.07) | -0.06 (-0.15 to -0.03) |
| boosted trees, ranks | ly150 | m1 | -0.20 (-0.63 to +0.22) | -0.54 (-0.62 to -0.39) | +0.08 (-0.02 to +0.13) |
| boosted trees, ranks | ly150 | ouster | -0.02 (-0.03 to +0.44) | -0.28 (-0.42 to +0.00) | -0.09 (-0.52 to +0.20) |
| boosted trees, ranks | ly300 | ls128 | +0.02 (-0.05 to +0.07) | -0.33 (-0.56 to -0.12) | +0.01 (-0.01 to +0.04) |
| boosted trees, ranks | ly300 | ls64 | +0.02 (-0.01 to +0.08) | -0.26 (-0.41 to -0.10) | +0.41 (+0.23 to +0.51) |
| boosted trees, ranks | ly300 | ly150 | +0.21 (+0.02 to +0.24) | -0.33 (-0.48 to -0.09) | +0.10 (+0.03 to +0.32) |
| boosted trees, ranks | ly300 | m1 | +0.00 (-0.09 to +0.28) | -0.55 (-0.63 to -0.44) | +0.43 (+0.21 to +0.73) |
| boosted trees, ranks | ly300 | ouster | +0.04 (-0.02 to +0.53) | -0.41 (-0.55 to -0.00) | +0.13 (-0.06 to +0.47) |
| boosted trees, ranks | m1 | ls128 | -0.50 (-0.63 to -0.30) | -0.37 (-0.54 to -0.23) | -0.08 (-0.22 to -0.01) |
| boosted trees, ranks | m1 | ls64 | -0.30 (-0.73 to -0.09) | -0.10 (-0.51 to +0.02) | -0.17 (-0.26 to -0.07) |
| boosted trees, ranks | m1 | ly150 | -0.15 (-0.53 to -0.00) | -0.10 (-0.44 to +0.02) | +0.00 (-0.01 to +0.04) |
| boosted trees, ranks | m1 | ly300 | -0.50 (-0.61 to -0.39) | -0.34 (-0.47 to -0.14) | -0.06 (-0.15 to -0.03) |
| boosted trees, ranks | m1 | ouster | -0.03 (-0.26 to -0.01) | +0.15 (+0.00 to +0.24) | -0.18 (-0.33 to +0.00) |
| boosted trees, ranks | ouster | ls128 | -0.27 (-0.43 to -0.11) | -0.35 (-0.52 to -0.16) | -0.06 (-0.15 to -0.00) |
| boosted trees, ranks | ouster | ls64 | -0.08 (-0.28 to -0.02) | -0.02 (-0.09 to +0.04) | -0.06 (-0.19 to +0.19) |
| boosted trees, ranks | ouster | ly150 | -0.03 (-0.03 to +0.08) | -0.24 (-0.56 to -0.08) | +0.08 (+0.04 to +0.25) |
| boosted trees, ranks | ouster | ly300 | -0.33 (-0.54 to -0.19) | -0.23 (-0.37 to -0.12) | +0.05 (-0.05 to +0.13) |
| boosted trees, ranks | ouster | m1 | -0.20 (-0.31 to +0.06) | -0.56 (-0.63 to -0.25) | +0.14 (+0.00 to +0.21) |
| intensity threshold | ls128 | ls64 | -0.01 (-0.05 to +0.08) | -0.05 (-0.07 to +0.01) | +0.14 (-0.20 to +0.43) |
| intensity threshold | ls128 | ly150 | +0.11 (-0.04 to +0.15) | -0.07 (-0.52 to +0.69) | +0.42 (-0.62 to +0.85) |
| intensity threshold | ls128 | ly300 | +0.01 (-0.13 to +0.09) | +0.16 (+0.08 to +0.24) | -0.85 (-0.98 to -0.54) |
| intensity threshold | ls128 | m1 | +0.06 (-0.52 to +0.22) | +0.01 (-0.02 to +0.05) | -0.04 (-0.38 to +0.06) |
| intensity threshold | ls128 | ouster | +0.07 (-0.13 to +0.08) | -0.08 (-0.12 to +0.01) | +0.06 (-0.20 to +0.23) |
| intensity threshold | ls64 | ls128 | -0.07 (-0.11 to -0.01) | +0.03 (-0.09 to +0.16) | -0.32 (-0.63 to -0.12) |
| intensity threshold | ls64 | ly150 | +0.08 (-0.02 to +0.10) | -0.03 (-0.35 to +0.06) | +0.30 (-0.35 to +0.45) |
| intensity threshold | ls64 | ly300 | -0.14 (-0.35 to -0.02) | +0.23 (+0.11 to +0.31) | -0.87 (-0.96 to -0.70) |
| intensity threshold | ls64 | m1 | -0.08 (-0.20 to -0.02) | +0.00 (-0.00 to +0.11) | -0.24 (-0.72 to -0.01) |
| intensity threshold | ls64 | ouster | -0.19 (-0.26 to +0.05) | +0.03 (-0.03 to +0.16) | -0.08 (-0.22 to +0.02) |
| intensity threshold | ly150 | ls128 | -0.14 (-0.20 to +0.00) | -0.00 (-0.11 to +0.16) | -0.28 (-0.60 to -0.10) |
| intensity threshold | ly150 | ls64 | +0.02 (-0.05 to +0.07) | +0.05 (-0.06 to +0.16) | -0.01 (-0.49 to +0.39) |
| intensity threshold | ly150 | ly300 | -0.38 (-0.64 to -0.17) | +0.09 (-0.01 to +0.19) | -0.86 (-0.94 to -0.68) |
| intensity threshold | ly150 | m1 | -0.43 (-0.60 to -0.05) | -0.02 (-0.17 to +0.03) | -0.33 (-0.53 to +0.02) |
| intensity threshold | ly150 | ouster | -0.81 (-0.90 to -0.00) | -0.33 (-0.48 to +0.00) | -0.12 (-0.22 to -0.05) |
| intensity threshold | ly300 | ls128 | +0.06 (-0.12 to +0.18) | -0.04 (-0.13 to +0.03) | -0.06 (-0.16 to +0.07) |
| intensity threshold | ly300 | ls64 | +0.11 (+0.02 to +0.16) | -0.03 (-0.06 to +0.02) | +0.28 (+0.08 to +0.45) |
| intensity threshold | ly300 | ly150 | +0.18 (+0.01 to +0.20) | -0.09 (-0.52 to -0.00) | +0.50 (+0.34 to +0.91) |
| intensity threshold | ly300 | m1 | +0.23 (+0.02 to +0.32) | +0.01 (-0.01 to +0.02) | +0.04 (+0.01 to +0.13) |
| intensity threshold | ly300 | ouster | +0.08 (+0.03 to +0.12) | -0.17 (-0.22 to -0.00) | +0.31 (+0.11 to +0.54) |
| intensity threshold | m1 | ls128 | -0.08 (-0.14 to -0.00) | -0.02 (-0.11 to +0.05) | -0.17 (-0.30 to -0.11) |
| intensity threshold | m1 | ls64 | +0.01 (-0.01 to +0.04) | -0.03 (-0.07 to +0.01) | +0.12 (-0.02 to +0.30) |
| intensity threshold | m1 | ly150 | +0.09 (-0.01 to +0.11) | -0.04 (-0.40 to +0.05) | +0.24 (-0.33 to +0.43) |
| intensity threshold | m1 | ly300 | -0.12 (-0.23 to -0.05) | +0.20 (+0.11 to +0.28) | -0.86 (-0.95 to -0.67) |
| intensity threshold | m1 | ouster | -0.10 (-0.12 to -0.01) | +0.03 (+0.00 to +0.06) | -0.08 (-0.16 to -0.03) |
| intensity threshold | ouster | ls128 | -0.06 (-0.14 to +0.05) | -0.04 (-0.12 to +0.03) | -0.14 (-0.25 to -0.07) |
| intensity threshold | ouster | ls64 | +0.05 (+0.00 to +0.08) | -0.03 (-0.07 to +0.01) | +0.22 (+0.02 to +0.40) |
| intensity threshold | ouster | ly150 | +0.10 (+0.01 to +0.13) | -0.08 (-0.47 to -0.00) | +0.36 (+0.12 to +0.58) |
| intensity threshold | ouster | ly300 | -0.10 (-0.18 to -0.04) | +0.18 (+0.10 to +0.26) | -0.83 (-0.93 to -0.66) |
| intensity threshold | ouster | m1 | +0.15 (+0.00 to +0.22) | +0.01 (-0.01 to +0.02) | +0.02 (+0.00 to +0.07) |
| intensity threshold, ranks | ls128 | ls64 | -0.11 (-0.19 to +0.05) | -0.05 (-0.09 to +0.01) | +0.03 (-0.45 to +0.39) |
| intensity threshold, ranks | ls128 | ly150 | +0.11 (-0.03 to +0.14) | -0.07 (-0.51 to +0.24) | +0.39 (-0.47 to +0.77) |
| intensity threshold, ranks | ls128 | ly300 | +0.17 (+0.03 to +0.27) | +0.05 (-0.02 to +0.16) | -0.41 (-0.92 to +0.19) |
| intensity threshold, ranks | ls128 | m1 | -0.01 (-0.34 to +0.07) | +0.00 (-0.01 to +0.06) | -0.04 (-0.27 to +0.01) |
| intensity threshold, ranks | ls128 | ouster | +0.09 (+0.02 to +0.10) | -0.17 (-0.21 to -0.00) | +0.30 (-0.10 to +0.56) |
| intensity threshold, ranks | ls64 | ls128 | -0.01 (-0.04 to +0.03) | +0.00 (-0.11 to +0.12) | -0.18 (-0.46 to -0.01) |
| intensity threshold, ranks | ls64 | ly150 | +0.11 (-0.01 to +0.13) | -0.08 (-0.49 to +0.01) | +0.42 (-0.16 to +0.67) |
| intensity threshold, ranks | ls64 | ly300 | +0.15 (-0.00 to +0.27) | +0.05 (-0.02 to +0.09) | -0.06 (-0.25 to +0.06) |
| intensity threshold, ranks | ls64 | m1 | -0.03 (-0.07 to -0.01) | +0.00 (-0.00 to +0.07) | -0.10 (-0.30 to -0.01) |
| intensity threshold, ranks | ls64 | ouster | +0.09 (+0.00 to +0.10) | -0.15 (-0.20 to -0.00) | +0.42 (+0.24 to +0.55) |
| intensity threshold, ranks | ly150 | ls128 | -0.33 (-0.52 to -0.02) | -0.06 (-0.15 to +0.10) | -0.50 (-0.78 to -0.07) |
| intensity threshold, ranks | ly150 | ls64 | -0.11 (-0.40 to +0.04) | +0.08 (-0.06 to +0.25) | -0.21 (-0.82 to +0.33) |
| intensity threshold, ranks | ly150 | ly300 | -0.32 (-0.57 to -0.11) | -0.03 (-0.07 to +0.05) | -0.40 (-0.80 to -0.03) |
| intensity threshold, ranks | ly150 | m1 | -0.44 (-0.59 to -0.08) | -0.00 (-0.16 to +0.05) | -0.46 (-0.67 to -0.02) |
| intensity threshold, ranks | ly150 | ouster | -0.65 (-0.76 to +0.12) | -0.27 (-0.35 to -0.00) | +0.08 (-0.11 to +0.37) |
| intensity threshold, ranks | ly300 | ls128 | -0.07 (-0.18 to +0.08) | -0.01 (-0.12 to +0.11) | -0.44 (-0.68 to -0.07) |
| intensity threshold, ranks | ly300 | ls64 | +0.01 (-0.10 to +0.05) | +0.04 (-0.05 to +0.18) | +0.08 (-0.26 to +0.27) |
| intensity threshold, ranks | ly300 | ly150 | +0.11 (+0.01 to +0.13) | -0.07 (-0.49 to -0.00) | +0.21 (+0.08 to +0.64) |
| intensity threshold, ranks | ly300 | m1 | -0.05 (-0.11 to -0.00) | +0.05 (+0.00 to +0.07) | -0.28 (-0.43 to -0.01) |
| intensity threshold, ranks | ly300 | ouster | +0.04 (-0.09 to +0.12) | -0.14 (-0.18 to -0.00) | +0.21 (+0.04 to +0.42) |
| intensity threshold, ranks | m1 | ls128 | +0.01 (-0.03 to +0.10) | -0.04 (-0.12 to +0.01) | +0.00 (-0.02 to +0.02) |
| intensity threshold, ranks | m1 | ls64 | +0.04 (+0.01 to +0.08) | -0.03 (-0.08 to -0.00) | +0.19 (+0.01 to +0.42) |
| intensity threshold, ranks | m1 | ly150 | +0.11 (+0.00 to +0.14) | -0.09 (-0.50 to -0.00) | +0.46 (+0.02 to +0.69) |
| intensity threshold, ranks | m1 | ly300 | +0.17 (+0.03 to +0.28) | +0.01 (-0.03 to +0.05) | +0.01 (-0.11 to +0.16) |
| intensity threshold, ranks | m1 | ouster | +0.09 (+0.04 to +0.12) | -0.18 (-0.21 to -0.00) | +0.51 (+0.38 to +0.62) |
| intensity threshold, ranks | ouster | ls128 | -0.11 (-0.19 to -0.03) | +0.13 (-0.01 to +0.31) | -0.63 (-0.74 to -0.47) |
| intensity threshold, ranks | ouster | ls64 | -0.06 (-0.08 to -0.03) | +0.15 (+0.05 to +0.26) | -0.17 (-0.31 to -0.06) |
| intensity threshold, ranks | ouster | ly150 | +0.08 (-0.02 to +0.10) | -0.00 (-0.36 to +0.06) | +0.12 (-0.35 to +0.36) |
| intensity threshold, ranks | ouster | ly300 | -0.02 (-0.11 to +0.03) | +0.14 (+0.08 to +0.22) | -0.76 (-0.87 to -0.53) |
| intensity threshold, ranks | ouster | m1 | -0.21 (-0.27 to -0.12) | +0.05 (+0.03 to +0.09) | -0.38 (-0.44 to -0.32) |
| no filter | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Tuned for the best F1

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls128 | 0.98 (0.94 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | ls64 | 0.78 (0.68 to 1.00) | 0.29 (0.16 to 0.44) | 0.84 (0.45 to 1.00) |
| DROR | ls128 | ly150 | 0.97 (0.85 to 1.00) | 0.09 (0.01 to 0.13) | 0.97 (0.82 to 1.00) |
| DROR | ls128 | ly300 | 1.00 (0.99 to 1.00) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | ls128 | m1 | 0.90 (0.47 to 1.00) | 0.09 (0.03 to 0.23) | 1.00 (0.97 to 1.00) |
| DROR | ls128 | ouster | 1.00 (1.00 to 1.00) | 0.20 (0.00 to 0.26) | 0.99 (0.96 to 1.00) |
| DROR | ls64 | ls128 | 1.00 (0.98 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | ls64 | 0.89 (0.84 to 0.98) | 0.34 (0.17 to 0.51) | 0.83 (0.56 to 1.00) |
| DROR | ls64 | ly150 | 1.00 (0.97 to 1.00) | 0.09 (0.01 to 0.13) | 1.00 (0.98 to 1.00) |
| DROR | ls64 | ly300 | 1.00 (0.99 to 1.00) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | ls64 | m1 | 0.92 (0.56 to 1.00) | 0.09 (0.03 to 0.23) | 1.00 (0.99 to 1.00) |
| DROR | ls64 | ouster | 1.00 (1.00 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (1.00 to 1.00) |
| DROR | ly150 | ls128 | 0.54 (0.12 to 1.00) | 0.23 (0.07 to 0.43) | 0.92 (0.63 to 1.00) |
| DROR | ly150 | ls64 | 0.90 (0.51 to 1.00) | 0.39 (0.15 to 0.57) | 0.65 (0.13 to 1.00) |
| DROR | ly150 | ly150 | 0.19 (0.00 to 1.00) | 0.04 (0.01 to 0.06) | 0.77 (0.00 to 1.00) |
| DROR | ly150 | ly300 | 0.60 (0.13 to 0.97) | 0.16 (0.03 to 0.35) | 0.56 (0.04 to 1.00) |
| DROR | ly150 | m1 | 0.36 (0.06 to 1.00) | 0.04 (0.03 to 0.10) | 0.91 (0.45 to 1.00) |
| DROR | ly150 | ouster | 0.22 (0.01 to 1.00) | 0.08 (0.00 to 0.18) | 0.84 (0.46 to 1.00) |
| DROR | ly300 | ls128 | 0.65 (0.16 to 1.00) | 0.26 (0.09 to 0.40) | 0.44 (0.08 to 1.00) |
| DROR | ly300 | ls64 | 0.79 (0.30 to 1.00) | 0.34 (0.13 to 0.57) | 0.90 (0.53 to 1.00) |
| DROR | ly300 | ly150 | 0.98 (0.05 to 1.00) | 0.11 (0.02 to 0.13) | 0.39 (0.00 to 1.00) |
| DROR | ly300 | ly300 | 0.51 (0.14 to 1.00) | 0.13 (0.04 to 0.25) | 0.98 (0.81 to 1.00) |
| DROR | ly300 | m1 | 0.82 (0.26 to 1.00) | 0.17 (0.06 to 0.24) | 0.44 (0.08 to 1.00) |
| DROR | ly300 | ouster | 0.79 (0.02 to 1.00) | 0.19 (0.00 to 0.26) | 0.59 (0.23 to 1.00) |
| DROR | m1 | ls128 | 1.00 (1.00 to 1.00) | 0.33 (0.15 to 0.48) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ls64 | 1.00 (1.00 to 1.00) | 0.34 (0.15 to 0.54) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ly150 | 1.00 (1.00 to 1.00) | 0.09 (0.01 to 0.13) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ly300 | 1.00 (1.00 to 1.00) | 0.20 (0.09 to 0.34) | 1.00 (1.00 to 1.00) |
| DROR | m1 | m1 | 1.00 (1.00 to 1.00) | 0.10 (0.04 to 0.23) | 1.00 (1.00 to 1.00) |
| DROR | m1 | ouster | 1.00 (1.00 to 1.00) | 0.20 (0.00 to 0.26) | 1.00 (1.00 to 1.00) |
| DROR | ouster | ls128 | 0.52 (0.06 to 0.96) | 0.28 (0.05 to 0.42) | 0.43 (0.06 to 1.00) |
| DROR | ouster | ls64 | 0.20 (0.02 to 0.77) | 0.12 (0.03 to 0.17) | 0.66 (0.00 to 0.99) |
| DROR | ouster | ly150 | 0.81 (0.00 to 1.00) | 0.13 (0.00 to 0.13) | 0.23 (0.00 to 1.00) |
| DROR | ouster | ly300 | 0.49 (0.12 to 0.97) | 0.17 (0.06 to 0.33) | 0.46 (0.00 to 1.00) |
| DROR | ouster | m1 | 0.68 (0.07 to 0.98) | 0.20 (0.04 to 0.26) | 0.37 (0.02 to 1.00) |
| DROR | ouster | ouster | 0.79 (0.01 to 1.00) | 0.23 (0.00 to 0.28) | 0.25 (0.02 to 0.72) |
| LIDROR | ls128 | ls128 | 0.63 (0.54 to 0.75) | 0.71 (0.62 to 0.76) | 0.09 (0.04 to 0.15) |
| LIDROR | ls128 | ls64 | 0.58 (0.47 to 0.80) | 0.56 (0.46 to 0.66) | 0.22 (0.09 to 0.39) |
| LIDROR | ls128 | ly150 | 0.73 (0.70 to 0.95) | 0.64 (0.30 to 0.91) | 0.09 (0.01 to 0.11) |
| LIDROR | ls128 | ly300 | 0.14 (0.09 to 0.21) | 0.21 (0.12 to 0.28) | 0.00 (0.00 to 0.00) |
| LIDROR | ls128 | m1 | 0.05 (0.01 to 0.17) | 0.08 (0.02 to 0.20) | 0.05 (0.02 to 0.05) |
| LIDROR | ls128 | ouster | 0.00 (0.00 to 0.17) | 0.00 (0.00 to 0.16) | 0.00 (0.00 to 0.01) |
| LIDROR | ls64 | ls128 | 0.59 (0.51 to 0.67) | 0.70 (0.63 to 0.75) | 0.05 (0.02 to 0.07) |
| LIDROR | ls64 | ls64 | 0.56 (0.46 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| LIDROR | ls64 | ly150 | 0.73 (0.69 to 0.95) | 0.66 (0.30 to 0.92) | 0.09 (0.01 to 0.11) |
| LIDROR | ls64 | ly300 | 0.11 (0.06 to 0.15) | 0.17 (0.10 to 0.22) | 0.00 (0.00 to 0.00) |
| LIDROR | ls64 | m1 | 0.05 (0.01 to 0.16) | 0.07 (0.01 to 0.17) | 0.03 (0.00 to 0.05) |
| LIDROR | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) |
| LIDROR | ly150 | ls128 | 0.09 (0.04 to 0.25) | 0.17 (0.07 to 0.37) | 0.01 (0.00 to 0.03) |
| LIDROR | ly150 | ls64 | 0.21 (0.15 to 0.28) | 0.29 (0.17 to 0.38) | 0.03 (0.02 to 0.04) |
| LIDROR | ly150 | ly150 | 0.25 (0.10 to 0.95) | 0.35 (0.15 to 0.94) | 0.01 (0.01 to 0.01) |
| LIDROR | ly150 | ly300 | 0.03 (0.00 to 0.07) | 0.05 (0.00 to 0.12) | 0.00 (0.00 to 0.00) |
| LIDROR | ly150 | m1 | 0.01 (0.00 to 0.04) | 0.01 (0.00 to 0.08) | 0.00 (0.00 to 0.01) |
| LIDROR | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| LIDROR | ly300 | ls128 | 0.76 (0.69 to 0.91) | 0.40 (0.26 to 0.51) | 0.48 (0.36 to 0.68) |
| LIDROR | ly300 | ls64 | 0.84 (0.81 to 0.91) | 0.39 (0.20 to 0.59) | 0.70 (0.57 to 0.87) |
| LIDROR | ly300 | ly150 | 0.83 (0.81 to 0.95) | 0.22 (0.07 to 0.41) | 0.31 (0.14 to 0.57) |
| LIDROR | ly300 | ly300 | 0.50 (0.37 to 0.66) | 0.39 (0.27 to 0.46) | 0.03 (0.01 to 0.05) |
| LIDROR | ly300 | m1 | 0.64 (0.40 to 0.77) | 0.20 (0.09 to 0.27) | 0.37 (0.24 to 0.72) |
| LIDROR | ly300 | ouster | 0.71 (0.18 to 0.91) | 0.48 (0.03 to 0.54) | 0.09 (0.03 to 0.21) |
| LIDROR | m1 | ls128 | 0.69 (0.65 to 0.84) | 0.52 (0.29 to 0.70) | 0.43 (0.22 to 0.69) |
| LIDROR | m1 | ls64 | 0.80 (0.76 to 0.89) | 0.49 (0.25 to 0.68) | 0.45 (0.30 to 0.67) |
| LIDROR | m1 | ly150 | 0.73 (0.69 to 0.95) | 0.58 (0.09 to 0.78) | 0.16 (0.04 to 0.22) |
| LIDROR | m1 | ly300 | 0.27 (0.19 to 0.37) | 0.29 (0.22 to 0.34) | 0.01 (0.00 to 0.03) |
| LIDROR | m1 | m1 | 0.11 (0.03 to 0.40) | 0.08 (0.04 to 0.18) | 0.29 (0.11 to 0.59) |
| LIDROR | m1 | ouster | 0.03 (0.00 to 0.83) | 0.04 (0.00 to 0.15) | 0.03 (0.01 to 0.09) |
| LIDROR | ouster | ls128 | 0.43 (0.08 to 0.78) | 0.29 (0.08 to 0.41) | 0.34 (0.06 to 0.80) |
| LIDROR | ouster | ls64 | 0.20 (0.04 to 0.74) | 0.12 (0.05 to 0.18) | 0.58 (0.02 to 0.88) |
| LIDROR | ouster | ly150 | 0.68 (0.07 to 0.82) | 0.17 (0.11 to 0.17) | 0.15 (0.00 to 0.66) |
| LIDROR | ouster | ly300 | 0.37 (0.11 to 0.68) | 0.29 (0.12 to 0.43) | 0.03 (0.00 to 0.06) |
| LIDROR | ouster | m1 | 0.60 (0.07 to 0.85) | 0.18 (0.03 to 0.24) | 0.36 (0.05 to 0.93) |
| LIDROR | ouster | ouster | 0.72 (0.03 to 0.90) | 0.45 (0.02 to 0.53) | 0.09 (0.02 to 0.25) |
| LIDROR, published settings | ls128 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls128 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls128 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ls128 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ls128 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls128 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ls64 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ls64 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ls64 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ls64 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ls64 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ls64 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ly150 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ly150 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ly150 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly150 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ly150 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ly150 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ly300 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ly300 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ly300 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ly300 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ly300 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ly300 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | m1 | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | m1 | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | m1 | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | m1 | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | m1 | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | m1 | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, published settings | ouster | ls128 | 0.43 (0.35 to 0.61) | 0.51 (0.44 to 0.55) | 0.15 (0.07 to 0.21) |
| LIDROR, published settings | ouster | ls64 | 0.45 (0.42 to 0.53) | 0.43 (0.32 to 0.48) | 0.19 (0.12 to 0.25) |
| LIDROR, published settings | ouster | ly150 | 0.48 (0.43 to 0.94) | 0.42 (0.16 to 0.69) | 0.10 (0.02 to 0.13) |
| LIDROR, published settings | ouster | ly300 | 0.24 (0.19 to 0.29) | 0.28 (0.20 to 0.33) | 0.01 (0.00 to 0.02) |
| LIDROR, published settings | ouster | m1 | 0.06 (0.02 to 0.21) | 0.07 (0.03 to 0.24) | 0.10 (0.07 to 0.11) |
| LIDROR, published settings | ouster | ouster | 0.02 (0.01 to 0.59) | 0.03 (0.02 to 0.12) | 0.02 (0.01 to 0.03) |
| LIDROR, ranks | ls128 | ls128 | 0.63 (0.54 to 0.75) | 0.71 (0.62 to 0.76) | 0.09 (0.04 to 0.15) |
| LIDROR, ranks | ls128 | ls64 | 0.36 (0.25 to 0.60) | 0.46 (0.37 to 0.58) | 0.08 (0.04 to 0.12) |
| LIDROR, ranks | ls128 | ly150 | 0.79 (0.76 to 0.96) | 0.40 (0.05 to 0.67) | 0.26 (0.06 to 0.30) |
| LIDROR, ranks | ls128 | ly300 | 0.47 (0.39 to 0.55) | 0.40 (0.30 to 0.47) | 0.02 (0.01 to 0.04) |
| LIDROR, ranks | ls128 | m1 | 0.22 (0.13 to 0.51) | 0.12 (0.08 to 0.35) | 0.25 (0.18 to 0.32) |
| LIDROR, ranks | ls128 | ouster | 0.50 (0.50 to 0.91) | 0.41 (0.02 to 0.46) | 0.09 (0.05 to 0.17) |
| LIDROR, ranks | ls64 | ls128 | 0.69 (0.62 to 0.78) | 0.75 (0.68 to 0.79) | 0.12 (0.02 to 0.20) |
| LIDROR, ranks | ls64 | ls64 | 0.56 (0.46 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| LIDROR, ranks | ls64 | ly150 | 0.81 (0.78 to 0.97) | 0.29 (0.02 to 0.47) | 0.37 (0.12 to 0.45) |
| LIDROR, ranks | ls64 | ly300 | 0.57 (0.43 to 0.66) | 0.41 (0.28 to 0.49) | 0.03 (0.01 to 0.05) |
| LIDROR, ranks | ls64 | m1 | 0.36 (0.26 to 0.56) | 0.13 (0.06 to 0.37) | 0.32 (0.16 to 0.42) |
| LIDROR, ranks | ls64 | ouster | 0.71 (0.71 to 0.90) | 0.49 (0.02 to 0.54) | 0.12 (0.07 to 0.20) |
| LIDROR, ranks | ly150 | ls128 | 0.08 (0.03 to 0.25) | 0.15 (0.06 to 0.37) | 0.01 (0.00 to 0.03) |
| LIDROR, ranks | ly150 | ls64 | 0.09 (0.06 to 0.14) | 0.15 (0.12 to 0.23) | 0.01 (0.01 to 0.02) |
| LIDROR, ranks | ly150 | ly150 | 0.25 (0.10 to 0.95) | 0.35 (0.15 to 0.94) | 0.01 (0.01 to 0.01) |
| LIDROR, ranks | ly150 | ly300 | 0.05 (0.02 to 0.10) | 0.09 (0.04 to 0.15) | 0.00 (0.00 to 0.00) |
| LIDROR, ranks | ly150 | m1 | 0.07 (0.01 to 0.24) | 0.09 (0.03 to 0.29) | 0.06 (0.05 to 0.09) |
| LIDROR, ranks | ly150 | ouster | 0.04 (0.03 to 0.79) | 0.07 (0.05 to 0.10) | 0.03 (0.01 to 0.06) |
| LIDROR, ranks | ly300 | ls128 | 0.62 (0.45 to 0.81) | 0.70 (0.57 to 0.78) | 0.07 (0.02 to 0.15) |
| LIDROR, ranks | ly300 | ls64 | 0.47 (0.39 to 0.67) | 0.52 (0.48 to 0.59) | 0.13 (0.06 to 0.23) |
| LIDROR, ranks | ly300 | ly150 | 0.81 (0.78 to 0.95) | 0.35 (0.07 to 0.51) | 0.25 (0.11 to 0.35) |
| LIDROR, ranks | ly300 | ly300 | 0.50 (0.37 to 0.66) | 0.39 (0.27 to 0.46) | 0.03 (0.01 to 0.05) |
| LIDROR, ranks | ly300 | m1 | 0.35 (0.27 to 0.55) | 0.17 (0.08 to 0.33) | 0.27 (0.22 to 0.37) |
| LIDROR, ranks | ly300 | ouster | 0.65 (0.42 to 0.92) | 0.46 (0.02 to 0.53) | 0.10 (0.06 to 0.20) |
| LIDROR, ranks | m1 | ls128 | 0.22 (0.12 to 0.45) | 0.25 (0.16 to 0.38) | 0.20 (0.02 to 0.49) |
| LIDROR, ranks | m1 | ls64 | 0.19 (0.08 to 0.51) | 0.23 (0.12 to 0.45) | 0.17 (0.00 to 0.44) |
| LIDROR, ranks | m1 | ly150 | 0.17 (0.00 to 0.95) | 0.25 (0.00 to 0.94) | 0.10 (0.00 to 0.16) |
| LIDROR, ranks | m1 | ly300 | 0.19 (0.06 to 0.38) | 0.17 (0.09 to 0.24) | 0.01 (0.00 to 0.10) |
| LIDROR, ranks | m1 | m1 | 0.11 (0.03 to 0.40) | 0.08 (0.04 to 0.18) | 0.29 (0.11 to 0.59) |
| LIDROR, ranks | m1 | ouster | 0.07 (0.01 to 0.89) | 0.08 (0.01 to 0.25) | 0.06 (0.02 to 0.17) |
| LIDROR, ranks | ouster | ls128 | 0.40 (0.06 to 0.74) | 0.42 (0.09 to 0.61) | 0.10 (0.01 to 0.27) |
| LIDROR, ranks | ouster | ls64 | 0.17 (0.02 to 0.67) | 0.21 (0.03 to 0.39) | 0.29 (0.00 to 0.56) |
| LIDROR, ranks | ouster | ly150 | 0.65 (0.00 to 0.80) | 0.27 (0.00 to 0.42) | 0.10 (0.00 to 0.44) |
| LIDROR, ranks | ouster | ly300 | 0.38 (0.10 to 0.74) | 0.28 (0.11 to 0.41) | 0.04 (0.00 to 0.10) |
| LIDROR, ranks | ouster | m1 | 0.31 (0.05 to 0.45) | 0.23 (0.05 to 0.30) | 0.19 (0.03 to 0.51) |
| LIDROR, ranks | ouster | ouster | 0.72 (0.03 to 0.90) | 0.45 (0.02 to 0.53) | 0.09 (0.02 to 0.25) |
| boosted trees | ls128 | ls128 | 0.93 (0.87 to 0.95) | 0.94 (0.90 to 0.96) | 0.15 (0.01 to 0.42) |
| boosted trees | ls128 | ls64 | 0.93 (0.84 to 0.97) | 0.82 (0.55 to 0.93) | 0.54 (0.40 to 0.72) |
| boosted trees | ls128 | ly150 | 0.95 (0.92 to 0.97) | 0.94 (0.62 to 0.96) | 0.08 (0.02 to 0.10) |
| boosted trees | ls128 | ly300 | 0.55 (0.42 to 0.68) | 0.68 (0.55 to 0.78) | 0.03 (0.01 to 0.09) |
| boosted trees | ls128 | m1 | 0.98 (0.85 to 1.00) | 0.82 (0.65 to 0.90) | 0.08 (0.01 to 0.14) |
| boosted trees | ls128 | ouster | 0.98 (0.73 to 0.98) | 0.55 (0.01 to 0.63) | 0.61 (0.45 to 0.69) |
| boosted trees | ls64 | ls128 | 0.84 (0.69 to 0.89) | 0.88 (0.81 to 0.92) | 0.21 (0.00 to 0.60) |
| boosted trees | ls64 | ls64 | 0.82 (0.77 to 0.93) | 0.84 (0.75 to 0.88) | 0.22 (0.10 to 0.36) |
| boosted trees | ls64 | ly150 | 0.89 (0.86 to 0.90) | 0.91 (0.43 to 0.93) | 0.12 (0.00 to 0.19) |
| boosted trees | ls64 | ly300 | 0.38 (0.29 to 0.46) | 0.55 (0.44 to 0.63) | 0.00 (0.00 to 0.02) |
| boosted trees | ls64 | m1 | 0.43 (0.28 to 0.60) | 0.50 (0.41 to 0.55) | 0.08 (0.00 to 0.14) |
| boosted trees | ls64 | ouster | 0.91 (0.15 to 0.92) | 0.45 (0.00 to 0.50) | 0.23 (0.05 to 0.34) |
| boosted trees | ly150 | ls128 | 0.60 (0.13 to 0.82) | 0.64 (0.17 to 0.79) | 0.14 (0.00 to 0.45) |
| boosted trees | ly150 | ls64 | 0.36 (0.12 to 0.85) | 0.35 (0.16 to 0.66) | 0.28 (0.10 to 0.48) |
| boosted trees | ly150 | ly150 | 0.77 (0.74 to 0.89) | 0.85 (0.84 to 0.91) | 0.01 (0.00 to 0.02) |
| boosted trees | ly150 | ly300 | 0.39 (0.27 to 0.52) | 0.47 (0.26 to 0.63) | 0.03 (0.00 to 0.05) |
| boosted trees | ly150 | m1 | 0.73 (0.14 to 0.88) | 0.39 (0.16 to 0.61) | 0.09 (0.00 to 0.16) |
| boosted trees | ly150 | ouster | 0.89 (0.27 to 0.99) | 0.36 (0.00 to 0.42) | 0.32 (0.08 to 0.54) |
| boosted trees | ly300 | ls128 | 0.92 (0.77 to 0.99) | 0.46 (0.25 to 0.64) | 0.45 (0.15 to 0.72) |
| boosted trees | ly300 | ls64 | 0.97 (0.89 to 1.00) | 0.46 (0.22 to 0.73) | 0.94 (0.77 to 0.99) |
| boosted trees | ly300 | ly150 | 0.95 (0.33 to 0.98) | 0.24 (0.24 to 0.40) | 0.28 (0.03 to 0.76) |
| boosted trees | ly300 | ly300 | 0.67 (0.49 to 0.87) | 0.72 (0.55 to 0.83) | 0.04 (0.02 to 0.12) |
| boosted trees | ly300 | m1 | 0.92 (0.83 to 0.99) | 0.23 (0.12 to 0.29) | 0.59 (0.37 to 0.97) |
| boosted trees | ly300 | ouster | 0.98 (0.91 to 1.00) | 0.25 (0.00 to 0.34) | 0.61 (0.38 to 0.92) |
| boosted trees | m1 | ls128 | 0.45 (0.34 to 0.49) | 0.62 (0.50 to 0.66) | 0.13 (0.00 to 0.41) |
| boosted trees | m1 | ls64 | 0.46 (0.36 to 0.52) | 0.61 (0.51 to 0.66) | 0.18 (0.12 to 0.22) |
| boosted trees | m1 | ly150 | 0.57 (0.41 to 0.60) | 0.72 (0.54 to 0.75) | 0.01 (0.00 to 0.01) |
| boosted trees | m1 | ly300 | 0.33 (0.27 to 0.42) | 0.49 (0.42 to 0.57) | 0.00 (0.00 to 0.02) |
| boosted trees | m1 | m1 | 0.94 (0.76 to 0.98) | 0.94 (0.82 to 0.98) | 0.04 (0.01 to 0.05) |
| boosted trees | m1 | ouster | 0.91 (0.57 to 0.92) | 0.89 (0.07 to 0.91) | 0.16 (0.08 to 0.26) |
| boosted trees | ouster | ls128 | 0.67 (0.54 to 0.73) | 0.64 (0.56 to 0.73) | 0.03 (0.00 to 0.07) |
| boosted trees | ouster | ls64 | 0.76 (0.66 to 0.85) | 0.64 (0.37 to 0.83) | 0.46 (0.18 to 0.75) |
| boosted trees | ouster | ly150 | 0.70 (0.55 to 0.74) | 0.62 (0.61 to 0.71) | 0.05 (0.00 to 0.10) |
| boosted trees | ouster | ly300 | 0.33 (0.22 to 0.45) | 0.48 (0.35 to 0.58) | 0.00 (0.00 to 0.01) |
| boosted trees | ouster | m1 | 0.63 (0.59 to 0.79) | 0.45 (0.26 to 0.78) | 0.14 (0.04 to 0.15) |
| boosted trees | ouster | ouster | 0.87 (0.63 to 0.95) | 0.84 (0.62 to 0.97) | 0.01 (0.00 to 0.02) |
| boosted trees, no intensity | ls128 | ls128 | 0.90 (0.73 to 0.95) | 0.91 (0.77 to 0.95) | 0.28 (0.06 to 0.71) |
| boosted trees, no intensity | ls128 | ls64 | 0.86 (0.72 to 0.92) | 0.73 (0.40 to 0.89) | 0.61 (0.48 to 0.74) |
| boosted trees, no intensity | ls128 | ly150 | 0.88 (0.78 to 0.88) | 0.88 (0.44 to 0.92) | 0.15 (0.11 to 0.17) |
| boosted trees, no intensity | ls128 | ly300 | 0.66 (0.52 to 0.81) | 0.77 (0.65 to 0.87) | 0.03 (0.01 to 0.11) |
| boosted trees, no intensity | ls128 | m1 | 0.99 (0.94 to 1.00) | 0.62 (0.41 to 0.76) | 0.41 (0.08 to 0.62) |
| boosted trees, no intensity | ls128 | ouster | 0.99 (0.82 to 0.99) | 0.52 (0.01 to 0.63) | 0.73 (0.63 to 0.78) |
| boosted trees, no intensity | ls64 | ls128 | 0.80 (0.53 to 0.88) | 0.84 (0.62 to 0.89) | 0.24 (0.02 to 0.67) |
| boosted trees, no intensity | ls64 | ls64 | 0.86 (0.78 to 0.92) | 0.80 (0.60 to 0.88) | 0.43 (0.29 to 0.62) |
| boosted trees, no intensity | ls64 | ly150 | 0.61 (0.55 to 0.84) | 0.73 (0.33 to 0.76) | 0.19 (0.01 to 0.30) |
| boosted trees, no intensity | ls64 | ly300 | 0.64 (0.51 to 0.77) | 0.77 (0.67 to 0.87) | 0.00 (0.00 to 0.04) |
| boosted trees, no intensity | ls64 | m1 | 0.69 (0.62 to 0.91) | 0.60 (0.46 to 0.72) | 0.32 (0.01 to 0.40) |
| boosted trees, no intensity | ls64 | ouster | 0.99 (0.84 to 0.99) | 0.51 (0.01 to 0.64) | 0.56 (0.48 to 0.63) |
| boosted trees, no intensity | ly150 | ls128 | 0.87 (0.61 to 0.96) | 0.76 (0.52 to 0.84) | 0.26 (0.03 to 0.72) |
| boosted trees, no intensity | ly150 | ls64 | 0.94 (0.80 to 0.99) | 0.66 (0.33 to 0.86) | 0.64 (0.60 to 0.72) |
| boosted trees, no intensity | ly150 | ly150 | 0.78 (0.72 to 0.85) | 0.83 (0.43 to 0.87) | 0.11 (0.02 to 0.15) |
| boosted trees, no intensity | ly150 | ly300 | 0.63 (0.49 to 0.80) | 0.73 (0.57 to 0.85) | 0.06 (0.00 to 0.17) |
| boosted trees, no intensity | ly150 | m1 | 0.99 (0.92 to 1.00) | 0.39 (0.17 to 0.68) | 0.33 (0.09 to 0.41) |
| boosted trees, no intensity | ly150 | ouster | 1.00 (0.93 to 1.00) | 0.34 (0.00 to 0.44) | 0.75 (0.48 to 0.88) |
| boosted trees, no intensity | ly300 | ls128 | 0.82 (0.57 to 0.95) | 0.65 (0.39 to 0.83) | 0.20 (0.02 to 0.57) |
| boosted trees, no intensity | ly300 | ls64 | 0.92 (0.78 to 0.98) | 0.65 (0.35 to 0.81) | 0.71 (0.53 to 0.84) |
| boosted trees, no intensity | ly300 | ly150 | 0.86 (0.23 to 0.96) | 0.64 (0.30 to 0.73) | 0.11 (0.03 to 0.43) |
| boosted trees, no intensity | ly300 | ly300 | 0.61 (0.45 to 0.80) | 0.61 (0.41 to 0.76) | 0.16 (0.08 to 0.38) |
| boosted trees, no intensity | ly300 | m1 | 0.91 (0.77 to 0.96) | 0.51 (0.26 to 0.67) | 0.32 (0.20 to 0.51) |
| boosted trees, no intensity | ly300 | ouster | 0.92 (0.66 to 0.99) | 0.31 (0.00 to 0.42) | 0.55 (0.28 to 0.89) |
| boosted trees, no intensity | m1 | ls128 | 0.37 (0.20 to 0.42) | 0.53 (0.33 to 0.59) | 0.13 (0.00 to 0.42) |
| boosted trees, no intensity | m1 | ls64 | 0.41 (0.24 to 0.50) | 0.56 (0.37 to 0.65) | 0.14 (0.06 to 0.21) |
| boosted trees, no intensity | m1 | ly150 | 0.43 (0.33 to 0.50) | 0.60 (0.47 to 0.66) | 0.01 (0.00 to 0.01) |
| boosted trees, no intensity | m1 | ly300 | 0.33 (0.27 to 0.42) | 0.49 (0.42 to 0.59) | 0.00 (0.00 to 0.00) |
| boosted trees, no intensity | m1 | m1 | 0.93 (0.77 to 0.98) | 0.94 (0.83 to 0.98) | 0.02 (0.00 to 0.03) |
| boosted trees, no intensity | m1 | ouster | 0.92 (0.47 to 0.93) | 0.89 (0.05 to 0.92) | 0.22 (0.16 to 0.29) |
| boosted trees, no intensity | ouster | ls128 | 0.11 (0.05 to 0.18) | 0.20 (0.09 to 0.31) | 0.01 (0.00 to 0.02) |
| boosted trees, no intensity | ouster | ls64 | 0.22 (0.08 to 0.29) | 0.35 (0.14 to 0.44) | 0.04 (0.01 to 0.10) |
| boosted trees, no intensity | ouster | ly150 | 0.14 (0.06 to 0.42) | 0.24 (0.11 to 0.59) | 0.00 (0.00 to 0.01) |
| boosted trees, no intensity | ouster | ly300 | 0.08 (0.07 to 0.10) | 0.15 (0.12 to 0.18) | 0.00 (0.00 to 0.01) |
| boosted trees, no intensity | ouster | m1 | 0.26 (0.08 to 0.70) | 0.40 (0.14 to 0.82) | 0.01 (0.00 to 0.01) |
| boosted trees, no intensity | ouster | ouster | 0.76 (0.38 to 0.87) | 0.78 (0.15 to 0.92) | 0.07 (0.02 to 0.12) |
| boosted trees, ranks | ls128 | ls128 | 0.94 (0.87 to 0.95) | 0.94 (0.90 to 0.96) | 0.17 (0.01 to 0.46) |
| boosted trees, ranks | ls128 | ls64 | 0.91 (0.81 to 0.95) | 0.80 (0.52 to 0.92) | 0.52 (0.40 to 0.71) |
| boosted trees, ranks | ls128 | ly150 | 0.96 (0.92 to 0.97) | 0.89 (0.40 to 0.93) | 0.20 (0.06 to 0.25) |
| boosted trees, ranks | ls128 | ly300 | 0.65 (0.53 to 0.77) | 0.76 (0.65 to 0.84) | 0.01 (0.00 to 0.03) |
| boosted trees, ranks | ls128 | m1 | 0.99 (0.95 to 1.00) | 0.59 (0.34 to 0.78) | 0.37 (0.08 to 0.55) |
| boosted trees, ranks | ls128 | ouster | 0.99 (0.91 to 0.99) | 0.61 (0.01 to 0.68) | 0.62 (0.50 to 0.69) |
| boosted trees, ranks | ls64 | ls128 | 0.86 (0.76 to 0.91) | 0.87 (0.76 to 0.91) | 0.21 (0.00 to 0.60) |
| boosted trees, ranks | ls64 | ls64 | 0.84 (0.79 to 0.93) | 0.84 (0.74 to 0.88) | 0.23 (0.10 to 0.38) |
| boosted trees, ranks | ls64 | ly150 | 0.89 (0.87 to 0.89) | 0.82 (0.21 to 0.90) | 0.25 (0.01 to 0.37) |
| boosted trees, ranks | ls64 | ly300 | 0.63 (0.54 to 0.72) | 0.77 (0.68 to 0.83) | 0.00 (0.00 to 0.02) |
| boosted trees, ranks | ls64 | m1 | 0.74 (0.62 to 0.90) | 0.46 (0.24 to 0.76) | 0.35 (0.02 to 0.47) |
| boosted trees, ranks | ls64 | ouster | 0.97 (0.83 to 0.98) | 0.62 (0.02 to 0.72) | 0.27 (0.06 to 0.43) |
| boosted trees, ranks | ly150 | ls128 | 0.64 (0.17 to 0.82) | 0.65 (0.20 to 0.79) | 0.12 (0.00 to 0.38) |
| boosted trees, ranks | ly150 | ls64 | 0.37 (0.15 to 0.84) | 0.37 (0.18 to 0.71) | 0.31 (0.10 to 0.51) |
| boosted trees, ranks | ly150 | ly150 | 0.81 (0.79 to 0.90) | 0.87 (0.82 to 0.90) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | ly300 | 0.42 (0.32 to 0.53) | 0.57 (0.46 to 0.67) | 0.00 (0.00 to 0.01) |
| boosted trees, ranks | ly150 | m1 | 0.80 (0.25 to 0.93) | 0.41 (0.20 to 0.62) | 0.09 (0.02 to 0.14) |
| boosted trees, ranks | ly150 | ouster | 0.96 (0.85 to 0.99) | 0.38 (0.01 to 0.45) | 0.39 (0.14 to 0.61) |
| boosted trees, ranks | ly300 | ls128 | 0.84 (0.66 to 0.96) | 0.58 (0.33 to 0.78) | 0.05 (0.01 to 0.09) |
| boosted trees, ranks | ly300 | ls64 | 0.95 (0.86 to 0.99) | 0.61 (0.30 to 0.80) | 0.73 (0.54 to 0.86) |
| boosted trees, ranks | ly300 | ly150 | 0.94 (0.41 to 0.98) | 0.55 (0.39 to 0.60) | 0.08 (0.00 to 0.34) |
| boosted trees, ranks | ly300 | ly300 | 0.64 (0.46 to 0.86) | 0.69 (0.51 to 0.81) | 0.06 (0.02 to 0.16) |
| boosted trees, ranks | ly300 | m1 | 0.84 (0.76 to 0.97) | 0.41 (0.21 to 0.54) | 0.33 (0.14 to 0.75) |
| boosted trees, ranks | ly300 | ouster | 0.98 (0.94 to 1.00) | 0.28 (0.00 to 0.44) | 0.48 (0.19 to 0.90) |
| boosted trees, ranks | m1 | ls128 | 0.39 (0.27 to 0.48) | 0.55 (0.42 to 0.64) | 0.13 (0.00 to 0.40) |
| boosted trees, ranks | m1 | ls64 | 0.42 (0.31 to 0.47) | 0.58 (0.46 to 0.62) | 0.10 (0.06 to 0.20) |
| boosted trees, ranks | m1 | ly150 | 0.47 (0.45 to 0.55) | 0.64 (0.61 to 0.71) | 0.01 (0.00 to 0.01) |
| boosted trees, ranks | m1 | ly300 | 0.34 (0.29 to 0.43) | 0.51 (0.45 to 0.60) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | m1 | m1 | 0.94 (0.76 to 0.98) | 0.94 (0.81 to 0.98) | 0.04 (0.00 to 0.05) |
| boosted trees, ranks | m1 | ouster | 0.92 (0.59 to 0.92) | 0.92 (0.08 to 0.93) | 0.14 (0.07 to 0.22) |
| boosted trees, ranks | ouster | ls128 | 0.50 (0.38 to 0.55) | 0.66 (0.54 to 0.71) | 0.01 (0.00 to 0.02) |
| boosted trees, ranks | ouster | ls64 | 0.59 (0.53 to 0.70) | 0.73 (0.68 to 0.81) | 0.07 (0.04 to 0.11) |
| boosted trees, ranks | ouster | ly150 | 0.64 (0.52 to 0.67) | 0.71 (0.18 to 0.75) | 0.02 (0.00 to 0.04) |
| boosted trees, ranks | ouster | ly300 | 0.32 (0.25 to 0.40) | 0.48 (0.39 to 0.56) | 0.00 (0.00 to 0.00) |
| boosted trees, ranks | ouster | m1 | 0.48 (0.40 to 0.67) | 0.56 (0.45 to 0.78) | 0.02 (0.01 to 0.04) |
| boosted trees, ranks | ouster | ouster | 0.92 (0.58 to 0.95) | 0.89 (0.55 to 0.97) | 0.01 (0.00 to 0.02) |
| intensity threshold | ls128 | ls128 | 0.63 (0.55 to 0.76) | 0.71 (0.63 to 0.77) | 0.09 (0.04 to 0.15) |
| intensity threshold | ls128 | ls64 | 0.60 (0.50 to 0.80) | 0.57 (0.47 to 0.67) | 0.23 (0.10 to 0.39) |
| intensity threshold | ls128 | ly150 | 0.74 (0.70 to 0.95) | 0.65 (0.30 to 0.92) | 0.09 (0.01 to 0.11) |
| intensity threshold | ls128 | ly300 | 0.14 (0.09 to 0.21) | 0.21 (0.12 to 0.28) | 0.00 (0.00 to 0.00) |
| intensity threshold | ls128 | m1 | 0.05 (0.01 to 0.17) | 0.08 (0.02 to 0.21) | 0.05 (0.02 to 0.05) |
| intensity threshold | ls128 | ouster | 0.00 (0.00 to 0.17) | 0.00 (0.00 to 0.16) | 0.00 (0.00 to 0.01) |
| intensity threshold | ls64 | ls128 | 0.59 (0.52 to 0.67) | 0.70 (0.63 to 0.75) | 0.05 (0.02 to 0.07) |
| intensity threshold | ls64 | ls64 | 0.57 (0.47 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| intensity threshold | ls64 | ly150 | 0.73 (0.69 to 0.95) | 0.67 (0.30 to 0.92) | 0.09 (0.01 to 0.11) |
| intensity threshold | ls64 | ly300 | 0.11 (0.06 to 0.15) | 0.17 (0.10 to 0.22) | 0.00 (0.00 to 0.00) |
| intensity threshold | ls64 | m1 | 0.05 (0.01 to 0.16) | 0.07 (0.01 to 0.17) | 0.03 (0.00 to 0.05) |
| intensity threshold | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | ls128 | 0.37 (0.09 to 0.61) | 0.52 (0.16 to 0.73) | 0.01 (0.00 to 0.03) |
| intensity threshold | ly150 | ls64 | 0.29 (0.19 to 0.55) | 0.37 (0.30 to 0.44) | 0.14 (0.03 to 0.29) |
| intensity threshold | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold | ly150 | ly300 | 0.07 (0.00 to 0.14) | 0.11 (0.00 to 0.22) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly150 | m1 | 0.01 (0.00 to 0.05) | 0.02 (0.00 to 0.10) | 0.00 (0.00 to 0.02) |
| intensity threshold | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| intensity threshold | ly300 | ls128 | 0.76 (0.69 to 0.91) | 0.40 (0.26 to 0.51) | 0.48 (0.36 to 0.68) |
| intensity threshold | ly300 | ls64 | 0.84 (0.81 to 0.91) | 0.39 (0.20 to 0.59) | 0.70 (0.57 to 0.87) |
| intensity threshold | ly300 | ly150 | 0.83 (0.81 to 0.95) | 0.22 (0.07 to 0.41) | 0.31 (0.14 to 0.57) |
| intensity threshold | ly300 | ly300 | 0.50 (0.37 to 0.66) | 0.39 (0.27 to 0.46) | 0.03 (0.01 to 0.05) |
| intensity threshold | ly300 | m1 | 0.64 (0.40 to 0.77) | 0.20 (0.09 to 0.27) | 0.37 (0.24 to 0.72) |
| intensity threshold | ly300 | ouster | 0.71 (0.18 to 0.91) | 0.48 (0.03 to 0.54) | 0.09 (0.03 to 0.21) |
| intensity threshold | m1 | ls128 | 0.69 (0.65 to 0.84) | 0.52 (0.29 to 0.70) | 0.43 (0.22 to 0.69) |
| intensity threshold | m1 | ls64 | 0.80 (0.76 to 0.89) | 0.49 (0.25 to 0.68) | 0.45 (0.30 to 0.67) |
| intensity threshold | m1 | ly150 | 0.73 (0.69 to 0.95) | 0.58 (0.09 to 0.78) | 0.16 (0.04 to 0.22) |
| intensity threshold | m1 | ly300 | 0.27 (0.19 to 0.37) | 0.29 (0.22 to 0.34) | 0.01 (0.00 to 0.03) |
| intensity threshold | m1 | m1 | 0.11 (0.03 to 0.40) | 0.08 (0.04 to 0.18) | 0.29 (0.11 to 0.59) |
| intensity threshold | m1 | ouster | 0.03 (0.00 to 0.83) | 0.04 (0.00 to 0.15) | 0.03 (0.01 to 0.09) |
| intensity threshold | ouster | ls128 | 0.76 (0.69 to 0.91) | 0.43 (0.25 to 0.55) | 0.50 (0.30 to 0.80) |
| intensity threshold | ouster | ls64 | 0.82 (0.76 to 0.93) | 0.39 (0.18 to 0.65) | 0.70 (0.34 to 0.90) |
| intensity threshold | ouster | ly150 | 0.84 (0.82 to 0.95) | 0.20 (0.11 to 0.78) | 0.28 (0.04 to 0.66) |
| intensity threshold | ouster | ly300 | 0.48 (0.31 to 0.69) | 0.36 (0.25 to 0.45) | 0.03 (0.01 to 0.06) |
| intensity threshold | ouster | m1 | 0.67 (0.24 to 0.86) | 0.18 (0.06 to 0.25) | 0.44 (0.17 to 0.93) |
| intensity threshold | ouster | ouster | 0.73 (0.08 to 0.90) | 0.45 (0.02 to 0.53) | 0.09 (0.02 to 0.25) |
| intensity threshold, ranks | ls128 | ls128 | 0.63 (0.55 to 0.76) | 0.71 (0.63 to 0.77) | 0.09 (0.04 to 0.15) |
| intensity threshold, ranks | ls128 | ls64 | 0.37 (0.26 to 0.60) | 0.46 (0.38 to 0.58) | 0.08 (0.04 to 0.12) |
| intensity threshold, ranks | ls128 | ly150 | 0.79 (0.76 to 0.96) | 0.40 (0.05 to 0.68) | 0.26 (0.06 to 0.30) |
| intensity threshold, ranks | ls128 | ly300 | 0.47 (0.39 to 0.55) | 0.40 (0.30 to 0.47) | 0.02 (0.01 to 0.04) |
| intensity threshold, ranks | ls128 | m1 | 0.22 (0.13 to 0.52) | 0.12 (0.08 to 0.35) | 0.25 (0.18 to 0.32) |
| intensity threshold, ranks | ls128 | ouster | 0.50 (0.50 to 0.91) | 0.41 (0.02 to 0.46) | 0.09 (0.05 to 0.17) |
| intensity threshold, ranks | ls64 | ls128 | 0.69 (0.62 to 0.78) | 0.75 (0.68 to 0.79) | 0.12 (0.02 to 0.20) |
| intensity threshold, ranks | ls64 | ls64 | 0.57 (0.47 to 0.76) | 0.57 (0.46 to 0.66) | 0.17 (0.06 to 0.31) |
| intensity threshold, ranks | ls64 | ly150 | 0.81 (0.78 to 0.97) | 0.29 (0.02 to 0.48) | 0.37 (0.12 to 0.45) |
| intensity threshold, ranks | ls64 | ly300 | 0.57 (0.43 to 0.66) | 0.41 (0.28 to 0.49) | 0.03 (0.01 to 0.05) |
| intensity threshold, ranks | ls64 | m1 | 0.36 (0.27 to 0.56) | 0.13 (0.06 to 0.38) | 0.32 (0.16 to 0.42) |
| intensity threshold, ranks | ls64 | ouster | 0.71 (0.71 to 0.90) | 0.49 (0.02 to 0.54) | 0.12 (0.07 to 0.20) |
| intensity threshold, ranks | ly150 | ls128 | 0.18 (0.06 to 0.29) | 0.30 (0.12 to 0.42) | 0.01 (0.00 to 0.03) |
| intensity threshold, ranks | ly150 | ls64 | 0.11 (0.07 to 0.20) | 0.18 (0.13 to 0.30) | 0.02 (0.01 to 0.03) |
| intensity threshold, ranks | ly150 | ly150 | 0.73 (0.69 to 0.95) | 0.69 (0.64 to 0.94) | 0.03 (0.01 to 0.08) |
| intensity threshold, ranks | ly150 | ly300 | 0.11 (0.02 to 0.21) | 0.16 (0.04 to 0.28) | 0.00 (0.00 to 0.00) |
| intensity threshold, ranks | ly150 | m1 | 0.07 (0.02 to 0.26) | 0.10 (0.03 to 0.32) | 0.07 (0.05 to 0.10) |
| intensity threshold, ranks | ly150 | ouster | 0.12 (0.03 to 0.79) | 0.18 (0.05 to 0.21) | 0.03 (0.01 to 0.07) |
| intensity threshold, ranks | ly300 | ls128 | 0.62 (0.45 to 0.81) | 0.70 (0.57 to 0.78) | 0.07 (0.02 to 0.15) |
| intensity threshold, ranks | ly300 | ls64 | 0.47 (0.39 to 0.67) | 0.52 (0.48 to 0.59) | 0.13 (0.06 to 0.23) |
| intensity threshold, ranks | ly300 | ly150 | 0.81 (0.78 to 0.95) | 0.35 (0.07 to 0.51) | 0.25 (0.11 to 0.35) |
| intensity threshold, ranks | ly300 | ly300 | 0.50 (0.37 to 0.66) | 0.39 (0.27 to 0.46) | 0.03 (0.01 to 0.05) |
| intensity threshold, ranks | ly300 | m1 | 0.35 (0.27 to 0.55) | 0.17 (0.08 to 0.33) | 0.27 (0.22 to 0.37) |
| intensity threshold, ranks | ly300 | ouster | 0.65 (0.42 to 0.92) | 0.46 (0.02 to 0.53) | 0.10 (0.06 to 0.20) |
| intensity threshold, ranks | m1 | ls128 | 0.22 (0.12 to 0.45) | 0.25 (0.16 to 0.38) | 0.20 (0.02 to 0.49) |
| intensity threshold, ranks | m1 | ls64 | 0.19 (0.08 to 0.51) | 0.23 (0.12 to 0.45) | 0.17 (0.00 to 0.44) |
| intensity threshold, ranks | m1 | ly150 | 0.17 (0.00 to 0.95) | 0.25 (0.00 to 0.94) | 0.10 (0.00 to 0.16) |
| intensity threshold, ranks | m1 | ly300 | 0.19 (0.06 to 0.38) | 0.17 (0.09 to 0.24) | 0.01 (0.00 to 0.10) |
| intensity threshold, ranks | m1 | m1 | 0.11 (0.03 to 0.40) | 0.08 (0.04 to 0.18) | 0.29 (0.11 to 0.59) |
| intensity threshold, ranks | m1 | ouster | 0.07 (0.01 to 0.89) | 0.08 (0.01 to 0.25) | 0.06 (0.02 to 0.17) |
| intensity threshold, ranks | ouster | ls128 | 0.42 (0.09 to 0.74) | 0.43 (0.12 to 0.61) | 0.11 (0.01 to 0.27) |
| intensity threshold, ranks | ouster | ls64 | 0.19 (0.04 to 0.67) | 0.23 (0.07 to 0.41) | 0.29 (0.00 to 0.57) |
| intensity threshold, ranks | ouster | ly150 | 0.66 (0.00 to 0.95) | 0.28 (0.00 to 0.85) | 0.11 (0.00 to 0.44) |
| intensity threshold, ranks | ouster | ly300 | 0.40 (0.13 to 0.74) | 0.29 (0.14 to 0.41) | 0.04 (0.00 to 0.10) |
| intensity threshold, ranks | ouster | m1 | 0.35 (0.16 to 0.48) | 0.24 (0.12 to 0.32) | 0.22 (0.08 to 0.51) |
| intensity threshold, ranks | ouster | ouster | 0.73 (0.08 to 0.90) | 0.45 (0.02 to 0.53) | 0.09 (0.02 to 0.25) |
| no filter | ls128 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls128 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ls64 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly150 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ly300 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | m1 | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls128 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ls64 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly150 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ly300 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | m1 | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |
| no filter | ouster | ouster | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) |

### Change from the same method tuned on the tested sensor

| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR | ls128 | ls64 | -0.10 (-0.17 to +0.04) | -0.04 (-0.09 to -0.00) | +0.01 (-0.11 to +0.10) |
| DROR | ls128 | ly150 | +0.78 (-0.15 to +1.00) | +0.05 (-0.01 to +0.12) | +0.20 (-0.18 to +1.00) |
| DROR | ls128 | ly300 | +0.49 (-0.00 to +0.86) | +0.07 (-0.01 to +0.20) | +0.02 (-0.00 to +0.19) |
| DROR | ls128 | m1 | -0.10 (-0.52 to -0.00) | -0.01 (-0.05 to -0.00) | -0.00 (-0.03 to +0.00) |
| DROR | ls128 | ouster | +0.21 (+0.00 to +0.99) | -0.02 (-0.07 to +0.17) | +0.74 (+0.28 to +0.96) |
| DROR | ls64 | ls128 | +0.01 (-0.00 to +0.04) | +0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | ls64 | ly150 | +0.80 (-0.03 to +1.00) | +0.05 (-0.00 to +0.12) | +0.22 (-0.02 to +1.00) |
| DROR | ls64 | ly300 | +0.49 (-0.00 to +0.86) | +0.07 (-0.01 to +0.20) | +0.02 (-0.00 to +0.19) |
| DROR | ls64 | m1 | -0.08 (-0.44 to -0.00) | -0.01 (-0.04 to -0.00) | -0.00 (-0.01 to +0.00) |
| DROR | ls64 | ouster | +0.21 (+0.00 to +0.99) | -0.02 (-0.07 to +0.16) | +0.75 (+0.28 to +0.98) |
| DROR | ly150 | ls128 | -0.45 (-0.88 to +0.05) | -0.09 (-0.27 to +0.00) | -0.08 (-0.37 to +0.00) |
| DROR | ly150 | ls64 | +0.01 (-0.44 to +0.16) | +0.05 (-0.04 to +0.16) | -0.18 (-0.87 to +0.44) |
| DROR | ly150 | ly300 | +0.09 (-0.85 to +0.81) | +0.04 (-0.14 to +0.23) | -0.42 (-0.95 to +0.13) |
| DROR | ly150 | m1 | -0.64 (-0.93 to +0.00) | -0.05 (-0.18 to +0.00) | -0.09 (-0.55 to +0.00) |
| DROR | ly150 | ouster | -0.57 (-0.99 to +0.99) | -0.14 (-0.27 to +0.16) | +0.59 (-0.24 to +0.98) |
| DROR | ly300 | ls128 | -0.34 (-0.84 to +0.04) | -0.06 (-0.28 to +0.03) | -0.56 (-0.92 to +0.00) |
| DROR | ly300 | ls64 | -0.10 (-0.67 to +0.16) | +0.00 (-0.15 to +0.12) | +0.07 (-0.40 to +0.37) |
| DROR | ly300 | ly150 | +0.79 (-0.95 to +1.00) | +0.07 (+0.00 to +0.12) | -0.38 (-1.00 to +1.00) |
| DROR | ly300 | m1 | -0.18 (-0.74 to +0.00) | +0.07 (+0.00 to +0.12) | -0.56 (-0.92 to +0.00) |
| DROR | ly300 | ouster | +0.00 (+0.00 to +0.32) | -0.04 (-0.06 to +0.00) | +0.35 (+0.04 to +0.82) |
| DROR | m1 | ls128 | +0.02 (+0.00 to +0.06) | -0.00 (-0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| DROR | m1 | ls64 | +0.11 (+0.02 to +0.16) | +0.00 (-0.04 to +0.04) | +0.17 (+0.00 to +0.44) |
| DROR | m1 | ly150 | +0.81 (+0.00 to +1.00) | +0.05 (+0.00 to +0.12) | +0.23 (+0.00 to +1.00) |
| DROR | m1 | ly300 | +0.49 (+0.00 to +0.86) | +0.07 (-0.01 to +0.20) | +0.02 (+0.00 to +0.19) |
| DROR | m1 | ouster | +0.21 (+0.00 to +0.99) | -0.02 (-0.07 to +0.16) | +0.75 (+0.28 to +0.98) |
| DROR | ouster | ls128 | -0.47 (-0.92 to -0.04) | -0.05 (-0.32 to +0.07) | -0.57 (-0.94 to -0.00) |
| DROR | ouster | ls64 | -0.69 (-0.87 to -0.18) | -0.22 (-0.46 to -0.02) | -0.17 (-0.71 to +0.07) |
| DROR | ouster | ly150 | +0.61 (-1.00 to +1.00) | +0.09 (-0.05 to +0.12) | -0.55 (-1.00 to +1.00) |
| DROR | ouster | ly300 | -0.02 (-0.08 to -0.00) | +0.04 (+0.00 to +0.14) | -0.52 (-0.98 to +0.00) |
| DROR | ouster | m1 | -0.32 (-0.93 to -0.02) | +0.10 (-0.03 to +0.15) | -0.63 (-0.98 to -0.00) |
| LIDROR | ls128 | ls64 | +0.01 (-0.02 to +0.15) | -0.02 (-0.05 to +0.04) | +0.06 (-0.00 to +0.09) |
| LIDROR | ls128 | ly150 | +0.48 (-0.03 to +0.60) | +0.29 (-0.55 to +0.47) | +0.08 (+0.01 to +0.09) |
| LIDROR | ls128 | ly300 | -0.35 (-0.46 to -0.27) | -0.18 (-0.22 to -0.12) | -0.03 (-0.05 to -0.01) |
| LIDROR | ls128 | m1 | -0.06 (-0.26 to -0.01) | +0.00 (-0.05 to +0.07) | -0.24 (-0.54 to -0.08) |
| LIDROR | ls128 | ouster | -0.72 (-0.90 to -0.03) | -0.45 (-0.53 to +0.13) | -0.09 (-0.24 to -0.02) |
| LIDROR | ls64 | ls128 | -0.04 (-0.12 to -0.01) | -0.01 (-0.02 to +0.02) | -0.04 (-0.12 to -0.00) |
| LIDROR | ls64 | ly150 | +0.48 (-0.01 to +0.59) | +0.31 (-0.55 to +0.49) | +0.07 (+0.01 to +0.09) |
| LIDROR | ls64 | ly300 | -0.39 (-0.52 to -0.28) | -0.22 (-0.25 to -0.15) | -0.03 (-0.05 to -0.01) |
| LIDROR | ls64 | m1 | -0.07 (-0.28 to -0.02) | -0.01 (-0.06 to +0.06) | -0.25 (-0.59 to -0.08) |
| LIDROR | ls64 | ouster | -0.72 (-0.90 to -0.03) | -0.45 (-0.53 to -0.01) | -0.09 (-0.25 to -0.02) |
| LIDROR | ly150 | ls128 | -0.53 (-0.65 to -0.40) | -0.54 (-0.65 to -0.30) | -0.08 (-0.12 to -0.04) |
| LIDROR | ly150 | ls64 | -0.35 (-0.61 to -0.21) | -0.28 (-0.41 to -0.17) | -0.14 (-0.29 to -0.01) |
| LIDROR | ly150 | ly300 | -0.47 (-0.60 to -0.37) | -0.33 (-0.39 to -0.24) | -0.03 (-0.05 to -0.01) |
| LIDROR | ly150 | m1 | -0.10 (-0.37 to -0.02) | -0.06 (-0.10 to -0.03) | -0.28 (-0.59 to -0.11) |
| LIDROR | ly150 | ouster | -0.72 (-0.90 to -0.03) | -0.45 (-0.53 to -0.02) | -0.09 (-0.25 to -0.02) |
| LIDROR | ly300 | ls128 | +0.13 (+0.10 to +0.17) | -0.30 (-0.41 to -0.18) | +0.39 (+0.30 to +0.55) |
| LIDROR | ly300 | ls64 | +0.28 (+0.15 to +0.36) | -0.18 (-0.31 to -0.01) | +0.53 (+0.47 to +0.57) |
| LIDROR | ly300 | ly150 | +0.58 (+0.01 to +0.71) | -0.14 (-0.78 to +0.05) | +0.30 (+0.14 to +0.56) |
| LIDROR | ly300 | m1 | +0.53 (+0.10 to +0.71) | +0.12 (+0.00 to +0.21) | +0.09 (-0.09 to +0.52) |
| LIDROR | ly300 | ouster | -0.01 (-0.06 to +0.19) | +0.04 (-0.00 to +0.17) | -0.00 (-0.04 to +0.02) |
| LIDROR | m1 | ls128 | +0.06 (-0.02 to +0.16) | -0.18 (-0.38 to -0.03) | +0.34 (+0.18 to +0.54) |
| LIDROR | m1 | ls64 | +0.24 (+0.10 to +0.33) | -0.08 (-0.29 to +0.09) | +0.29 (+0.04 to +0.60) |
| LIDROR | m1 | ly150 | +0.48 (+0.00 to +0.59) | +0.23 (-0.76 to +0.49) | +0.14 (+0.03 to +0.20) |
| LIDROR | m1 | ly300 | -0.23 (-0.45 to -0.05) | -0.09 (-0.19 to -0.00) | -0.03 (-0.04 to -0.00) |
| LIDROR | m1 | ouster | -0.69 (-0.90 to +0.08) | -0.41 (-0.53 to +0.10) | -0.06 (-0.20 to +0.00) |
| LIDROR | ouster | ls128 | -0.19 (-0.48 to +0.07) | -0.42 (-0.56 to -0.34) | +0.25 (-0.01 to +0.66) |
| LIDROR | ouster | ls64 | -0.36 (-0.55 to +0.08) | -0.45 (-0.58 to -0.30) | +0.41 (-0.10 to +0.69) |
| LIDROR | ouster | ly150 | +0.43 (-0.82 to +0.72) | -0.19 (-0.81 to +0.02) | +0.14 (-0.01 to +0.65) |
| LIDROR | ouster | ly300 | -0.13 (-0.26 to +0.04) | -0.10 (-0.22 to -0.00) | -0.01 (-0.03 to +0.01) |
| LIDROR | ouster | m1 | +0.49 (-0.22 to +0.80) | +0.10 (-0.09 to +0.19) | +0.08 (-0.13 to +0.58) |
| LIDROR, published settings | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ly300 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, published settings | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| LIDROR, ranks | ls128 | ls64 | -0.20 (-0.24 to -0.05) | -0.12 (-0.21 to +0.04) | -0.08 (-0.19 to +0.01) |
| LIDROR, ranks | ls128 | ly150 | +0.53 (-0.02 to +0.67) | +0.04 (-0.80 to +0.29) | +0.24 (+0.05 to +0.29) |
| LIDROR, ranks | ls128 | ly300 | -0.03 (-0.12 to +0.03) | +0.02 (-0.00 to +0.04) | -0.02 (-0.02 to -0.00) |
| LIDROR, ranks | ls128 | m1 | +0.11 (+0.02 to +0.18) | +0.04 (-0.01 to +0.18) | -0.03 (-0.27 to +0.08) |
| LIDROR, ranks | ls128 | ouster | -0.22 (-0.40 to +0.47) | -0.03 (-0.10 to +0.36) | +0.00 (-0.09 to +0.06) |
| LIDROR, ranks | ls64 | ls128 | +0.06 (-0.03 to +0.12) | +0.04 (+0.00 to +0.08) | +0.03 (-0.11 to +0.13) |
| LIDROR, ranks | ls64 | ly150 | +0.55 (+0.00 to +0.68) | -0.07 (-0.83 to +0.21) | +0.36 (+0.11 to +0.44) |
| LIDROR, ranks | ls64 | ly300 | +0.07 (-0.10 to +0.17) | +0.02 (-0.03 to +0.07) | -0.00 (-0.02 to +0.00) |
| LIDROR, ranks | ls64 | m1 | +0.25 (+0.02 to +0.31) | +0.05 (-0.03 to +0.25) | +0.04 (-0.43 to +0.25) |
| LIDROR, ranks | ls64 | ouster | -0.00 (-0.20 to +0.70) | +0.04 (-0.04 to +0.44) | +0.03 (-0.07 to +0.09) |
| LIDROR, ranks | ly150 | ls128 | -0.54 (-0.66 to -0.40) | -0.55 (-0.68 to -0.31) | -0.08 (-0.12 to -0.04) |
| LIDROR, ranks | ly150 | ls64 | -0.48 (-0.65 to -0.39) | -0.42 (-0.48 to -0.27) | -0.16 (-0.30 to -0.04) |
| LIDROR, ranks | ly150 | ly300 | -0.44 (-0.56 to -0.35) | -0.30 (-0.35 to -0.21) | -0.03 (-0.05 to -0.01) |
| LIDROR, ranks | ly150 | m1 | -0.05 (-0.19 to -0.01) | +0.02 (-0.02 to +0.13) | -0.22 (-0.50 to -0.06) |
| LIDROR, ranks | ly150 | ouster | -0.67 (-0.86 to +0.03) | -0.38 (-0.46 to +0.07) | -0.06 (-0.19 to -0.01) |
| LIDROR, ranks | ly300 | ls128 | -0.00 (-0.11 to +0.10) | -0.01 (-0.07 to +0.05) | -0.02 (-0.03 to +0.00) |
| LIDROR, ranks | ly300 | ls64 | -0.10 (-0.17 to +0.00) | -0.05 (-0.09 to +0.02) | -0.03 (-0.08 to +0.01) |
| LIDROR, ranks | ly300 | ly150 | +0.55 (+0.01 to +0.68) | -0.00 (-0.78 to +0.21) | +0.24 (+0.10 to +0.34) |
| LIDROR, ranks | ly300 | m1 | +0.23 (+0.04 to +0.32) | +0.09 (-0.00 to +0.23) | -0.02 (-0.22 to +0.14) |
| LIDROR, ranks | ly300 | ouster | -0.07 (-0.19 to +0.39) | +0.02 (-0.03 to +0.31) | +0.01 (-0.05 to +0.05) |
| LIDROR, ranks | m1 | ls128 | -0.41 (-0.57 to -0.20) | -0.45 (-0.60 to -0.28) | +0.11 (-0.05 to +0.35) |
| LIDROR, ranks | m1 | ls64 | -0.37 (-0.53 to -0.07) | -0.34 (-0.43 to -0.14) | -0.00 (-0.30 to +0.37) |
| LIDROR, ranks | m1 | ly150 | -0.08 (-0.10 to +0.00) | -0.10 (-0.69 to +0.00) | +0.09 (-0.01 to +0.14) |
| LIDROR, ranks | m1 | ly300 | -0.31 (-0.56 to -0.06) | -0.22 (-0.34 to -0.09) | -0.02 (-0.04 to +0.05) |
| LIDROR, ranks | m1 | ouster | -0.65 (-0.89 to +0.23) | -0.37 (-0.51 to +0.20) | -0.03 (-0.16 to +0.05) |
| LIDROR, ranks | ouster | ls128 | -0.22 (-0.50 to +0.03) | -0.29 (-0.55 to -0.15) | +0.01 (-0.06 to +0.13) |
| LIDROR, ranks | ouster | ls64 | -0.40 (-0.57 to -0.00) | -0.37 (-0.59 to -0.08) | +0.12 (-0.13 to +0.27) |
| LIDROR, ranks | ouster | ly150 | +0.40 (-0.90 to +0.70) | -0.08 (-0.94 to +0.13) | +0.09 (-0.01 to +0.43) |
| LIDROR, ranks | ouster | ly300 | -0.11 (-0.28 to +0.10) | -0.11 (-0.23 to -0.02) | +0.01 (-0.03 to +0.05) |
| LIDROR, ranks | ouster | m1 | +0.20 (-0.25 to +0.38) | +0.15 (-0.05 to +0.24) | -0.10 (-0.16 to +0.13) |
| boosted trees | ls128 | ls64 | +0.11 (-0.04 to +0.19) | -0.01 (-0.20 to +0.07) | +0.32 (+0.17 to +0.53) |
| boosted trees | ls128 | ly150 | +0.18 (+0.07 to +0.21) | +0.09 (-0.22 to +0.12) | +0.07 (+0.01 to +0.10) |
| boosted trees | ls128 | ly300 | -0.12 (-0.31 to +0.01) | -0.04 (-0.14 to +0.07) | -0.01 (-0.05 to +0.00) |
| boosted trees | ls128 | m1 | +0.04 (-0.00 to +0.14) | -0.12 (-0.20 to -0.06) | +0.04 (+0.00 to +0.11) |
| boosted trees | ls128 | ouster | +0.11 (+0.03 to +0.15) | -0.29 (-0.70 to -0.18) | +0.60 (+0.43 to +0.69) |
| boosted trees | ls64 | ls128 | -0.09 (-0.20 to -0.05) | -0.06 (-0.11 to -0.03) | +0.05 (-0.04 to +0.18) |
| boosted trees | ls64 | ly150 | +0.12 (-0.04 to +0.16) | +0.06 (-0.41 to +0.09) | +0.11 (-0.00 to +0.17) |
| boosted trees | ls64 | ly300 | -0.29 (-0.54 to -0.11) | -0.17 (-0.32 to -0.02) | -0.04 (-0.11 to -0.02) |
| boosted trees | ls64 | m1 | -0.50 (-0.60 to -0.22) | -0.44 (-0.47 to -0.36) | +0.05 (-0.03 to +0.09) |
| boosted trees | ls64 | ouster | +0.04 (-0.48 to +0.07) | -0.39 (-0.71 to -0.31) | +0.22 (+0.04 to +0.33) |
| boosted trees | ly150 | ls128 | -0.33 (-0.77 to -0.12) | -0.31 (-0.75 to -0.15) | -0.01 (-0.05 to +0.03) |
| boosted trees | ly150 | ls64 | -0.47 (-0.66 to -0.06) | -0.49 (-0.67 to -0.21) | +0.06 (-0.07 to +0.23) |
| boosted trees | ly150 | ly300 | -0.29 (-0.58 to -0.06) | -0.25 (-0.45 to -0.06) | -0.02 (-0.08 to +0.00) |
| boosted trees | ly150 | m1 | -0.20 (-0.75 to +0.03) | -0.55 (-0.77 to -0.36) | +0.06 (-0.03 to +0.11) |
| boosted trees | ly150 | ouster | +0.03 (-0.36 to +0.04) | -0.47 (-0.77 to -0.39) | +0.31 (+0.07 to +0.54) |
| boosted trees | ly300 | ls128 | -0.01 (-0.12 to +0.07) | -0.48 (-0.67 to -0.31) | +0.29 (+0.08 to +0.65) |
| boosted trees | ly300 | ls64 | +0.14 (-0.03 to +0.23) | -0.38 (-0.56 to -0.13) | +0.72 (+0.44 to +0.86) |
| boosted trees | ly300 | ly150 | +0.18 (-0.52 to +0.22) | -0.61 (-0.66 to -0.44) | +0.26 (+0.01 to +0.76) |
| boosted trees | ly300 | m1 | -0.01 (-0.05 to +0.19) | -0.71 (-0.79 to -0.60) | +0.55 (+0.33 to +0.93) |
| boosted trees | ly300 | ouster | +0.11 (-0.04 to +0.36) | -0.59 (-0.87 to -0.51) | +0.60 (+0.37 to +0.92) |
| boosted trees | m1 | ls128 | -0.48 (-0.54 to -0.44) | -0.33 (-0.41 to -0.30) | -0.02 (-0.04 to +0.00) |
| boosted trees | m1 | ls64 | -0.36 (-0.56 to -0.25) | -0.23 (-0.34 to -0.15) | -0.04 (-0.24 to +0.10) |
| boosted trees | m1 | ly150 | -0.20 (-0.44 to -0.17) | -0.13 (-0.30 to -0.12) | -0.00 (-0.01 to +0.01) |
| boosted trees | m1 | ly300 | -0.35 (-0.50 to -0.20) | -0.23 (-0.32 to -0.07) | -0.04 (-0.11 to -0.02) |
| boosted trees | m1 | ouster | +0.05 (-0.06 to +0.07) | +0.05 (-0.58 to +0.10) | +0.15 (+0.06 to +0.25) |
| boosted trees | ouster | ls128 | -0.27 (-0.36 to -0.18) | -0.30 (-0.39 to -0.19) | -0.13 (-0.35 to +0.01) |
| boosted trees | ouster | ls64 | -0.07 (-0.17 to -0.03) | -0.20 (-0.42 to -0.04) | +0.24 (+0.05 to +0.40) |
| boosted trees | ouster | ly150 | -0.06 (-0.34 to -0.00) | -0.23 (-0.23 to -0.20) | +0.03 (-0.01 to +0.10) |
| boosted trees | ouster | ly300 | -0.34 (-0.47 to -0.25) | -0.24 (-0.33 to -0.12) | -0.04 (-0.11 to -0.01) |
| boosted trees | ouster | m1 | -0.31 (-0.38 to -0.06) | -0.49 (-0.60 to -0.11) | +0.10 (+0.03 to +0.12) |
| boosted trees, no intensity | ls128 | ls64 | +0.01 (-0.10 to +0.06) | -0.07 (-0.20 to +0.02) | +0.18 (+0.02 to +0.44) |
| boosted trees, no intensity | ls128 | ly150 | +0.09 (+0.01 to +0.11) | +0.05 (+0.01 to +0.06) | +0.04 (+0.02 to +0.09) |
| boosted trees, no intensity | ls128 | ly300 | +0.05 (-0.13 to +0.18) | +0.16 (+0.04 to +0.30) | -0.13 (-0.28 to -0.06) |
| boosted trees, no intensity | ls128 | m1 | +0.06 (+0.01 to +0.20) | -0.32 (-0.45 to -0.21) | +0.39 (+0.07 to +0.60) |
| boosted trees, no intensity | ls128 | ouster | +0.23 (+0.12 to +0.44) | -0.26 (-0.64 to -0.12) | +0.66 (+0.53 to +0.75) |
| boosted trees, no intensity | ls64 | ls128 | -0.10 (-0.23 to -0.04) | -0.07 (-0.16 to -0.04) | -0.04 (-0.17 to +0.02) |
| boosted trees, no intensity | ls64 | ly150 | -0.17 (-0.30 to +0.12) | -0.10 (-0.13 to -0.05) | +0.08 (-0.05 to +0.14) |
| boosted trees, no intensity | ls64 | ly300 | +0.03 (-0.20 to +0.19) | +0.16 (+0.01 to +0.36) | -0.16 (-0.37 to -0.06) |
| boosted trees, no intensity | ls64 | m1 | -0.24 (-0.37 to +0.12) | -0.34 (-0.40 to -0.20) | +0.30 (+0.01 to +0.37) |
| boosted trees, no intensity | ls64 | ouster | +0.23 (+0.11 to +0.47) | -0.27 (-0.67 to -0.11) | +0.49 (+0.37 to +0.58) |
| boosted trees, no intensity | ly150 | ls128 | -0.02 (-0.13 to +0.01) | -0.15 (-0.29 to -0.07) | -0.02 (-0.05 to +0.01) |
| boosted trees, no intensity | ly150 | ls64 | +0.09 (+0.02 to +0.12) | -0.15 (-0.28 to -0.02) | +0.22 (+0.02 to +0.35) |
| boosted trees, no intensity | ly150 | ly300 | +0.02 (-0.21 to +0.21) | +0.12 (-0.02 to +0.27) | -0.11 (-0.22 to -0.05) |
| boosted trees, no intensity | ly150 | m1 | +0.06 (+0.01 to +0.18) | -0.56 (-0.69 to -0.29) | +0.31 (+0.09 to +0.38) |
| boosted trees, no intensity | ly150 | ouster | +0.24 (+0.12 to +0.55) | -0.44 (-0.75 to -0.14) | +0.68 (+0.37 to +0.83) |
| boosted trees, no intensity | ly300 | ls128 | -0.08 (-0.22 to +0.03) | -0.26 (-0.46 to -0.09) | -0.09 (-0.15 to -0.05) |
| boosted trees, no intensity | ly300 | ls64 | +0.06 (-0.11 to +0.14) | -0.15 (-0.27 to -0.05) | +0.28 (-0.02 to +0.54) |
| boosted trees, no intensity | ly300 | ly150 | +0.08 (-0.50 to +0.12) | -0.19 (-0.32 to -0.12) | +0.00 (-0.12 to +0.35) |
| boosted trees, no intensity | ly300 | m1 | -0.02 (-0.05 to +0.14) | -0.43 (-0.66 to -0.26) | +0.30 (+0.19 to +0.49) |
| boosted trees, no intensity | ly300 | ouster | +0.17 (-0.21 to +0.52) | -0.47 (-0.77 to -0.14) | +0.48 (+0.25 to +0.78) |
| boosted trees, no intensity | m1 | ls128 | -0.53 (-0.60 to -0.48) | -0.38 (-0.46 to -0.34) | -0.15 (-0.31 to -0.06) |
| boosted trees, no intensity | m1 | ls64 | -0.44 (-0.61 to -0.36) | -0.24 (-0.37 to -0.12) | -0.29 (-0.44 to -0.11) |
| boosted trees, no intensity | m1 | ly150 | -0.35 (-0.39 to -0.35) | -0.22 (-0.27 to +0.04) | -0.10 (-0.14 to -0.02) |
| boosted trees, no intensity | m1 | ly300 | -0.28 (-0.39 to -0.17) | -0.12 (-0.24 to +0.10) | -0.16 (-0.38 to -0.08) |
| boosted trees, no intensity | m1 | ouster | +0.17 (+0.02 to +0.21) | +0.11 (-0.16 to +0.16) | +0.15 (+0.06 to +0.21) |
| boosted trees, no intensity | ouster | ls128 | -0.79 (-0.84 to -0.64) | -0.71 (-0.80 to -0.57) | -0.28 (-0.69 to -0.06) |
| boosted trees, no intensity | ouster | ls64 | -0.64 (-0.80 to -0.57) | -0.45 (-0.59 to -0.37) | -0.39 (-0.61 to -0.19) |
| boosted trees, no intensity | ouster | ly150 | -0.64 (-0.69 to -0.43) | -0.59 (-0.73 to -0.14) | -0.11 (-0.15 to -0.01) |
| boosted trees, no intensity | ouster | ly300 | -0.53 (-0.71 to -0.36) | -0.46 (-0.62 to -0.24) | -0.16 (-0.38 to -0.07) |
| boosted trees, no intensity | ouster | m1 | -0.68 (-0.89 to -0.18) | -0.54 (-0.83 to -0.10) | -0.01 (-0.02 to -0.00) |
| boosted trees, ranks | ls128 | ls64 | +0.07 (-0.08 to +0.15) | -0.04 (-0.23 to +0.05) | +0.29 (+0.12 to +0.52) |
| boosted trees, ranks | ls128 | ly150 | +0.14 (+0.07 to +0.16) | +0.02 (-0.42 to +0.05) | +0.19 (+0.05 to +0.23) |
| boosted trees, ranks | ls128 | ly300 | +0.00 (-0.21 to +0.16) | +0.07 (-0.05 to +0.20) | -0.05 (-0.15 to -0.01) |
| boosted trees, ranks | ls128 | m1 | +0.05 (+0.01 to +0.20) | -0.35 (-0.51 to -0.16) | +0.33 (+0.07 to +0.52) |
| boosted trees, ranks | ls128 | ouster | +0.07 (+0.03 to +0.33) | -0.28 (-0.64 to -0.19) | +0.61 (+0.48 to +0.68) |
| boosted trees, ranks | ls64 | ls128 | -0.07 (-0.15 to -0.01) | -0.08 (-0.16 to -0.03) | +0.04 (-0.04 to +0.14) |
| boosted trees, ranks | ls64 | ly150 | +0.07 (-0.03 to +0.09) | -0.06 (-0.61 to +0.01) | +0.24 (+0.01 to +0.35) |
| boosted trees, ranks | ls64 | ly300 | -0.01 (-0.26 to +0.17) | +0.08 (-0.07 to +0.25) | -0.06 (-0.16 to -0.01) |
| boosted trees, ranks | ls64 | m1 | -0.20 (-0.31 to +0.08) | -0.48 (-0.62 to -0.12) | +0.31 (+0.02 to +0.42) |
| boosted trees, ranks | ls64 | ouster | +0.06 (+0.03 to +0.32) | -0.27 (-0.62 to -0.14) | +0.26 (+0.05 to +0.42) |
| boosted trees, ranks | ly150 | ls128 | -0.30 (-0.72 to -0.12) | -0.30 (-0.71 to -0.15) | -0.05 (-0.08 to -0.01) |
| boosted trees, ranks | ly150 | ls64 | -0.47 (-0.66 to -0.08) | -0.48 (-0.66 to -0.16) | +0.08 (-0.07 to +0.23) |
| boosted trees, ranks | ly150 | ly300 | -0.23 (-0.48 to -0.03) | -0.12 (-0.28 to +0.05) | -0.06 (-0.16 to -0.02) |
| boosted trees, ranks | ly150 | m1 | -0.14 (-0.63 to +0.05) | -0.53 (-0.71 to -0.35) | +0.05 (-0.01 to +0.09) |
| boosted trees, ranks | ly150 | ouster | +0.05 (+0.04 to +0.30) | -0.51 (-0.78 to -0.42) | +0.38 (+0.13 to +0.61) |
| boosted trees, ranks | ly300 | ls128 | -0.10 (-0.26 to +0.03) | -0.36 (-0.59 to -0.16) | -0.12 (-0.38 to +0.02) |
| boosted trees, ranks | ly300 | ls64 | +0.11 (-0.06 to +0.20) | -0.23 (-0.44 to -0.07) | +0.50 (+0.20 to +0.71) |
| boosted trees, ranks | ly300 | ly150 | +0.12 (-0.39 to +0.14) | -0.33 (-0.50 to -0.25) | +0.07 (-0.01 to +0.33) |
| boosted trees, ranks | ly300 | m1 | -0.10 (-0.15 to +0.17) | -0.53 (-0.70 to -0.36) | +0.29 (+0.10 to +0.72) |
| boosted trees, ranks | ly300 | ouster | +0.07 (-0.01 to +0.42) | -0.60 (-0.85 to -0.47) | +0.47 (+0.19 to +0.89) |
| boosted trees, ranks | m1 | ls128 | -0.55 (-0.61 to -0.46) | -0.39 (-0.49 to -0.30) | -0.04 (-0.06 to -0.01) |
| boosted trees, ranks | m1 | ls64 | -0.42 (-0.59 to -0.33) | -0.26 (-0.35 to -0.18) | -0.13 (-0.31 to +0.03) |
| boosted trees, ranks | m1 | ly150 | -0.35 (-0.35 to -0.29) | -0.24 (-0.25 to -0.19) | -0.00 (-0.01 to +0.01) |
| boosted trees, ranks | m1 | ly300 | -0.30 (-0.49 to -0.14) | -0.18 (-0.29 to +0.01) | -0.06 (-0.16 to -0.02) |
| boosted trees, ranks | m1 | ouster | +0.00 (-0.03 to +0.04) | +0.03 (-0.51 to +0.06) | +0.13 (+0.05 to +0.22) |
| boosted trees, ranks | ouster | ls128 | -0.44 (-0.51 to -0.38) | -0.29 (-0.37 to -0.23) | -0.16 (-0.44 to -0.01) |
| boosted trees, ranks | ouster | ls64 | -0.25 (-0.27 to -0.22) | -0.11 (-0.17 to +0.00) | -0.16 (-0.28 to -0.06) |
| boosted trees, ranks | ouster | ly150 | -0.17 (-0.37 to -0.13) | -0.17 (-0.64 to -0.12) | +0.01 (-0.01 to +0.03) |
| boosted trees, ranks | ouster | ly300 | -0.33 (-0.50 to -0.20) | -0.21 (-0.31 to -0.07) | -0.06 (-0.16 to -0.02) |
| boosted trees, ranks | ouster | m1 | -0.46 (-0.56 to -0.23) | -0.38 (-0.43 to -0.15) | -0.02 (-0.04 to +0.02) |
| intensity threshold | ls128 | ls64 | +0.03 (+0.00 to +0.15) | -0.00 (-0.03 to +0.05) | +0.06 (+0.00 to +0.09) |
| intensity threshold | ls128 | ly150 | +0.01 (+0.00 to +0.01) | -0.04 (-0.55 to -0.02) | +0.06 (+0.01 to +0.09) |
| intensity threshold | ls128 | ly300 | -0.35 (-0.46 to -0.27) | -0.18 (-0.22 to -0.12) | -0.03 (-0.05 to -0.01) |
| intensity threshold | ls128 | m1 | -0.06 (-0.26 to -0.01) | +0.00 (-0.05 to +0.07) | -0.24 (-0.54 to -0.08) |
| intensity threshold | ls128 | ouster | -0.73 (-0.90 to -0.08) | -0.45 (-0.53 to +0.13) | -0.09 (-0.24 to -0.02) |
| intensity threshold | ls64 | ls128 | -0.04 (-0.13 to -0.01) | -0.01 (-0.02 to +0.01) | -0.04 (-0.12 to -0.00) |
| intensity threshold | ls64 | ly150 | +0.00 (+0.00 to +0.00) | -0.03 (-0.55 to +0.00) | +0.06 (+0.00 to +0.09) |
| intensity threshold | ls64 | ly300 | -0.39 (-0.52 to -0.28) | -0.22 (-0.25 to -0.15) | -0.03 (-0.05 to -0.01) |
| intensity threshold | ls64 | m1 | -0.07 (-0.28 to -0.02) | -0.01 (-0.06 to +0.06) | -0.25 (-0.59 to -0.08) |
| intensity threshold | ls64 | ouster | -0.73 (-0.90 to -0.08) | -0.45 (-0.53 to -0.01) | -0.09 (-0.25 to -0.02) |
| intensity threshold | ly150 | ls128 | -0.26 (-0.49 to -0.09) | -0.19 (-0.49 to -0.03) | -0.08 (-0.12 to -0.04) |
| intensity threshold | ly150 | ls64 | -0.28 (-0.48 to -0.10) | -0.20 (-0.35 to -0.03) | -0.03 (-0.11 to -0.00) |
| intensity threshold | ly150 | ly300 | -0.43 (-0.53 to -0.36) | -0.27 (-0.35 to -0.18) | -0.03 (-0.05 to -0.01) |
| intensity threshold | ly150 | m1 | -0.10 (-0.37 to -0.02) | -0.06 (-0.10 to -0.03) | -0.28 (-0.59 to -0.10) |
| intensity threshold | ly150 | ouster | -0.73 (-0.90 to -0.08) | -0.45 (-0.53 to -0.02) | -0.09 (-0.25 to -0.02) |
| intensity threshold | ly300 | ls128 | +0.13 (+0.10 to +0.16) | -0.30 (-0.42 to -0.18) | +0.39 (+0.30 to +0.55) |
| intensity threshold | ly300 | ls64 | +0.27 (+0.15 to +0.35) | -0.18 (-0.31 to -0.02) | +0.53 (+0.46 to +0.57) |
| intensity threshold | ly300 | ly150 | +0.10 (+0.01 to +0.12) | -0.48 (-0.78 to -0.44) | +0.28 (+0.14 to +0.49) |
| intensity threshold | ly300 | m1 | +0.53 (+0.10 to +0.71) | +0.12 (+0.00 to +0.21) | +0.09 (-0.09 to +0.52) |
| intensity threshold | ly300 | ouster | -0.02 (-0.06 to +0.17) | +0.03 (-0.01 to +0.11) | -0.00 (-0.04 to +0.02) |
| intensity threshold | m1 | ls128 | +0.06 (-0.02 to +0.15) | -0.18 (-0.38 to -0.03) | +0.34 (+0.18 to +0.54) |
| intensity threshold | m1 | ls64 | +0.23 (+0.10 to +0.32) | -0.09 (-0.29 to +0.09) | +0.28 (+0.04 to +0.60) |
| intensity threshold | m1 | ly150 | +0.00 (+0.00 to +0.01) | -0.11 (-0.76 to +0.00) | +0.13 (+0.00 to +0.20) |
| intensity threshold | m1 | ly300 | -0.23 (-0.45 to -0.05) | -0.09 (-0.19 to -0.00) | -0.03 (-0.04 to -0.00) |
| intensity threshold | m1 | ouster | -0.70 (-0.90 to +0.03) | -0.41 (-0.53 to +0.04) | -0.06 (-0.20 to +0.00) |
| intensity threshold | ouster | ls128 | +0.13 (+0.10 to +0.16) | -0.28 (-0.43 to -0.13) | +0.40 (+0.24 to +0.66) |
| intensity threshold | ouster | ls64 | +0.25 (+0.14 to +0.34) | -0.19 (-0.33 to +0.04) | +0.54 (+0.24 to +0.72) |
| intensity threshold | ouster | ly150 | +0.10 (+0.00 to +0.13) | -0.50 (-0.74 to -0.16) | +0.25 (+0.03 to +0.58) |
| intensity threshold | ouster | ly300 | -0.02 (-0.06 to +0.05) | -0.03 (-0.06 to +0.01) | -0.00 (-0.02 to +0.02) |
| intensity threshold | ouster | m1 | +0.56 (-0.00 to +0.81) | +0.11 (-0.06 to +0.19) | +0.15 (-0.01 to +0.58) |
| intensity threshold, ranks | ls128 | ls64 | -0.20 (-0.24 to -0.05) | -0.11 (-0.20 to +0.04) | -0.08 (-0.19 to +0.01) |
| intensity threshold, ranks | ls128 | ly150 | +0.06 (+0.00 to +0.07) | -0.29 (-0.80 to -0.20) | +0.23 (+0.05 to +0.29) |
| intensity threshold, ranks | ls128 | ly300 | -0.03 (-0.12 to +0.03) | +0.02 (-0.00 to +0.04) | -0.02 (-0.02 to -0.00) |
| intensity threshold, ranks | ls128 | m1 | +0.11 (+0.02 to +0.18) | +0.04 (-0.01 to +0.18) | -0.03 (-0.27 to +0.08) |
| intensity threshold, ranks | ls128 | ouster | -0.23 (-0.40 to +0.42) | -0.04 (-0.10 to +0.30) | -0.00 (-0.09 to +0.05) |
| intensity threshold, ranks | ls64 | ls128 | +0.06 (-0.03 to +0.11) | +0.04 (+0.00 to +0.08) | +0.03 (-0.11 to +0.13) |
| intensity threshold, ranks | ls64 | ly150 | +0.07 (+0.01 to +0.09) | -0.40 (-0.83 to -0.28) | +0.35 (+0.11 to +0.44) |
| intensity threshold, ranks | ls64 | ly300 | +0.07 (-0.10 to +0.17) | +0.02 (-0.03 to +0.07) | -0.00 (-0.02 to +0.00) |
| intensity threshold, ranks | ls64 | m1 | +0.25 (+0.03 to +0.32) | +0.06 (-0.03 to +0.25) | +0.04 (-0.43 to +0.25) |
| intensity threshold, ranks | ls64 | ouster | -0.02 (-0.20 to +0.65) | +0.04 (-0.04 to +0.39) | +0.03 (-0.07 to +0.08) |
| intensity threshold, ranks | ly150 | ls128 | -0.45 (-0.56 to -0.38) | -0.41 (-0.54 to -0.26) | -0.08 (-0.12 to -0.04) |
| intensity threshold, ranks | ly150 | ls64 | -0.46 (-0.59 to -0.39) | -0.39 (-0.49 to -0.18) | -0.15 (-0.28 to -0.05) |
| intensity threshold, ranks | ly150 | ly300 | -0.39 (-0.46 to -0.34) | -0.23 (-0.31 to -0.13) | -0.03 (-0.05 to -0.01) |
| intensity threshold, ranks | ly150 | m1 | -0.04 (-0.17 to +0.00) | +0.02 (-0.01 to +0.14) | -0.22 (-0.50 to -0.05) |
| intensity threshold, ranks | ly150 | ouster | -0.60 (-0.76 to +0.01) | -0.28 (-0.33 to +0.07) | -0.06 (-0.18 to -0.01) |
| intensity threshold, ranks | ly300 | ls128 | -0.01 (-0.11 to +0.09) | -0.01 (-0.07 to +0.04) | -0.02 (-0.03 to +0.00) |
| intensity threshold, ranks | ly300 | ls64 | -0.10 (-0.17 to +0.00) | -0.05 (-0.09 to +0.02) | -0.03 (-0.08 to +0.01) |
| intensity threshold, ranks | ly300 | ly150 | +0.07 (+0.01 to +0.09) | -0.34 (-0.78 to -0.28) | +0.23 (+0.10 to +0.27) |
| intensity threshold, ranks | ly300 | m1 | +0.23 (+0.04 to +0.32) | +0.09 (-0.00 to +0.23) | -0.02 (-0.22 to +0.14) |
| intensity threshold, ranks | ly300 | ouster | -0.08 (-0.20 to +0.33) | +0.01 (-0.03 to +0.25) | +0.01 (-0.06 to +0.05) |
| intensity threshold, ranks | m1 | ls128 | -0.41 (-0.57 to -0.21) | -0.45 (-0.60 to -0.28) | +0.11 (-0.05 to +0.35) |
| intensity threshold, ranks | m1 | ls64 | -0.38 (-0.53 to -0.08) | -0.35 (-0.44 to -0.14) | -0.00 (-0.30 to +0.37) |
| intensity threshold, ranks | m1 | ly150 | -0.56 (-0.69 to +0.00) | -0.44 (-0.69 to +0.00) | +0.07 (-0.08 to +0.14) |
| intensity threshold, ranks | m1 | ly300 | -0.31 (-0.56 to -0.06) | -0.22 (-0.34 to -0.09) | -0.02 (-0.04 to +0.05) |
| intensity threshold, ranks | m1 | ouster | -0.66 (-0.89 to +0.17) | -0.38 (-0.51 to +0.14) | -0.03 (-0.16 to +0.05) |
| intensity threshold, ranks | ouster | ls128 | -0.21 (-0.48 to +0.03) | -0.28 (-0.52 to -0.15) | +0.01 (-0.06 to +0.13) |
| intensity threshold, ranks | ouster | ls64 | -0.38 (-0.52 to +0.01) | -0.34 (-0.54 to -0.08) | +0.12 (-0.13 to +0.28) |
| intensity threshold, ranks | ouster | ly150 | -0.07 (-0.90 to +0.10) | -0.41 (-0.94 to +0.00) | +0.08 (-0.01 to +0.36) |
| intensity threshold, ranks | ouster | ly300 | -0.10 (-0.25 to +0.10) | -0.10 (-0.20 to -0.02) | +0.01 (-0.03 to +0.05) |
| intensity threshold, ranks | ouster | m1 | +0.24 (-0.12 to +0.39) | +0.17 (+0.03 to +0.24) | -0.06 (-0.11 to +0.13) |
| no filter | ls128 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls128 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ls64 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly150 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ly300 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | m1 | ouster | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls128 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ls64 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly150 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | ly300 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |
| no filter | ouster | m1 | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) | +0.00 (+0.00 to +0.00) |

## Neighbour filter search

| Method | Goal | Settings on the border of the search |
|---|---|---|
| DROR | recall | 13 of 24 |
| DROR | f1 | 20 of 24 |
| LIDROR | recall | 18 of 24 |
| LIDROR | f1 | 21 of 24 |
| LIDROR, ranks | recall | 18 of 24 |
| LIDROR, ranks | f1 | 21 of 24 |
