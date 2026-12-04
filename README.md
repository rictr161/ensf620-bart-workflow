# ENSF 620 — Automated BART Reconstruction Workflow

**Author:** Ricardo Andrés Aguilar Trejo

This project asks whether a Python workflow can reduce the operator actions
needed to coordinate MRI reconstruction while preserving the outputs of the
corresponding manual BART procedures. It automates input checks, command
execution, intermediate validation, and run records. Reconstruction algorithms
come from BART; scientific parameters remain operator-selected.

**Start here:** [operator guide](docs/tutorials/automated-cartesian-workflow.md)
· [environment setup](environment/README.md)
· [results](#available-evidence)

## Supported scope

| Route | Current implementation |
|---|---|
| Fully sampled Cartesian 2D | Single-channel, unitary inverse FFT over axes 0 and 1. |
| Fully sampled Cartesian 3D | Single-channel, unitary inverse FFT over axes 0–2. |
| Cartesian 3D compressed sensing (CS) | Single or multiple channels; supplied or estimated sampling mask and sensitivity maps; BART `pics` with wavelet regularization. Exactly one ESPIRiT map set. |

For CS, `pattern` can estimate sampling support and `ecalib` can generate
sensitivity maps. These sources are selected independently. One invocation
handles one reconstruction without interactive prompts. Optional saved figures
and a separate local slice viewer support inspection.
The [task record](tasks/tasks-bart-reconstruction-workflow.md) documents
completion of Blocks 1–10 under the approved delivery scope.

## Setup

Install BART separately and activate a Python virtual environment. From the
repository root, install the core dependency and inspect the interface:

```bash
python -m pip install --require-virtualenv -r environment/requirements-core.txt
python src/bart_workflow.py --help
```

The recorded local environment used BART v1.0.00, Python 3.13.17, NumPy 2.5.4,
and Matplotlib 3.11.2. Matplotlib is required only for saved figures and the
viewer. See the [environment instructions](environment/README.md) for
dependencies, [local versions](environment/local-macos.md), and the
[BART installation record](environment/bart-installation.md).
The dependency files are direct version records, not complete environment locks.

## Input requirements

Inputs are prepared Cartesian BART **`.hdr`/`.cfl` pairs**. Pass the common
base path, without either extension: `/path/to/data/kspace` refers to
`/path/to/data/kspace.hdr` and `/path/to/data/kspace.cfl`.
It is not the containing directory.

- FFT routes require single-channel input with singleton non-spatial axes.
- CS uses axes 0–2 for space, axis 3 for channels, and axis 4 for one map set;
  later axes must be singleton. Masks and maps must match the input.
- The output directory must be new. The workflow creates it and refuses to
  overwrite or reuse an existing destination.

Spatial sizes are not fixed to the synthetic fixtures. Dimensions alone do
not establish acquisition orientation, Cartesian sampling, or full sampling;
the operator must establish those properties. Reconstruction does not require
a reference image.

## Run and review a reconstruction

The [operator guide](docs/tutorials/automated-cartesian-workflow.md#run-the-four-routes)
contains the four documented invocations: 2D FFT, 3D FFT, CS with supplied
inputs, and multichannel CS with `pattern` and `ecalib`. It explains settings,
paths, exit-code capture, and the optional viewer. Use those commands with
your input paths and an unused output directory. The synthetic profile
`manual-cartesian-3d-cs` is not an optimized configuration for an arbitrary
acquisition.

After execution, review the process exit code and these outputs:

| Output | What to review |
|---|---|
| `reconstruction.hdr` / `.cfl` | Reconstructed complex array and dimensions. |
| `stage-records.json` | Requested configuration, effective settings, commands, stage outcomes, and recorded runtime environment. |
| `bart-version.log`, `reconstruction.log` | BART version response and reconstruction result. |
| Generated CS inputs and logs | Sampling mask, sensitivities, eigenvalues, and logs when estimation/calibration is selected. |

Mandatory failures stop dependent stages and return nonzero. Structural
checks include dimensions, file size, and finite values; success does not
establish image quality. A figure-only failure is reported separately.
See [source notes](src/README.md) and the
[behavior and verification record](docs/python-automation-behavior.md).

## Available evidence

### Operator intervention

| Synthetic case | Manual actions | Automated actions | Reduction |
|---|---:|---:|---:|
| Cartesian 2D | 5 | 3 | 40.00% |
| Cartesian 3D | 5 | 3 | 40.00% |
| Cartesian 3D CS, supplied inputs | 5 | 3 | 40.00% |
| Cartesian 3D CS, multichannel with `pattern` and `ecalib` | 11 | 3 | 72.73% |
| **Total** | **26** | **12** | **53.85%** |

Source: [intervention report](results/operator-intervention/operator-intervention-results.md)
and [calculation workbook](results/operator-intervention/operator-intervention-results.xlsx).
One operator performed one manual–automated pair per case. The aggregate is
`100 × (26 − 12) / 26`. Counts depend on the prescribed action granularity;
28 counted actions are documented and 10 were subsequently confirmed by the
operator. These results do not measure time savings, cognitive effort, or
image quality, and have no repeated-trial uncertainty estimate.

### Reconstruction and environment checks

- **Manual–automated agreement:** historical reconstruction `.cfl` comparisons
  reported `cmp` code `0` for the three original synthetic routes. A separate
  multichannel case also reported matching sensitivities, eigenvalues, and
  reconstruction files. See the [comparison record](docs/python-automation-behavior.md).
- **Synthetic references:** full-complex relative L2 errors were
  `1.442448308e-07` for 2D, `1.729089800e-07` for 3D, and
  `2.473308708e-01` for the original 3D CS case. No acceptance threshold was
  applied. These [reference evaluations](docs/python-automation-behavior.md#12-automated-reference-evaluation-method-and-reported-results)
  are separate from route equivalence.
- **Independent Fourier check:** the initial 2D exercise compared BART with a
  NumPy inverse FFT. Its [reports and figures](results/familiarization-2d-20261023/README.md)
  preserve the method and numerical results.
- **Environment use:** Ricardo reported acquired-data reconstruction locally,
  use from a separate Python environment with the existing BART installation,
  and one ARC Slurm reconstruction followed by local visual review. The
  [validation record](results/environment-validation/environment-validation-results.md)
  identifies available evidence and missing execution details.

## Reproducing the work

| Purpose | Procedure and evidence |
|---|---|
| Prepare synthetic inputs and check reconstructions | Manual tutorials for [2D](docs/tutorials/manual-cartesian-2d.md), [3D](docs/tutorials/manual-cartesian-3d.md), and [3D CS](docs/tutorials/manual-cartesian-3d-cs.md); [automated invocation guide](docs/tutorials/automated-cartesian-workflow.md). |
| Review the independent 2D Fourier calculation | [Synthetic exercise](tests/synthetic_2d/README.md) and [supporting scripts](scripts/README.md). |
| Repeat the intervention measurement | [Approved protocol](docs/operator-intervention-protocol.md) and [recording checklist](docs/operator-intervention-checklist.md), using new run destinations. |
| Regenerate report figures and tables | [Report assets](results/report_assets/README.md): CSV inputs, calculation/rendering script, captions, and provenance. |

The report generator renders recorded results; it does not rerun reconstructions
or collect measurements. Synthetic BART arrays and most original run logs are
retained outside the repository; the records distinguish bundled evidence from
operator-reported results. Tutorial examples document procedures but are not
proof of a complete clean-checkout rerun.

## Limitations

Verification covers selected cases rather than exhaustive regression,
failure-injection, or cross-platform testing. The ARC pilot does not establish
Mac–ARC numerical equivalence or laboratory-wide batch support. Acquired
inputs have no fully sampled reference in this evaluation.

Automatic parameter optimization, Cartesian 2D CS, multiple ESPIRiT map sets,
non-Cartesian reconstruction, general 4D processing, and scanner-data conversion
are outside this implementation. Sampling estimation from nonzero k-space can
misclassify an acquired position whose values are zero across channels.

## Repository layout

| Location | Contents |
|---|---|
| `src/` | Reconstruction workflow and local slice viewer. |
| `scripts/` and `tests/` | Supporting checks, visualization utilities, and documented synthetic procedures. |
| `environment/` | Dependencies and recorded software/build information. |
| `docs/` | Tutorials, behavior, measurement methods, context, and data-governance records. |
| `results/` | Familiarization evidence, intervention results, environment validation, and report assets. |
| `tasks/` | Requirements and completed development/evidence record. |
| `.github/` and `AI_USE.md` | Collaboration guidance and material AI-assistance history. |

## Collaboration guidance and AI-use records

Copilot proposed and implemented reviewed changes; ChatGPT assisted review,
refinement, and supporting documentation. Ricardo selected scientific settings,
approved decisions, executed procedures, and reviewed outputs. Verification
included source review, structural checks, the independent NumPy calculation,
paired-output comparisons, and inspection of records and figures.

[AI_USE.md](AI_USE.md) retains activity-specific attribution. The
[Copilot instructions](.github/copilot-instructions.md),
[handoff](docs/copilot-handoff.md), [PRD](tasks/prd-bart-reconstruction-workflow.md),
and [task record](tasks/tasks-bart-reconstruction-workflow.md) remain for
maintenance and development provenance, separate from the operator guide.
The [data contract](docs/DATA_CONTRACT.md) and
[decision register](docs/DATA_CONTRACT_DECISIONS.md) define AI access and action
boundaries.

## Data availability and licensing

Laboratory acquisitions, restricted derivatives and extraction code,
credentials, and private access details are excluded from the repository.
The [input inventory](docs/input-inventory.md) records reported access and
provenance; access does not imply permission to redistribute data.
A project licence has not been selected.