# Environment Validation Results

## 1. Evidence basis

This record consolidates Ricardo's reported use of the reconstruction
workflow with acquired BART inputs on his Mac and in one ARC Slurm job.
No laboratory files were inspected when preparing this record.

The evidence distinguishes owner-reported execution, configuration shown in
the shared ARC script, and records available in the repository. Requested
script options are not treated as independently verified effective settings
from a completed job.

## 2. Local acquired-data runs

Ricardo reports running the workflow on his Mac with laboratory inputs in
BART format. He also reports using it from a new, separate local Python
environment at:

```text
/Users/ricardoaguilar/bart-learning/bart-clean-simple-01
```

This environment was separate from the original Python development
environment. It reused the existing BART executable:

```text
/Users/ricardoaguilar/software/bart-1.0.00/bart
```

This was not a fresh operating-system installation or a new BART build.
The local acquired-data executions are owner-reported; their execution logs,
numeric exit codes, resource measurements, and paired-output comparisons
are not included in this repository record.

## 3. ARC Slurm run

Ricardo reports preparing the environment, transferring the code and input,
submitting a Slurm job, and successfully running the workflow without
graphical windows.

The shared script specified the working directory
`/home/ricardo.aguilartrejo/bart-arc-test` and the following paths relative
to it:

| Component | Configuration shown in the script |
| --- | --- |
| Workflow | `repository/src/bart_workflow.py` |
| Python interpreter | `.venv/bin/python` |
| Requested modules | `python/3.12.5` and `bart/1.0.00` |
| Input base path | `inputs/KSpace_CS_3_R8_Pass1/kspace_pass9_cc8` |
| Output directory | `results/pass9-cs-01` |

The reconstruction options below describe the shared script, rather than
settings recovered from execution logs.

| Component | Configuration shown in the script |
| --- | --- |
| Dimensionality | 3D |
| Compressed-sensing reconstruction | Enabled |
| Sampling information | `--sampling-source bart-pattern` |
| Sensitivities | `--sensitivity-source ecalib` |
| Calibration region | `128:16:16` |
| Calibration kernel | `6:6:6` |
| Calibration threshold | `0.001` |
| Calibration crop | `0.8` |
| ESPIRiT map sets | `1` |
| Requested PICS algorithm | FISTA |
| Wavelet | `dau2` |
| Regularization weight | `0.01` |
| Iterations | `100` |
| Step | `0.95` |
| Random-shift disabling | Enabled |
| Data scaling | `1.0` |
| Figures during the job | Not requested |

No Slurm job identifier, execution log, numeric exit code, elapsed time,
measured memory use, effective ARC software version, or run-specific Git
revision is recorded here. A proposed reduction of requested memory from
`16G` to `8G` does not establish the final request or actual consumption.

## 4. Download and local visual review

Ricardo reports downloading `reconstruction.hdr` and `reconstruction.cfl`
from the ARC transfer server to:

```text
/Users/ricardoaguilar/bart-learning/arc-results/pass9-cs-01
```

He then opened the reconstruction with the local
[`view_bart_slices.py`](../../src/view_bart_slices.py) viewer and confirmed
successful retrieval and visual review.

The viewer operates on an existing scalar BART reconstruction. Its usage
and input limits are documented in the
[automated workflow guide](../../docs/tutorials/automated-cartesian-workflow.md#optional-interactive-slice-viewer).

## 5. Interpretation and limitations

The reported local use and single ARC volume provide operational evidence
for those particular cases. They do not establish:

- Binary identity or numerical equivalence between Mac and ARC outputs.
- General compatibility with arbitrary acquired inputs.
- Processing of the full laboratory dataset or an automated batch workflow.
- Support for multiple ESPIRiT map sets, 2D CS, or non-Cartesian trajectories.
- Scientific or clinical acceptance of image quality.
- Measured execution-time savings or memory consumption.
- Agreement with a fully sampled ground truth for the undersampled
  acquisitions; no such reference was established for these checks.

The local visual review is an owner-reported inspection, not a quantitative
image-quality assessment. The reported runs do not expand the workflow's
implemented reconstruction routes.

## 6. Relationship to the project evidence

The [project requirements](../../tasks/prd-bart-reconstruction-workflow.md)
and [task records](../../tasks/tasks-bart-reconstruction-workflow.md)
distinguish these operational checks from the synthetic reconstruction,
route-comparison, and operator-intervention evidence in Blocks 7–9.

Without the acquired-data job records, this report does not independently
verify effective settings, per-stage outcomes, output checks, or the
run-record behavior required by FR-30 and FR-32. Those limitations remain
part of the documented scope of the Block 10 closure.

The acquired-data reports complement the synthetic evidence; they do not
replace it.