# Synthetic 2D Familiarization

This initial exercise used a fully sampled BART phantom and an independent
NumPy inverse Fourier transform to check the reconstruction conventions.

This directory preserves Ricardo's supplied numerical records and five
synthetic figures. The original run preceded the repository's first commit
and is separate from the later manual–automated comparisons and
operator-intervention measurements.

## Case and recorded results

The input was a 64 × 64, single-channel, fully sampled synthetic image, with
trailing singleton dimensions. Fourier transforms were centered and unitary
over array axes 0 and 1.

BART files stored complex64 values. The NumPy calculation and comparisons
used complex128 arrays, with Python 3.13.17 and NumPy 2.5.4.

| Comparison | Complex relative L2 error | Denominator |
| --- | ---: | --- |
| BART vs reference | 1.442448308e-07 | Reference norm |
| NumPy vs reference | 9.412963986e-08 | Reference norm |
| BART vs NumPy | 1.029663011e-07 | NumPy reconstruction norm |

These results document numerical agreement for this fixture. No acceptance
tolerance was applied, and the smaller NumPy error does not establish a
general ranking of reconstruction methods.

## Evidence files

| File | Content |
| --- | --- |
| `comparison.txt` | Supplied independent Fourier-comparison output |
| `nrmse.txt` | Supplied BART NRMSE output |
| `reported-metrics.csv` | Transcription of the reported numerical results |
| `plot-info.txt` | Plotting settings and dependency information |
| `started-utc.txt` | Supplied start-time record |
| `uploaded-figures-sha256.txt` | Hashes of the supplied PNG copies |

The original complex arrays and complete local run directory are not
included here. The figure hashes identify the supplied copies; equality
against the original files on Ricardo's computer was not independently
verified.

## Figures

| Figure | Content |
| --- | --- |
| [01_reference.png](figures/01_reference.png) | Reference magnitude |
| [02_kspace.png](figures/02_kspace.png) | Centered k-space, ln(1 + magnitude) |
| [03_bart.png](figures/03_bart.png) | BART reconstruction magnitude |
| [04_numpy.png](figures/04_numpy.png) | NumPy reconstruction magnitude |
| [05_residual.png](figures/05_residual.png) | Absolute complex difference: NumPy minus reference |

The reference, BART and NumPy magnitude images share the 0–1 display range.
K-space and residual images use separate scales. The residual scale is
approximately 1e-7; its visible structure should be interpreted using that
scale. Array axis 0 is horizontal, without an assigned anatomical orientation.

The plotting record reports Matplotlib 3.11.2 and visualization of existing
arrays.

## Reproduction resources

- [Synthetic procedure and numerical conventions](../../tests/synthetic_2d/README.md)
- [Independent NumPy checker](../../scripts/check_fourier_numpy.py)
- [Visualization script](../../scripts/visualize_synthetic.py)
- [Recorded local environment](../../environment/local-macos.md)

The historical execution and the proposed repository reproduction procedure
are distinct. A clean-checkout rerun of this exact procedure is not established
by the records in this directory.

## Historical provenance

- Original run label: `synthetic-2d-20261021-212148`.
- Independent-check directory: `numpy-check-20261023T043232860963Z`.
- Recorded comparison time: `2026-10-23T04:32:32.860963+00:00`.
- Plot directory: `figures-20261023T053046251432Z`.
- Documentation consolidated: `2026-10-23`.

The supplied start-time record is retained in `started-utc.txt`; the run-folder
label is not a substitute for that record. These dates describe the original
familiarization work, not the completion date of the full project.
