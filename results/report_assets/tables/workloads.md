| Case | Spatial dimensions | Channels | Sampling | Sensitivities | Operations |
|---|---|---|---|---|---|
| Cartesian 2D | 64 x 64 | 1 | Fully sampled | Not required | fft -i -u 3 |
| Cartesian 3D | 64 x 64 x 64 | 1 | Fully sampled | Not required | fft -i -u 7 |
| Original 3D CS | 64 x 64 x 64 | 1 | Supplied binary mask | Supplied constant sensitivity map | pics |
| Extended 3D CS | 64 x 64 x 64 | 8 | Estimated with BART pattern | ecalib with one ESPIRiT map set | pattern; ecalib; pics |
