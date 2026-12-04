# Input Inventory

This inventory summarizes the documented synthetic inputs and Ricardo's
reports of laboratory data. No laboratory files were inspected for this
summary. Private identifiers, storage locations, and permission records are
not included.

## Inputs used or reported

| Category | Format | Evidence |
|---|---|---|
| BART-generated synthetic phantoms | BART `.hdr`/`.cfl` pairs generated locally. | Used for the documented 2D, 3D, and 3D CS procedures. Preparation instructions are in the [manual tutorials](tutorials/); selected evidence is in [results](../results/). |
| Reported brain MRI acquisitions | Prepared 3D Cartesian BART `.hdr`/`.cfl` pairs, including CS inputs. | Ricardo reported local workflow use and one 3D CS ARC run, followed by download and local visual review. See the [environment validation record](../results/environment-validation/environment-validation-results.md). |

These categories do not establish the number of datasets, acquisitions, or
files. The available execution summaries do not document the effective
configuration of every acquisition. Availability of a BART pair alone does
not verify completeness, axis interpretation, general compatibility, or
image quality.

The [workflow guide](tutorials/automated-cartesian-workflow.md) defines the
supported layouts and input requirements.

## Laboratory access and provenance

| Access date | Recorded data context |
|---|---|
| September 23, 2026 | The original proposal described access to acquired non-human spherical-phantom GRE measurements through a supervisor-arranged collaboration. These laboratory measurements are separate from the BART-generated synthetic phantoms. |
| October 25, 2026 | Ricardo confirms that he was granted access to the subjects' 3D CS brain MRI data, already prepared as k-space in BART `.hdr`/`.cfl` format. |

These entries document different data contexts within the project. The
October date specifically records access to the prepared subject 3D CS
inputs. Original proposal documents are identified in [sources](sources.md).

Earlier reports of `.h5` inputs and extraction code remain upstream
historical context. The implemented workflow starts from prepared BART
pairs; scanner extraction and `.h5` conversion are outside its scope.

## Availability and permissions

Laboratory acquisitions and restricted derivatives remain outside the
repository. The confirmed access date documents availability of the subject
3D CS inputs. Permission for public redistribution and source-specific
retention terms are not established by this inventory.

AI access and action boundaries are defined by the
[accepted contract](DATA_CONTRACT.md). Outstanding decisions about permitted
uses, destinations, sharing, and retention are recorded in the
[decision register](DATA_CONTRACT_DECISIONS.md).
