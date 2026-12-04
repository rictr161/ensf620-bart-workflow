# Repository instructions

## Context and authority

Read the [README](../README.md), [data contract](../docs/DATA_CONTRACT.md),
[decision register](../docs/DATA_CONTRACT_DECISIONS.md), and
[handoff](../docs/copilot-handoff.md) before proposing changes.

Use the [PRD](../tasks/prd-bart-reconstruction-workflow.md),
[task record](../tasks/tasks-bart-reconstruction-workflow.md),
[workflow guide](../docs/tutorials/automated-cartesian-workflow.md), and
[input inventory](../docs/input-inventory.md) for the affected work.
Requirements and historical plans do not establish implementation or execution;
consult the source and the corresponding evidence records.

ENSF620-BART-DC v0.3.0 is the accepted AI access/action policy and takes
precedence over this supporting guidance on those subjects. It does not define
reconstruction settings or evaluation criteria. Reading documentation does not
authorize implementation, commands, or access to other material.

## Implemented scope

Python coordinates existing BART operations through a non-interactive CLI and
reusable interface. Optional figures are saved without a display; the
interactive slice viewer is a separate utility.

- Fully sampled Cartesian 2D/3D: single-channel inverse FFT.
- Cartesian 3D CS: supplied or explicitly estimated sampling information and
  sensitivity maps, multiple channels, and one ESPIRiT map set.

Cartesian 2D CS, multiple map sets, non-Cartesian and general 4D reconstruction,
scanner extraction, `.h5` conversion, changes to BART algorithms, automatic
parameter optimization, and general HPC/batch deployment are outside scope.
Do not expand that scope during unrelated maintenance.

## Review and execution

Work within the authorized task and identify affected files. Prepare small,
reviewable changes. Ricardo controls scientific decisions, reviews changes,
and performs reconstruction and Git operations. Assistant execution requires
task-specific authorization under the contract; a documentation request does
not authorize running project code, tests, installations, or Git operations.
Do not enable automatic command approval.

Do not assume that the current session has Ricardo's local environment,
dependencies, or input files. Report unavailable evidence without searching
private or unrelated locations.

## Evidence and scientific checks

Keep synthetic-reference comparisons, manual–automated output comparisons,
and operator-intervention measurements distinct. Preserve reported failures,
missing statuses, and owner-confirmed evidence. Never invent results or change
tolerances to obtain acceptance. Apply the recorded comparison and counting
protocols; agree new criteria before their measurements.

Use matched inputs, effective settings, and requested outputs for route
comparisons. Maintain comparable resource conditions when evaluating operational
effects, and exclude learning and development from intervention counts.
Do not invent acquisition metadata or scientific parameters. Explicitly
requested `pattern` and `ecalib` stages are supported runtime operations.

Keep the NumPy inverse independent of BART execution.
`scripts/check_fourier_numpy.py` is restricted to its 64 × 64 single-channel
fixture; this restriction does not describe the workflow's generic reader.
`visualize_synthetic.py` imports its reader, and both scripts use the current
working directory for input data. Preserve those interfaces unless a refactor
is authorized.

## Data boundaries and disclosure

Use reviewed project material and explicitly cleared synthetic/public inputs.
Laboratory data and derivatives, DICOM, extraction code, credentials, private
storage, and HPC access remain outside assistant access under the contract.
Do not scan the home directory or adjacent workspaces. Instructions and
`.gitignore` do not establish technical isolation.

Write repository documentation, comments, reports, and commit messages in
English; explain the work to Ricardo in Spanish. Record material AI assistance,
corrections, and actual checks in [AI_USE.md](../AI_USE.md). Distinguish static
review and proposed checks from executed verification.
