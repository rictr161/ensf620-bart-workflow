# Synthetic Checks and Visualization

These scripts support the documented synthetic exercises. They require
NumPy; visualization also requires Matplotlib. Dependency information is
available in [environment](../environment/README.md).

## Available scripts

| Script | Purpose | Supported inputs |
| --- | --- | --- |
| [check_preparation_pair.py](check_preparation_pair.py) | Check dimensions, file size, and finite values in one BART pair. | Single-channel 64 × 64; pair name `reference` or `kspace`. |
| [check_preparation_pair_3d.py](check_preparation_pair_3d.py) | Check dimensions, file size, and finite values in one BART volume. | Single-channel 64 × 64 × 64; pair name `reference`, `kspace`, `kspace_full`, or `reconstruction`. |
| [check_fourier_numpy.py](check_fourier_numpy.py) | Compute an independent centered, unitary NumPy inverse and compare complex arrays. | Single-channel 64 × 64 pairs named `reference`, `kspace`, and `reconstruction`. |
| [visualize_synthetic.py](visualize_synthetic.py) | Save five figures showing the reference, k-space, BART result, NumPy result, and complex residual. | The same 2D pairs plus a NumPy-check output directory. |

The BART readers require trailing singleton dimensions. These fixed sizes
belong to the synthetic checkers; they are not a general size restriction
of the [automated workflow](../docs/tutorials/automated-cartesian-workflow.md).

## Preparation checks

From the repository root, provide the directory containing the `.hdr` and
`.cfl` files, followed by the pair name without an extension:

```bash
python scripts/check_preparation_pair.py /path/to/2d-generation kspace

python scripts/check_preparation_pair_3d.py /path/to/3d-run reconstruction
```

These checks validate file structure and finite values. They do not assess
reconstruction quality.

## Independent 2D comparison and figures

Run the Fourier checker from the directory containing the three BART pairs
named `reference`, `kspace`, and `reconstruction`:

```bash
python /absolute/path/to/repository/scripts/check_fourier_numpy.py
```

It creates a new `numpy-check-*` directory containing
`reconstruction_numpy.npy` and `comparison.txt`. The report includes complex
relative L2 errors without applying a numerical acceptance threshold.

From the same working directory, pass the generated check-directory path
to the visualization script:

```bash
python /absolute/path/to/repository/scripts/visualize_synthetic.py /path/to/numpy-check-directory
```

The visualization script creates a `figures-*` subdirectory inside the
selected check directory, containing five PNGs and `plot-info.txt`.
It saves figures without opening an interactive window.

## Related documentation

- [Recorded 2D familiarization results](../results/familiarization-2d-20261023/README.md)
- [Manual reconstruction tutorials](../docs/tutorials/)
- [Automated reconstruction guide](../docs/tutorials/automated-cartesian-workflow.md)