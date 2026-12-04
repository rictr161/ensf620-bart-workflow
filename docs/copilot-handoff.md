# Copilot Handoff

This note supports continuity during supervised maintenance of the ENSF 620
BART workflow. User-facing instructions belong in the
[automated workflow guide](tutorials/automated-cartesian-workflow.md).

## Project state

The Python reconstruction workflow and separate slice viewer are implemented.
Supported routes are fully sampled, single-channel Cartesian 2D/3D FFT and
Cartesian 3D CS with supplied or estimated sampling information and sensitivity
maps. The CS route supports multiple channels and one ESPIRiT map set.

The task record documents completion under the revised delivery scope.
Synthetic comparisons, operator-intervention measurements, and owner-reported
acquired-data and ARC use remain separate evidence categories. Their recorded
limits must be retained when summarizing results.

## Reference documents

| Purpose | Document |
|---|---|
| AI access and action policy | [Accepted contract](DATA_CONTRACT.md) and [decision register](DATA_CONTRACT_DECISIONS.md). |
| Assistant working instructions | [Repository instructions](../.github/copilot-instructions.md). |
| Requirements and reviewed work | [PRD](../tasks/prd-bart-reconstruction-workflow.md) and [task record](../tasks/tasks-bart-reconstruction-workflow.md). |
| Implementation and evidence | [Source overview](../src/README.md), [workflow behavior](python-automation-behavior.md), and [results](../results/). |
| Material AI assistance and human verification | [AI_USE.md](../AI_USE.md). |

ENSF620-BART-DC v0.3.0 is the accepted access/action policy. It takes precedence
over this handoff on those subjects; it does not define reconstruction
parameters or evaluation criteria.

## Working method

1. Identify the authorized task and affected files. Use the current revision
   and working-tree information supplied for that task; historical checkpoint
   hashes do not establish the current repository state.
2. Provide the relevant reviewed context and confirm which repository
   instructions the client applies. Do not assume that a hosted session has
   Ricardo's Mac environment, BART installation, or local inputs.
3. Prepare small, reviewable changes. Ricardo reviews the changes, controls
   scientific decisions, and performs reconstruction and Git operations.
   Assistant execution requires task-specific authorization under the contract.
4. Record material assistance and actual verification in `AI_USE.md`.
   Distinguish proposals, static review, owner-reported outcomes, and executed
   checks. Preserve historical evidence without inventing missing results.

Repository documentation, code comments, and commit messages use English;
explanations for Ricardo may use Spanish.

Laboratory data, restricted derivatives, private storage, credentials, and
HPC access remain outside assistant access under the accepted contract.
Available tools, repository instructions, and `.gitignore` do not establish
authorization or technical isolation.
