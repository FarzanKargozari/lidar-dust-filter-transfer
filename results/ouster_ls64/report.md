| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |
|---|---|---|---|---|---|
| DROR, tuned | ls64 | ls64 | 0.711 (0.638 to 0.844) | 0.218 (0.143 to 0.324) | 0.770 (0.581 to 0.852) |
| DROR, tuned | ouster | ls64 | 0.711 (0.638 to 0.844) | 0.218 (0.143 to 0.324) | 0.771 (0.581 to 0.852) |
| Intensity, tuned [rank] | ls64 | ls64 | 0.882 (0.851 to 0.920) | 0.300 (0.156 to 0.484) | 0.592 (0.511 to 0.669) |
| Intensity, tuned [rank] | ouster | ls64 | 0.887 (0.859 to 0.924) | 0.287 (0.149 to 0.464) | 0.617 (0.532 to 0.694) |
| Intensity, tuned [raw] | ls64 | ls64 | 0.882 (0.851 to 0.920) | 0.300 (0.156 to 0.484) | 0.592 (0.511 to 0.669) |
| Intensity, tuned [raw] | ouster | ls64 | 0.977 (0.968 to 0.990) | 0.212 (0.112 to 0.361) | 0.978 (0.956 to 0.990) |
| LIDROR, published settings [raw] | ls64 | ls64 | 0.474 (0.412 to 0.590) | 0.357 (0.256 to 0.449) | 0.233 (0.197 to 0.273) |
| LIDROR, published settings [raw] | ouster | ls64 | 0.474 (0.412 to 0.590) | 0.357 (0.256 to 0.449) | 0.233 (0.197 to 0.273) |
| LIDROR, tuned [rank] | ls64 | ls64 | 0.682 (0.617 to 0.806) | 0.227 (0.147 to 0.335) | 0.702 (0.527 to 0.772) |
| LIDROR, tuned [rank] | ouster | ls64 | 0.697 (0.628 to 0.823) | 0.220 (0.144 to 0.326) | 0.752 (0.561 to 0.826) |
| LIDROR, tuned [raw] | ls64 | ls64 | 0.682 (0.617 to 0.806) | 0.227 (0.147 to 0.335) | 0.702 (0.527 to 0.772) |
| LIDROR, tuned [raw] | ouster | ls64 | 0.711 (0.638 to 0.844) | 0.218 (0.143 to 0.324) | 0.770 (0.580 to 0.851) |
| boosted trees [rank] | ls64 | ls64 | 0.884 (0.785 to 0.926) | 0.845 (0.681 to 0.922) | 0.218 (0.159 to 0.323) |
| boosted trees [rank] | ouster | ls64 | 0.531 (0.386 to 0.593) | 0.684 (0.541 to 0.738) | 0.025 (0.012 to 0.053) |
| boosted trees [raw] | ls64 | ls64 | 0.884 (0.777 to 0.930) | 0.838 (0.662 to 0.924) | 0.236 (0.179 to 0.344) |
| boosted trees [raw] | ouster | ls64 | 0.288 (0.187 to 0.337) | 0.345 (0.177 to 0.453) | 0.083 (0.047 to 0.160) |
| boosted trees, no intensity | ls64 | ls64 | 0.890 (0.800 to 0.935) | 0.703 (0.510 to 0.833) | 0.500 (0.423 to 0.590) |
| boosted trees, no intensity | ouster | ls64 | 0.272 (0.171 to 0.350) | 0.405 (0.275 to 0.498) | 0.117 (0.074 to 0.157) |
| no filter | ls64 | ls64 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| no filter | ouster | ls64 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| DROR, tuned | ls64 | ouster | 0.736 (0.678 to 1.000) | 0.045 (0.006 to 0.103) | 0.883 (0.796 to 1.000) |
| DROR, tuned | ouster | ouster | 0.736 (0.678 to 1.000) | 0.045 (0.006 to 0.103) | 0.883 (0.796 to 1.000) |
| Intensity, tuned [rank] | ls64 | ouster | 0.989 (0.913 to 0.996) | 0.149 (0.016 to 0.292) | 0.246 (0.214 to 0.461) |
| Intensity, tuned [rank] | ouster | ouster | 0.991 (0.920 to 0.998) | 0.132 (0.014 to 0.265) | 0.288 (0.256 to 0.510) |
| Intensity, tuned [raw] | ls64 | ouster | 0.271 (0.182 to 0.750) | 0.254 (0.134 to 0.319) | 0.026 (0.016 to 0.086) |
| Intensity, tuned [raw] | ouster | ouster | 0.991 (0.920 to 0.998) | 0.132 (0.014 to 0.265) | 0.288 (0.256 to 0.510) |
| LIDROR, published settings [raw] | ls64 | ouster | 0.053 (0.024 to 0.336) | 0.082 (0.042 to 0.215) | 0.010 (0.006 to 0.035) |
| LIDROR, published settings [raw] | ouster | ouster | 0.053 (0.024 to 0.336) | 0.082 (0.042 to 0.215) | 0.010 (0.006 to 0.035) |
| LIDROR, tuned [rank] | ls64 | ouster | 0.736 (0.678 to 1.000) | 0.055 (0.007 to 0.123) | 0.583 (0.550 to 0.761) |
| LIDROR, tuned [rank] | ouster | ouster | 0.736 (0.678 to 1.000) | 0.049 (0.006 to 0.113) | 0.677 (0.644 to 0.855) |
| LIDROR, tuned [raw] | ls64 | ouster | 0.723 (0.662 to 0.966) | 0.139 (0.021 to 0.266) | 0.183 (0.150 to 0.388) |
| LIDROR, tuned [raw] | ouster | ouster | 0.736 (0.678 to 1.000) | 0.049 (0.006 to 0.113) | 0.677 (0.644 to 0.855) |
| boosted trees [rank] | ls64 | ouster | 0.996 (0.952 to 0.999) | 0.324 (0.048 to 0.517) | 0.409 (0.268 to 0.465) |
| boosted trees [rank] | ouster | ouster | 0.964 (0.650 to 0.990) | 0.909 (0.682 to 0.971) | 0.001 (0.000 to 0.003) |
| boosted trees [raw] | ls64 | ouster | 0.966 (0.682 to 0.989) | 0.189 (0.016 to 0.366) | 0.554 (0.307 to 0.624) |
| boosted trees [raw] | ouster | ouster | 0.960 (0.634 to 0.988) | 0.904 (0.646 to 0.962) | 0.001 (0.000 to 0.002) |
| boosted trees, no intensity | ls64 | ouster | 0.997 (0.966 to 1.000) | 0.237 (0.029 to 0.436) | 0.628 (0.526 to 0.716) |
| boosted trees, no intensity | ouster | ouster | 0.953 (0.595 to 0.983) | 0.801 (0.224 to 0.900) | 0.089 (0.036 to 0.125) |
| no filter | ls64 | ouster | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| no filter | ouster | ouster | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |

Change when a method is tuned on the other sensor:

| Method | Tested on | Tuned on | Dust F1 | Obstacle points lost |
|---|---|---|---|---|
| DROR, tuned | ls64 | ouster | -0.000 (-0.001 to -0.000) | 0.000 (0.000 to 0.001) |
| Intensity, tuned [rank] | ls64 | ouster | -0.014 (-0.022 to -0.007) | 0.025 (0.018 to 0.028) |
| Intensity, tuned [raw] | ls64 | ouster | -0.088 (-0.149 to -0.044) | 0.387 (0.311 to 0.451) |
| LIDROR, published settings [raw] | ls64 | ouster | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| LIDROR, tuned [rank] | ls64 | ouster | -0.008 (-0.015 to -0.003) | 0.051 (0.022 to 0.077) |
| LIDROR, tuned [raw] | ls64 | ouster | -0.010 (-0.021 to -0.002) | 0.068 (0.035 to 0.111) |
| boosted trees [rank] | ls64 | ouster | -0.161 (-0.192 to -0.126) | -0.193 (-0.282 to -0.145) |
| boosted trees [raw] | ls64 | ouster | -0.493 (-0.536 to -0.451) | -0.154 (-0.266 to -0.065) |
| boosted trees, no intensity | ls64 | ouster | -0.298 (-0.389 to -0.194) | -0.383 (-0.435 to -0.342) |
| no filter | ls64 | ouster | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| DROR, tuned | ouster | ls64 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| Intensity, tuned [rank] | ouster | ls64 | 0.017 (0.002 to 0.028) | -0.042 (-0.048 to -0.038) |
| Intensity, tuned [raw] | ouster | ls64 | 0.121 (0.000 to 0.221) | -0.263 (-0.425 to -0.237) |
| LIDROR, published settings [raw] | ouster | ls64 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
| LIDROR, tuned [rank] | ouster | ls64 | 0.005 (0.001 to 0.011) | -0.093 (-0.110 to -0.075) |
| LIDROR, tuned [raw] | ouster | ls64 | 0.090 (0.014 to 0.152) | -0.494 (-0.527 to -0.434) |
| boosted trees [rank] | ouster | ls64 | -0.585 (-0.795 to -0.392) | 0.408 (0.266 to 0.463) |
| boosted trees [raw] | ouster | ls64 | -0.715 (-0.855 to -0.527) | 0.553 (0.304 to 0.623) |
| boosted trees, no intensity | ouster | ls64 | -0.564 (-0.679 to -0.193) | 0.539 (0.469 to 0.612) |
| no filter | ouster | ls64 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) |
