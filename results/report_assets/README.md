# Report Figures and Tables

This package generates two figures and four tabular datasets from recorded
project results. It includes the source transcriptions, rendering code,
generated outputs, and provenance records.

The generator reads the CSV files in `data/`. It does not read the workbook
or current project documents at runtime, execute BART, or repeat the
reconstruction and intervention experiments.

## Regeneration

From the repository root, use Python 3.10 or later:

```bash
python3 -m venv .venv-report
.venv-report/bin/python -m pip install "matplotlib==3.10.8"
.venv-report/bin/python results/report_assets/generate_report_assets.py
```

The recorded generation environment used Python 3.12.14, Matplotlib 3.10.8,
and Times New Roman. These are figure-generation details, separate from the
environments used for the BART experiments.

The script resolves input and output paths relative to its own location.
It uses Times New Roman when available, otherwise DejaVu Serif. No proprietary
font is distributed.

Each execution replaces the generated figures, tables, and
`generation_metadata.json`. The metadata records the rendering environment
and selected font for that execution. Differences in Python, fonts, and
rendering metadata can prevent byte-identical outputs across machines.

### Generated files

- `figures/figure1_runtime_workflow.png` and `.pdf`.
- `figures/figure2_operator_actions.png` and `.pdf`.
- `tables/workloads.csv` and `.md`.
- `tables/verification.csv` and `.md`.
- `tables/action_breakdown.csv` and `.md`.
- `tables/intervention_results.csv` and `.md`.
- `generation_metadata.json`.

PNG figures use 300 dpi. PDF figures retain vector geometry and embedded
text.

## Sources and provenance

Repository: https://github.com/rictr161/ensf620-bart-workflow

Original source revision:
`7b8e8d632cfe458ac9bd9b8790a59474fed82a55`

[source_hashes.json](source_hashes.json) identifies the source files and
their SHA-256 hashes at that revision. It records historical provenance,
rather than validating the current working tree. Later moves and
documentation edits do not change the original source snapshot.

Historical paths in the CSV `source` fields and generation metadata refer
to that same snapshot. The following documents have since moved:

| Original path | Current location |
| --- | --- |
| `docs/operator-intervention-results.md` | [Intervention report](../operator-intervention/operator-intervention-results.md) |
| `docs/operator-intervention-results.xlsx` | [Calculation workbook](../operator-intervention/operator-intervention-results.xlsx) |
| `docs/environment-validation-results.md` | [Environment validation report](../environment-validation/environment-validation-results.md) |

Other sources include the
[intervention protocol](../../docs/operator-intervention-protocol.md),
[checklist](../../docs/operator-intervention-checklist.md),
[automation behavior record](../../docs/python-automation-behavior.md),
[project tasks](../../tasks/tasks-bart-reconstruction-workflow.md),
[workflow implementation](../../src/bart_workflow.py), and
[automated workflow guide](../../docs/tutorials/automated-cartesian-workflow.md).

The source revision identifies the evidence used to assemble this package;
it is distinct from the final repository revision submitted for grading.

## Data and transformations

| Input | Source and transformation |
| --- | --- |
| `data/workloads.csv` | Dimensions, channels, inputs, and operations transcribed from the approved protocol, Section 2. No numerical transformation. |
| `data/verification.csv` | Historical `cmp` results and reference L2 values from the behavior record and task evidence. A blank L2 value means not evaluated, not zero. |
| `data/action_breakdown.csv` | Action counts from the intervention report, Section 4. The generator calculates column totals. |
| `data/intervention_counts.csv` | Counts from workbook `Results!A7:E10`, traceable to the `Actions` ledger. The generator calculates differences, percentage reductions, and totals. |

All transformations and rendering are implemented in
[generate_report_assets.py](generate_report_assets.py). Updates to the
underlying results require a reviewed update of the corresponding CSV
transcriptions before regeneration.

For manual count M and automated count A:

```text
Absolute reduction   = M - A
Percentage reduction = 100 × (M - A) / M
```

The aggregate uses 26 manual and 12 automated actions:
`100 × (26 − 12) / 26 = 53.84615…%`, displayed as **53.85%**.
It is calculated from totals, not the mean of the case percentages.

The operational study included four pairs, one operator, and one manual and
one automated execution per case, in manual-first order. Of 38 counted
actions, 28 were documented and 10 were confirmed subsequently by Ricardo.
No repeated-trial uncertainty estimate is available.

Learning, development, one-time setup, prior phantom generation, and
study-ledger annotation were excluded. No failures, corrections, or recovery
actions were reported during the measurement runs. Action reductions do
not measure time savings, cognitive effort, or image quality.

## Figure captions

**Figure 1. Conditional reconstruction workflow.** One configured entry
coordinates the supported fully sampled single-channel Cartesian FFT routes
and the Cartesian 3D CS route. Masks and sensitivities may be supplied or
generated; ESPIRiT calibration uses one map set. Source: workflow
implementation and automated guide at the source revision above.
Rendering: `generate_report_assets.py`. This conceptual diagram has no
measured units, experimental repetitions, or uncertainty interval.
Optional figures and failure branches are omitted for clarity.
Reconstruction parameters remain user-selected.

**Figure 2. Operator actions in four paired synthetic workloads.** Counts
decreased from 5 to 3 in each original case and from 11 to 3 in the extended
multichannel case under the approved protocol. Source: workbook
`Results!A7:E10` and `Actions`, transcribed to
`data/intervention_counts.csv`; calculation and rendering:
`generate_report_assets.py`. Unit: counted human action. There was one pair
per case and one operator, with manual execution first. The axis begins at
zero; direct labels and different fills and hatching distinguish the routes.
Error bars are omitted because repeated-trial uncertainty was not estimated.
Ten actions were confirmed retrospectively. The exclusions listed above
apply; the reductions do not quantify elapsed time or general user effort.

## Table captions

**Workload table.** The four synthetic workloads define the scope of the
operational comparison. Source: approved protocol, Section 2, transcribed
to `data/workloads.csv`; table generation: `generate_report_assets.py`.
Dimensions are array sample counts, and channels refer to input coils.
One pair was measured per workload. These are case settings, not estimates
with sampling uncertainty. Acquired laboratory data are excluded.

**Verification table.** Reported binary identity between matched `.cfl`
outputs and reconstruction-to-reference L2 differences address separate
questions. Source: behavior record Sections 11, 12, and 14 and Task 7.8,
transcribed to `data/verification.csv`; table generation:
`generate_report_assets.py`. L2 values are dimensionless and use complete
complex arrays without preprocessing. Reported `cmp` code 0 indicates
binary identity of the named files. One recorded comparison per displayed
historical pair is summarized, without repeated-trial uncertainty or a
quality threshold. The extended case has no established compatible scalar
reference. These comparisons are separate from the intervention runs.

**Action breakdown table.** Additional pattern, calibration, checking, and
review stages account for the larger prescribed manual count in the
extended case. Source: intervention report Section 4 and the approved
checklist, transcribed to `data/action_breakdown.csv`; table generation:
`generate_report_assets.py`. Unit: one submitted operation or check block,
or one prescribed review. Counts describe one execution of each route;
the automated column applies separately to every case. No repeated-trial
uncertainty was estimated. Software-only operations and the study's
setup and development exclusions add no counted human actions.

**Intervention results table.** Reductions describe the four observed
pairs under the approved counting rules. Source: workbook `Results` and
`Actions`, transcribed to `data/intervention_counts.csv`; calculations:
`generate_report_assets.py`. Units: human actions and percentage reduction.
There was one pair per case and one operator, without repeated-trial
uncertainty estimation. The aggregate percentage uses total counts.
The exclusions and retrospective confirmations stated above apply.
These results are not estimates of time savings or general causal effects.