# Synthetic 2D Fourier comparison

Compare BART and an independent NumPy inverse Fourier reconstruction using
a fully sampled, single-channel, 64 × 64 synthetic image. All remaining
BART dimensions must be one.

## Requirements

BART must be available as `bart` on `PATH`. Activate a Python environment
with NumPy; Matplotlib is needed only for the figures.

See [environment documentation](../../environment/README.md).

## Run the check

From the repository root, create a new working directory under your home
directory:

```bash
CHECK_REPO="$PWD"
CHECK_RUN="$(mktemp -d "$HOME/bart-fourier-check.XXXXXX")" &&
cd "$CHECK_RUN"
```

After that succeeds, generate the reference, reconstruct it, and run the
independent comparison. The commands stop at the first failure:

```bash
date -u "+%Y-%m-%dT%H:%M:%SZ" > started-utc.txt &&
bart version -V > bart-build.txt &&
bart phantom -x 64 reference &&
bart fft -u 3 reference kspace &&
bart fft -i -u 3 kspace reconstruction &&
bart nrmse -S reference reconstruction > nrmse.txt &&
python "$CHECK_REPO/scripts/check_fourier_numpy.py"
```

Bitmask `3` selects array axes 0 and 1. The transforms are centered and
unitary.

The [NumPy checker](../../scripts/check_fourier_numpy.py) reads
`reference`, `kspace`, and `reconstruction` from the current directory.
It checks dimensions, binary sizes, and finite values. Stored `complex64`
arrays are read in Fortran order and converted to `complex128`.

Its inverse uses NumPy `ifft2` with `norm="ortho"` and centered shifts on
axes 0 and 1. It reports full-complex relative L2 errors for:

- BART versus reference.
- NumPy versus reference.
- BART versus NumPy.

The second named array supplies the denominator norm. No fitted scaling,
phase correction, or numerical acceptance threshold is applied.

The checker prints the new `numpy-check-...` directory containing
`comparison.txt` and `reconstruction_numpy.npy`.

## Optional figures

Remain in the same working directory. Replace `NUMPY_CHECK_DIRECTORY`
with the directory printed by the checker:

```bash
python "$CHECK_REPO/scripts/visualize_synthetic.py" "NUMPY_CHECK_DIRECTORY"
```

The script saves five PNG figures and `plot-info.txt` in a new
`figures-...` subdirectory within that check directory. It displays the
reference, k-space, both reconstructions, and the NumPy–reference residual
without opening a graphical window.

## Evidence and limits

The [recorded results](../../results/familiarization-2d-20261023/README.md)
come from the original local exercise, which predates the repository.
A clean-checkout rerun of this exact procedure is not documented.

This check covers the specified synthetic fixture. It does not establish
correct orientation or reconstruction quality for acquired data.