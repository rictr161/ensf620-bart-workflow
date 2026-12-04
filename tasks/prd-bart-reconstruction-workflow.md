# Product Requirements Document: BART Reconstruction Workflow

**Status:** Requirements record for the completed delivery under the revised scope.

**Project:** ENSF 620 BART Workflow.

**Planning provenance:** `ad532fc` on `planning/ai-dev-tasks` was the checkpoint supplied for the original requirements process. It is a historical checkpoint, not the current repository revision.

**Primary audience:** Developers and reviewers who need to understand the requirements, their implementation, and the recorded evaluation.

The [task record](tasks-bart-reconstruction-workflow.md) documents completion of
Blocks 1–10 under the revised delivery scope. Completion does not imply general
scientific validation, exhaustive test coverage, or implementation of excluded
capabilities. The evidence and its limits remain linked separately below.

## 1. Introduction and Overview

This project aims to make BART-based image reconstruction easier to understand, reproduce, execute, and compare.

Development organized existing BART procedures for:

1. Cartesian 2D reconstruction.
2. Cartesian 3D reconstruction.
3. Cartesian 3D reconstruction with compressed sensing.

The development sequence is intentional:

1. Establish and review human-readable manual tutorials.
2. Execute the procedures manually using reproducible synthetic cases.
3. Develop Python automation that performs the same reviewed procedures.
4. Compare the manual and automated routes using the same prepared synthetic inputs, equivalent effective configurations, and equivalent requested outputs.

The first practical deliverable was a manual tutorial for Cartesian 2D reconstruction. It documents the complete synthetic workflow, from creation of a known phantom through k-space generation, BART reconstruction, visual comparison, and preliminary quantitative comparison against the original reference.

The Python workflow receives compatible BART `.cfl/.hdr` inputs. Phantom generation belongs to preparation of development and evaluation examples; it is not part of the reconstruction function's required input workflow.

The reconstruction workflow uses a terminal entry point backed by reusable Python functions. A complete reconstruction runs without windows, dialogs, or interactive questions, with required configuration supplied before execution. The separate local slice viewer inspects existing outputs; it is not part of the non-interactive reconstruction entry.

Access and authority for AI-assisted operations are governed by the accepted [Data Contract v0.3.0](../docs/DATA_CONTRACT.md). This PRD references that contract as an authority boundary and does not redefine or extend it.

## 2. Goals

### 2.1 Initial development goals

- Document reviewed BART procedures in a form that a developer or operator can follow step by step.
- Provide a reproducible synthetic 2D example before developing reconstruction automation.
- Preserve a known reference image or volume for each synthetic reconstruction case.
- Generate corresponding k-space from the known synthetic reference.
- Explain the purpose, parameters, inputs, outputs, and checks for each manual step.
- Record the commands, configurations, outputs, and observed results of manual execution.
- Develop Python automation that performs the reviewed manual procedures under equivalent conditions.
- Support automation for all three agreed reconstruction cases:
  - Fully sampled Cartesian 2D without CS.
  - Fully sampled Cartesian 3D without CS.
  - Cartesian 3D with compressed sensing.
- Keep reconstruction inputs unchanged and organize outputs in separate run directories.
- Associate each result with the settings used to produce it.
- Compare manual and automated reconstruction results using the same prepared synthetic inputs, equivalent effective configurations, and equivalent requested outputs.
- Keep reconstruction quality, route equivalence, and operator intervention as separate evaluation questions.

### 2.2 Broader workflow goals

- Extend the documented workflow from Cartesian 2D to Cartesian 3D.
- Document a Cartesian 3D compressed-sensing procedure that includes controlled undersampling.
- Reduce repetitive manual parameter entry only where information can genuinely be read or checked from supported inputs.
- Keep decisions that require domain knowledge or explicit configuration distinct from information available in input files.
- Support optional non-interactive figure generation that saves files for later inspection.
- Establish evidence that allows later review of what was executed and under which settings.
- Organize the implementation within the repository's general areas:
  - `src/` for Python source code.
  - `tests/` for tests.
  - `scripts/` for supporting scripts.
  - `environment/` for environment and dependency documentation.

## 3. User Stories

### 3.1 Manual procedure user

- As a developer, I want to follow a complete 2D tutorial from phantom creation to reconstruction so that I can understand every stage of the BART workflow.
- As an operator, I want each command and parameter explained so that I can execute the procedure without relying on undocumented assumptions.
- As a reviewer, I want input and output files identified at every stage so that I can inspect the generated evidence.
- As a developer, I want to regenerate the same synthetic case so that its preparation is reproducible, while using the same prepared inputs for each manual–automated comparison.

### 3.2 Reconstruction workflow user

- As a user, I want the reconstruction workflow to accept compatible BART `.cfl/.hdr` inputs so that reconstruction can be separated from scanner-specific extraction.
- As a user, I want the workflow to support fully sampled Cartesian 2D, fully sampled Cartesian 3D, and Cartesian 3D compressed-sensing procedures.
- As a user, I want to run the workflow from a terminal without a graphical interface.
- As a user, I want to provide all required configuration before execution so that the run does not require interactive questions.
- As a user, I want source inputs preserved so that a reconstruction run does not alter the original case.
- As a user, I want outputs separated by run so that results from different settings can be compared without ambiguity.
- As a user, I want each result linked to the settings used for its run so that I can understand and reproduce the output.
- As a user, I want optional figures saved as files so that they can be inspected later without interactive visualization.

### 3.3 Evaluation user

- As a reviewer, I want to compare a reconstruction with its known synthetic reference so that the observed reconstruction difference can be documented.
- As a reviewer, I want to compare manual and automated results produced from equivalent conditions so that automation can be assessed independently of reference-image accuracy.
- As a reviewer, I want operator intervention recorded for both routes so that operational effort can be compared separately from image quality.
- As a reviewer, I want the initial evidence clearly identified as exploratory or case-specific so that it is not presented as general validation.

## 4. Functional Requirements

### 4.1 Manual tutorials

**FR-1.** The project must provide a human-readable manual tutorial for Cartesian 2D reconstruction as the first practical deliverable.

**FR-2.** The 2D tutorial must distinguish synthetic-case preparation from reconstruction.

**FR-3.** The synthetic-case preparation section must include reproducible creation of a known phantom.

**FR-4.** The tutorial must preserve the original reference image used for the synthetic case.

**FR-5.** The synthetic-case preparation section must generate k-space corresponding to the reference image.

**FR-6.** The reconstruction section must reconstruct the synthetic case using BART.

**FR-7.** The tutorial must identify the input and output files for each stage.

**FR-8.** The tutorial must explain the purpose of each command and the relevant parameters used by that command.

**FR-9.** The tutorial must include checks that allow the operator to determine whether each stage produced the expected files and data needed by the next stage.

**FR-10.** The tutorial must include a visual comparison between the reconstructed result and the original reference.

**FR-11.** The tutorial must include a preliminary quantitative comparison between the reconstructed result and the original reference.

**FR-12.** The tutorial must provide a way to record commands, configuration values, observed outputs, checks, figures, and comparison results.

**FR-13.** The metric and its calculation procedure must be selected and reviewed before the quantitative comparison is performed. The preliminary comparison may record observed differences without an acceptance tolerance or pass/fail classification. If a formal acceptance test is defined later, its metric, calculation procedure, tolerances, and decision criteria must be agreed before that test is executed.

**FR-14.** The project must later provide corresponding tutorials for Cartesian 3D and Cartesian 3D with compressed sensing.

**FR-15.** The compressed-sensing tutorial must include controlled undersampling and must not assume that reconstruction error is negligible.

### 4.2 Synthetic development and evaluation cases

**FR-16.** Development and evaluation cases must retain a known reference image or volume.

**FR-17.** Each case must document how its corresponding k-space was generated.

**FR-18.** Each case must document the dimensions, sampling configuration, and other characteristics needed to reproduce the example once those characteristics have been agreed.

**FR-19.** Each manual–automated comparison must use the same prepared synthetic inputs, equivalent effective configurations, and equivalent requested outputs. This comparison requirement is distinct from checking whether the synthetic case can be regenerated from its documented preparation procedure.

**FR-20.** The project must distinguish facts available from supported input files from reconstruction decisions that require explicit configuration.

**FR-21.** Array dimensions alone must not be treated as proof of acquisition semantics, sampling history, or suitable reconstruction parameters.

### 4.3 Python automation

**FR-22.** After the manual procedures for the agreed reconstruction cases are established, reviewed, and executed, the project must provide Python automation for those same procedures.

**FR-23.** The automation must provide a terminal-based entry point for running a reconstruction procedure.

**FR-24.** The automation must provide configurable reconstruction settings without assuming that optimal settings can be inferred automatically.

The Python workflow must expose sampling and reconstruction settings through
clearly named parameters. Users must be able to provide explicit values, with
documented defaults available for omitted parameters where appropriate. Each
default must explain its meaning and intended use. The values selected for the
current manual example do not establish universal defaults. Execution must remain
non-interactive and record the effective parameter values, including defaults used.

**FR-25.** The automation must accept compatible BART `.cfl/.hdr` reconstruction inputs.

**FR-26.** Phantom generation may be used to prepare synthetic development and evaluation cases, but the reconstruction operation must be able to operate on compatible prepared BART inputs.

**FR-27.** The automation must use readable internal Python functions and clearly distinguish input inspection, configuration, reconstruction, output handling, and optional figure generation.

**FR-28.** The automation must preserve source inputs.

**FR-29.** The automation must organize outputs in separate run directories.

**FR-30.** The automation must retain or generate sufficient run information to associate each output with the settings used for that run.

**FR-31.** The automation must support optional non-interactive figure generation that saves files for later inspection and does not require a display window.

**FR-32.** **Approved behavior:** The automation must surface invalid inputs, unsupported conditions, and execution failures explicitly rather than silently selecting fallback behavior. Mandatory operation or check failures stop dependent stages; actual operation and check results are recorded separately; source inputs, existing records, and produced files are preserved; destination collisions fail explicitly without interaction, overwrite, or automatic reuse; no automatic retries, parameter changes, alternate routes, or deletion are performed; mandatory success returns exit code `0`, mandatory failure returns a non-zero code, and an optional figure-only failure is reported separately without invalidating a valid reconstruction.

**FR-38.** The automation must support the three agreed reconstruction cases in the planned scope:

- Fully sampled Cartesian 2D without CS.
- Fully sampled Cartesian 3D without CS.
- Cartesian 3D with compressed sensing.

For the December 1, 2026 delivery, Cartesian 2D CS is outside the agreed
scope. Ricardo's decision on 2026-11-23 supersedes its earlier inclusion as a
capability for this delivery. It may be considered as a future extension, with
no implementation commitment. This decision does not change the separate
status of support for multiple ESPIRiT map sets. Radial reconstruction remains
outside the current scope.

**FR-39.** The automation must execute without windows, dialogs, or interactive questions. All required configuration must be available before execution begins.

**FR-40.** The terminal-facing interface must communicate through command-line arguments, configuration options, produced results, and error reporting.

The implemented CLI, public function, and configuration fields are documented in
the [automated workflow guide](../docs/tutorials/automated-cartesian-workflow.md)
and [source overview](../src/README.md).

### 4.4 Manual and automated comparison

**FR-33.** Each manual–automated comparison must use the same prepared synthetic inputs. This requirement concerns comparison of the two execution routes and does not replace separate reproducibility checks for regenerating the synthetic case.

**FR-34.** Each manual–automated comparison must use equivalent effective reconstruction configurations and equivalent requested outputs.

**FR-35.** The project must separately document:

- Difference between each reconstruction and its known synthetic reference.
- Difference between the manual and automated results.
- Operator intervention required by each route.
- Whether the synthetic preparation procedure regenerated the intended reference and corresponding input data.

**FR-36.** The comparison record must identify the prepared inputs, effective settings, commands or entry-point invocation, requested outputs, produced outputs, figures, metrics, and observed differences.

**FR-37.** The project must not present a single exploratory 64 × 64 exercise as general validation or as proof of reproduction from a clean checkout.

## 5. Non-Goals and Scope Boundaries

### 5.1 Software scope

For the December 1, 2026 delivery, the software scope includes:

- Manual procedures for fully sampled Cartesian 2D, fully sampled Cartesian
  3D, and Cartesian 3D compressed-sensing reconstruction.
- Python automation equivalent to those reviewed procedures, including
  Cartesian 3D CS with supplied sensitivities or explicitly requested
  `ecalib`.
- Terminal execution through a non-graphical command-line entry point.
- Reusable Python functions supporting the terminal workflow.
- Configurable reconstruction settings.
- Optional non-interactive figure generation saved as files.
- Preservation of source inputs.
- Separate run directories and association of outputs with their effective settings.
- Comparison of manual and automated routes using the same prepared synthetic inputs, equivalent effective configurations, and equivalent requested outputs.
- Synthetic phantom generation for preparation of development and evaluation examples.

Cartesian 2D CS is not required for this delivery and may be considered only
as a future extension. This does not imply support for multiple ESPIRiT map
sets; that is an independent unsupported capability. Radial reconstruction
remains out of scope.

The initial software scope does not include:

- Scanner extraction.
- Conversion from `.h5`.
- Automatic selection of optimal reconstruction parameters.
- Automatic parameter search or optimization.
- Batch reconstruction implementation for ARC.
- Generalized ARC deployment, reusable deployment support, or operational
  support beyond the single owner-run validation included in the approved
  delivery scope.
- General HPC deployment or support beyond the one documented ARC Slurm run.
- A complete implementation architecture before the reviewed manual procedures are established.
- A graphical interface for reconstruction. The separate local slice viewer
  operates on existing outputs and does not initiate reconstruction.

### Owner-approved delivery evidence scope (2026-11-26)

The delivery includes the owner-reported use of the existing workflow with
acquired BART inputs locally, use from a new separate local Python environment
with the existing BART executable, and one non-interactive ARC Slurm run for a
single volume, followed by download and local visual review of its BART
reconstruction pair. This is a bounded operational validation of the current
workflow, not a new feature requirement or a general ARC deployment commitment.

Processing all laboratory data, batch execution, multiple ESPIRiT map sets,
Cartesian 2D CS, and non-Cartesian trajectories remain outside this delivery.
General ARC deployment and reuse remain future directions whose scope,
interface, and implementation are not committed by this PRD. The
[environment validation results](../results/environment-validation/environment-validation-results.md)
distinguish the shared script configuration from owner-reported execution and
review, and record the missing execution logs and measurements. The absence of
a fully sampled reference for the undersampled acquisition does not block these
operational checks and is not filled by an invented ground truth.

### 5.2 AI access and authority boundary

AI-assisted access and actions are governed by the accepted [Data Contract v0.3.0](../docs/DATA_CONTRACT.md). The Data Contract remains the authority for those boundaries.

This PRD does not reproduce the Data Contract, redefine its permissions, or convert the interaction rules of the requirements process into software capabilities or software exclusions.

### 5.3 Evidence and scientific-interpretation boundaries

The following limits apply to evaluation conclusions:

- Experimental DICOM images are not an approved ground-truth reference for this project.
- Private metadata, extractor code, private storage, and HPC access are not required inputs to this development.
- The existing 64 × 64 BART/NumPy exercise is exploratory evidence only.
- A preliminary quantitative difference must not be presented as general validation.
- No conclusion may assume that compressed-sensing reconstruction error is negligible.
- No numerical acceptance threshold is established until the metric, calculation procedure, and criteria are explicitly reviewed.

## 6. Design Considerations

The following behaviors remain requirements of the reconstruction workflow:

- Source inputs must be preserved.
- Outputs must be organized in separate run directories.
- Each result must remain associated with the effective settings used to produce it.
- Figure generation must be optional.
- Optional figures must be saved as files without requiring interactive visualization.
- The workflow must run without windows, dialogs, or interactive questions.
- All required configuration must be supplied before execution begins.
- The terminal-facing interface must expose arguments, configuration options, results, and error communication.
- The implementation should align with the repository's general organization in `src/`, `tests/`, `scripts/`, and `environment/`.

The implementation choices left open during task planning are now defined in
[`src/bart_workflow.py`](../src/bart_workflow.py): `ReconstructionConfig`,
`run_reconstruction`, the terminal argument parser, and per-run
`stage-records.json` with separate operation logs. The
[operator guide](../docs/tutorials/automated-cartesian-workflow.md) documents
the accepted arguments, defaults and profile, output-directory rule, error
reporting, and optional saved figures. This does not introduce a separate
configuration-file input format.

The reviewed manual procedures remain the behavioral reference. The
[behavior record](../docs/python-automation-behavior.md) distinguishes approved
decisions, implemented functionality, and reported verification.

## 7. Technical Considerations and Constraints

- BART is the reconstruction tool whose reviewed procedures are organized.
- The reconstruction workflow must work with compatible BART `.cfl/.hdr` inputs.
- Synthetic phantom generation is part of preparing reproducible examples, not a substitute for validating arbitrary input semantics.
- Input dimensions and file availability must not be overinterpreted as evidence of acquisition meaning or sampling history.
- The manual and automated paths must be compared using the same prepared synthetic inputs, equivalent effective configurations, and equivalent requested outputs.
- Existing source inputs and previously generated runs must remain distinguishable.
- The terminal workflow must not depend on a graphical display or interactive prompts.
- Figure generation must be possible in a non-interactive mode.
- The repository is generally organized around:
  - `src/`
  - `tests/`
  - `scripts/`
  - `environment/`
- Current modules and interfaces are documented in the [source overview](../src/README.md).
- Documentation, source comments, and commit messages must be written in English.
- Access and authority boundaries are defined by the accepted [Data Contract v0.3.0](../docs/DATA_CONTRACT.md).

## 8. Success Metrics and Evaluation

The following evaluation requirements guided the reviewed synthetic workflows.
Their reported outcomes are recorded in the task list and linked evidence;
completion does not imply a scientific quality threshold or general validation.

### 8.1 First tutorial completion

The following criteria apply specifically to the first practical deliverable: the manual Cartesian 2D tutorial.

The first tutorial is successful when an operator can:

- Recreate the agreed 2D phantom.
- Preserve and identify the reference image.
- Generate the corresponding k-space.
- Run the documented BART reconstruction.
- Identify the inputs and outputs of each stage.
- Inspect the reconstruction visually.
- Perform and record the approved preliminary quantitative comparison.
- Record the commands, parameters, checks, and observed results.
- Complete the procedure without undocumented interactive steps.

These criteria do not establish numerical acceptance thresholds for the reconstruction.

### 8.2 Reconstruction-to-reference comparison

The project measured observed differences between the agreed synthetic
reconstructions and their known references. The
[reference-evaluation record](../docs/python-automation-behavior.md#12-automated-reference-evaluation-method-and-reported-results)
identifies the reviewed method and reported results for the automated outputs.

The metric and its calculation procedure must be selected and reviewed before this comparison is carried out. The preliminary comparison may document an observed difference without applying a tolerance or pass/fail classification.

If a formal acceptance test is defined later, its metric, calculation procedure, tolerances, preprocessing rules, and decision criteria must be agreed before that test is executed.

The result must be reported as observed evidence for the agreed case and configuration. It must not automatically be interpreted as general validation.

### 8.3 Manual-to-automated comparison

The reviewed manual–automated comparison uses:

- The same prepared synthetic inputs.
- Equivalent effective reconstruction configurations.
- Equivalent requested outputs.

This comparison is separate from checking whether the synthetic preparation procedure can regenerate the intended case.

The comparison must document the observed difference and the conditions under which it was obtained. It must not be conflated with similarity to the synthetic reference.

The [approved binary comparison method and results](../docs/python-automation-behavior.md#14-approved-manualautomated-comparison-method-and-reviewed-results)
record reuse of the historical `cmp` comparisons under the reviewed conditions.
No numerical tolerance or scientific pass/fail classification was established.

### 8.4 Operator intervention

Operator intervention was evaluated under the approved
[protocol](../docs/operator-intervention-protocol.md), using the
[recording checklist](../docs/operator-intervention-checklist.md).
Recorded operational details include:

- Commands entered.
- Parameters supplied.
- Configuration decisions made.
- Checks performed.
- Manual decisions or corrections required.

The protocol defines which observable human actions count; individual parameter
values and software-only operations are not additional interventions. The
[results report](../results/operator-intervention/operator-intervention-results.md)
records the four matched synthetic pairs and descriptive outcomes. The rules
did not assume that one route would require less intervention; these counts
do not establish time savings or a general causal effect.

### 8.5 Scope and reproducibility evidence

The evidence records must retain enough information to determine:

- Which synthetic case was used.
- How the case was generated.
- Whether the preparation procedure regenerated the intended reference and corresponding input data.
- Which effective settings were used.
- Which manual commands or automated invocation were executed.
- Which outputs and figures were produced.
- Which metric and calculation procedure were used for a quantitative comparison.
- What differences were observed.
- Whether the evidence concerns reference similarity, route equivalence, or operator intervention.
- For the owner-approved delivery scope, whether workflow use was reported for
  the local acquired-input cases and the one ARC Slurm volume, and whether the
  ARC output pair was downloaded and reviewed locally. This operational
  evidence is separate from scientific reference comparison and does not imply
  Mac-to-ARC output equivalence or generalized ARC support.

## 9. Open Questions

This section retains the original planning questions and their numbering.
They are grouped by the stage at which decisions were needed, not presented
as a list of current unresolved delivery tasks. The notes below link to the
recorded decisions and evidence. Excluded capabilities and dataset-specific
permissions are not resolved by completion of the task list; the accepted
contract and its decision register continue to govern access and authority.

### 9.1 Questions required for the first tutorial 2D

1. Which phantom definition or phantom-generation procedure will be used?
2. What image dimensions will be used?
3. What k-space sampling configuration will be used?
4. Will the first case use fully sampled Cartesian data?
5. How many channels will be used?
6. If multiple channels are used, how will channel data and combination be defined?
7. Which BART commands and reconstruction parameters constitute the reviewed baseline procedure?
8. Which files will be treated as the authoritative reference, k-space input, and reconstruction output?
9. Which checks are mandatory for the first tutorial beyond file existence and visual inspection?
10. What format should record commands, parameters, checks, outputs, figures, and observed results?

First-case decisions and evidence are documented in the
[manual Cartesian 2D tutorial](../docs/tutorials/manual-cartesian-2d.md) and
[task record](tasks-bart-reconstruction-workflow.md).

### 9.2 Questions required for the quantitative comparison

11. Which metric or set of metrics will be selected for the preliminary reconstruction-to-reference comparison?
12. What calculation procedure will be used for that metric?
13. What preprocessing, normalization, cropping, masking, or alignment rules are required before computing the metric?
14. Should the same metric later be used for manual-to-automated comparison, or should that comparison use a separate measure?
15. Will formal tolerances or pass/fail criteria be defined later? If so, for which comparison questions and under what review process?
16. What operational rules will be used to record operator intervention?

The reviewed [reference method and results](../docs/python-automation-behavior.md#12-automated-reference-evaluation-method-and-reported-results)
and [binary route-comparison method](../docs/python-automation-behavior.md#14-approved-manualautomated-comparison-method-and-reviewed-results)
are recorded separately; no formal scientific acceptance threshold was introduced.
Intervention rules and outcomes are linked in Section 8.4. Route-comparison
and intervention decisions did not become prerequisites for the first
reference comparison.

### 9.3 Questions required for automation

17. What command-line arguments and configuration options are required for the first automated 2D procedure?
18. Which input information should the automation read or check, and which reconstruction decisions must remain explicit configuration?
19. How should repeated runs with different settings be named and associated with their effective configurations?
20. What information must be stored in each run directory?
21. What error conditions and reporting behavior should be specified for invalid inputs, unsupported conditions, and failed BART commands? FR-32 was approved in Task 7.5; its implementation and verification are recorded in Block 7.
22. What file formats and command-line conventions should be used for non-interactive figure generation?
23. Which Python functions should be reusable independently of the terminal entry point?
24. Which automated comparison outputs should be generated or recorded?
25. What must count as equivalent effective configuration and equivalent requested output when comparing manual and automated routes?

Reviewed decisions are recorded in Blocks 7–8 and the
[behavior record](../docs/python-automation-behavior.md). The
[operator guide](../docs/tutorials/automated-cartesian-workflow.md) documents
the current CLI and outputs. Reference evaluations use separate tutorial
blocks; no general comparison CLI was added.

### 9.4 Questions for later cases and future directions

26. Which Cartesian 3D procedure should be documented after the 2D tutorial?
27. Which controlled undersampling method and reconstruction procedure should be used for the Cartesian 3D compressed-sensing tutorial?
28. What additional input characteristics, checks, or output representations are required for the 3D cases?
29. What future requirements, if any, would be needed before considering reuse for ARC?
30. What future requirements, if any, would be needed before implementing batch reconstruction?
31. How should future parameter-exploration workflows reuse the reviewed reconstruction functions without becoming part of the current implementation?

The [manual 3D](../docs/tutorials/manual-cartesian-3d.md) and
[manual 3D CS](../docs/tutorials/manual-cartesian-3d-cs.md) procedures cover the
delivered cases. The [environment validation results](../results/environment-validation/environment-validation-results.md)
record one owner-reported ARC pilot. General ARC reuse, batch reconstruction,
and parameter exploration remain outside this delivery.

## 10. Review Boundary

This document preserves the reviewed requirements and scope decisions for the
completed delivery. Implementation and evidence status are recorded in the
linked source, tutorials, task list, and results; updating this record does not
constitute a new approval or expand the agreed scope.

It does not:

- Authorize implementation before review.
- Define a complete Python architecture.
- Replace the case-specific phantom, sampling, channel, parameter, or evaluation decisions recorded in the reviewed procedures and protocols.
- Establish numerical acceptance thresholds.
- Commit batch reconstruction or generalized ARC deployment beyond the owner-reported pilot.
- Redefine the accepted Data Contract v0.3.0.
- Treat future capabilities as already implemented.

Use the [task record](tasks-bart-reconstruction-workflow.md) for completion and
evidence status, and the
[operator guide](../docs/tutorials/automated-cartesian-workflow.md) for the
implemented interface. Remaining limitations must not be presented as delivered
capabilities or as completed verification.
