# Reconstruction source code

Python tools for running the reviewed Cartesian BART reconstruction routes
and inspecting their outputs.

## Modules

| File | Purpose |
|---|---|
| [`bart_workflow.py`](bart_workflow.py) | Reconstruction workflow, reusable Python interface, and command-line entry point. |
| [`view_bart_slices.py`](view_bart_slices.py) | Interactive magnitude viewer for a reconstructed 2D image or 3D volume. |

## Supported reconstruction routes

- Fully sampled Cartesian 2D and 3D: inverse FFT, single channel.
- Cartesian 3D compressed sensing: single-channel or multichannel k-space,
  with a supplied sampling mask or a pattern estimated by BART.
- Sensitivities may be supplied or estimated with `ecalib`, using one
  ESPIRiT map set.

Inputs use BART `.hdr`/`.cfl` pairs. Pass their shared base path, such as
`/path/to/kspace`, rather than the containing directory or a filename with
an extension.

The workflow does not implement Cartesian 2D CS, multiple ESPIRiT map sets,
non-Cartesian reconstruction, or automatic reconstruction-parameter
optimization.

## Python interface

`bart_workflow.py` provides:

| Interface | Purpose |
|---|---|
| `ReconstructionConfig` | Holds input paths, reconstruction settings, and output options. |
| `run_reconstruction(config)` | Executes the configured workflow and returns a `ReconstructionResult`. |
| `ReconstructionResult` | Reports the exit code and available output and stage-record paths. |
| `read_bart_array(base_path)` | Reads a BART pair and checks dimensions, binary size, and finite values. |

Configuration paths use `pathlib.Path`; the BART executable is specified
as a string.

## Outputs and execution behavior

Each run requires a new output directory. Existing destinations are rejected.

The workflow saves the reconstruction, generated intermediate outputs,
command logs, and `stage-records.json`. These records associate effective
settings and executed commands with stage outcomes.

BART failures retain their exit codes. Failure to save a mandatory log
makes the workflow unsuccessful. Optional figure-generation failures are
recorded without invalidating an otherwise successful reconstruction.

The slice viewer runs separately and requires a graphical Matplotlib
backend. It displays magnitude images; it does not perform reconstruction
or assess image quality.

## Usage and supporting documentation

- [Setup and dependencies](../environment/README.md)
- [Workflow commands, parameters, outputs, and slice viewer](../docs/tutorials/automated-cartesian-workflow.md)
- [Detailed workflow behavior](../docs/python-automation-behavior.md)
- [Recorded results](../results/)
- [Task history and verification evidence](../tasks/tasks-bart-reconstruction-workflow.md)