# BART Installation — macOS

The local installation uses BART v1.0.00 from the
[BART source repository](https://codeberg.org/mrirecon/bart).

Installation directory: `~/software/bart-1.0.00`.

## Build record

Homebrew dependencies: GCC, GNU Make, FFTW, OpenBLAS, libpng, and flock.
Their recorded versions are listed in [local-macos.md](local-macos.md).

The installation notes specify GCC/G++ 16 and a `Makefile.local` with
`MACPORTS=0`, `OPENBLAS=1`, `CUDA=0`, and `OMP=0`, using the Homebrew
FFTW, OpenBLAS, and libpng paths.

The recorded build command, run inside the BART source directory, was:

```bash
gmake -j4 > build.log 2>&1
```

Successful version checks were reported. The available version and build
features are preserved in [bart-build.txt](bart-build.txt).

The complete `Makefile.local` and build log are not archived here.
This document records the existing installation; it is not a complete
reproducible build procedure.

## Use the installation

For the current terminal session:

```bash
export BART_TOOLBOX_PATH="$HOME/software/bart-1.0.00"
export PATH="$BART_TOOLBOX_PATH:$PATH"

command -v bart
bart version -V
```

The reconstruction workflow also accepts the executable's full path through
`--bart-executable`.

Python dependencies are documented in the [environment README](README.md).