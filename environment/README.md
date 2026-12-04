# Environment

The workflow requires Python, NumPy, and a separate BART installation.
Matplotlib is optional for figures and the slice viewer.

## Python dependencies

From the repository root, with a virtual environment active, choose one:

```bash
# Reconstruction
python -m pip --require-virtualenv install -r environment/requirements-core.txt

# Reconstruction and visualization
python -m pip --require-virtualenv install -r environment/requirements-visualization.txt
```

The visualization requirements include the core dependencies. These files
pin direct packages; they are not complete environment locks.

## Environment records

| File | Content |
| --- | --- |
| [local-macos.md](local-macos.md) | Recorded hardware and software versions. |
| [bart-installation.md](bart-installation.md) | Local BART installation and activation. |
| [bart-build.txt](bart-build.txt) | BART version and build features. |
| [python-requirements-verification.txt](python-requirements-verification.txt) | Verification environment package snapshot. |
| [python-requirements-visualization.txt](python-requirements-visualization.txt) | Visualization environment package snapshot. |

See the [workflow guide](../docs/tutorials/automated-cartesian-workflow.md)
for execution instructions and the
[validation results](../results/environment-validation/environment-validation-results.md)
for the local and ARC checks.

The report's rendering environment is documented separately in
[report assets](../results/report_assets/README.md).