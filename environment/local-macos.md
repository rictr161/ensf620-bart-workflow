# Local macOS Environment

Recorded on 2026-10-23. Hardware was reported by Ricardo; software versions
come from terminal outputs and verification records.

| Component | Recorded value |
| --- | --- |
| Computer | MacBook Pro |
| Processor | Apple M5 |
| Installed memory | 24 GB |
| macOS | 26.7.1, build 25G241 |
| Architecture | arm64 |
| Python | 3.13.17 |
| NumPy | 2.5.4 |
| Matplotlib | 3.11.2 |
| BART | v1.0.00 |
| BART short revision | `37f3c5f`, shown in the terminal prompt |
| GCC | 16.2.0 |
| GNU Make | 4.4.1 |
| FFTW | 3.3.11 |
| OpenBLAS | 0.3.34 |
| libpng | 1.6.59 |
| flock | 0.4.0 |
| Homebrew | 7.0.10 |
| Git | 2.54.0 (Apple Git-157) |

Python environment: `~/bart-learning/.venv`.

## Supporting records

- [BART build features](bart-build.txt)
- [Verification package snapshot](python-requirements-verification.txt)
- [Visualization package snapshot](python-requirements-visualization.txt)

BART reports FFTW thread support enabled and OpenMP disabled. Actual thread
use and peak memory were not measured in this exercise.

Later local-environment and ARC checks are documented in the
[environment validation results](../results/environment-validation/environment-validation-results.md).
They do not update the dated versions listed above.