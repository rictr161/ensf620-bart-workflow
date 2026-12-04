# Project Context

This document summarizes the project's motivation, development approach, and
delivered evaluation. The original proposal and instructor feedback are
identified in [Sources and evidence basis](sources.md). This summary does not
amend the submitted proposal or record additional instructor approval.

## Purpose and scope

The project simplifies the manual coordination of BART reconstruction:
supplying inputs and settings, invoking commands, checking outputs, and
retaining execution records. Its contribution is a non-interactive Python
workflow around existing BART procedures. Scientific parameters remain
operator-selected; automatic parameter optimization is outside the scope.

The implementation covers fully sampled, single-channel Cartesian 2D and 3D
FFT reconstruction, and Cartesian 3D compressed sensing with supplied or
estimated sampling information and sensitivity maps. The CS route supports
multiple channels and one ESPIRiT map set. See the
[workflow guide](tutorials/automated-cartesian-workflow.md) for input
requirements, commands, and limitations.

## Development approach

Development progressed through manual synthetic 2D, 3D, and 3D CS procedures
before implementing their automated counterparts. Sampling-pattern estimation
and multichannel ESPIRiT calibration were added after bounded manual checks.
BART-generated phantoms provided inputs with known preparation histories
without requiring laboratory acquisitions in the shared development workspace.

The [PRD](../tasks/prd-bart-reconstruction-workflow.md) and
[task record](../tasks/tasks-bart-reconstruction-workflow.md) organized the
work into reviewed stages. Copilot proposed and implemented changes; ChatGPT
assisted review and refinement; Ricardo approved decisions, executed the
procedures, and reviewed their outputs. [AI_USE.md](../AI_USE.md) records
material assistance and human verification.

## Original plan and delivered evaluation

The original proposal and feedback prioritized a verified 3D Cartesian
manual–automated pair, capped the main evaluation at three proposal datasets,
and proposed three repeated runs per mode and dataset. Operator intervention
was the primary outcome; runtime and memory were secondary planned outcomes.

The later approved intervention protocol measured four synthetic cases:
Cartesian 2D, Cartesian 3D, original single-channel 3D CS, and multichannel
3D CS with `pattern` and `ecalib`. There was one manual–automated pair per
case. These are reconstruction cases, not a count of acquired laboratory
datasets. The study did not implement the planned three-repetition design or
report comparative runtime and memory measurements.

The evidence is separated by question:

- [Independent Fourier check](../results/familiarization-2d-20261023/README.md):
  BART and NumPy reconstruction of the same synthetic 2D k-space.
- [Reference and route comparisons](python-automation-behavior.md):
  similarity to synthetic references and manual–automated output identity
  are distinct evaluations. No scientific quality threshold was established.
- [Operator-intervention study](../results/operator-intervention/operator-intervention-results.md):
  descriptive action counts under a fixed protocol, without repeated-trial
  uncertainty estimates or measurements of time savings.
- [Environment validation](../results/environment-validation/environment-validation-results.md):
  owner-reported acquired-data use, a separate local Python environment using
  the existing BART installation, and one ARC Slurm reconstruction followed
  by local visual review. This does not establish complete clean-checkout
  reproduction, Mac–ARC numerical equivalence, or general HPC deployment.

## Data availability

Laboratory inputs and restricted derivatives remain outside the repository.
The [input inventory](input-inventory.md) records reported availability and
provenance limits. The [data contract](DATA_CONTRACT.md) and
[decision register](DATA_CONTRACT_DECISIONS.md) define AI access and action
boundaries; this context document does not grant additional permissions.
