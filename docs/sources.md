# Sources and Evidence Basis

This index identifies the project sources and the records supporting its
reported results. Historical planning, execution evidence, and derived report
assets have different roles.

## Course and proposal documents

| Document | Contribution |
|---|---|
| *ENSF 620 Project Proposal*, Ricardo Andrés Aguilar Trejo, Fall 2026 | Original motivation, scope, input context, evaluation plan, and supervised AI-development boundaries. |
| *ENSF 620 Individual Project Proposal Feedback*, identified as October 1, 2026 | Priorities for a 3D manual–automated comparison, independent Fourier verification, and operational evaluation. |
| *ENSF 620 Project Proposal — Instructions, 5-point rubric, and planning worksheets*, released August 28, 2026 | Proposal requirements, data governance, and AI disclosure. |
| *ENSF 620 Final Project Guide*, Fall 2026, released August 28, 2026 | Requirements for evidence, reproducibility, repository organization, and disclosure of AI assistance and human review. |

The original course PDFs are not bundled with this repository.
[Project context](project-context.md) distinguishes the original plan from
the delivered evaluation.

## Project evidence

| Evidence | Location |
|---|---|
| Independent synthetic 2D Fourier comparison | [Results, figures, and provenance](../results/familiarization-2d-20261023/README.md). |
| Synthetic reference evaluations and manual–automated comparisons | [Methods and reviewed results](python-automation-behavior.md) and [task evidence](../tasks/tasks-bart-reconstruction-workflow.md). |
| Operator-intervention measurement | [Protocol](operator-intervention-protocol.md), [checklist](operator-intervention-checklist.md), and [results report](../results/operator-intervention/operator-intervention-results.md), with its linked calculation workbook. |
| Local acquired-data use and ARC pilot | [Environment validation record](../results/environment-validation/environment-validation-results.md). |
| Recorded software and hardware | [Environment documentation](../environment/README.md) and its version snapshots. |
| Report figures and tables | [Report assets](../results/report_assets/README.md): included source tables, transformation code, and regeneration instructions. |
| Material AI assistance and human verification | [AI_USE.md](../AI_USE.md). |

Measurements and software versions come from preserved records and Ricardo's
reports. Each evidence record identifies its scope and gaps; complete original
run directories and laboratory arrays are not bundled with these summaries.

Report assets are derived from existing records. Regenerating their figures
and tables does not perform new reconstructions or intervention measurements.
Their source hashes identify the historical source bytes described in the
asset documentation.

The [input inventory](input-inventory.md) records reported data availability
and access dates. It is not a file-level inspection or a permission record.
AI access and action authority are defined in the [data contract](DATA_CONTRACT.md)
and [decision register](DATA_CONTRACT_DECISIONS.md).

## Technical references

References retained from the guided implementation work:

- [BART v1.0.00 source](https://codeberg.org/mrirecon/bart/src/tag/v1.0.00)
- [BART data format](https://bart-doc.readthedocs.io/en/latest/data.html)
- [NumPy inverse FFT](https://numpy.org/doc/stable/reference/generated/numpy.fft.ifft2.html)
- [Matplotlib image display](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html)

Collaboration references recorded as consulted on October 23, 2026:

- [Git ignore reference](https://git-scm.com/docs/gitignore)
- [Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide)
- [VS Code agent permissions](https://code.visualstudio.com/docs/agents/run/approvals)
- [VS Code agent sandboxing](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)

These are previously consulted references. Recorded execution and version
information remain the basis for claims about the behavior observed in this
project.
