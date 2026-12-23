<h1><img src="assets/field-guide.svg" width="100%" alt="Building Production-Ready Workloads for Microsoft Fabric"></h1>

**[Read the guide online](https://fredgis.github.io/BookWorkload/)** · [Download the PDF](https://fredgis.github.io/BookWorkload/guide.pdf) · [Read the Markdown](guide.md) · [Browse the outline](outline.md) · [Run GreenGrid](examples/greengrid/README.md)

A notebook can copy a table every night. A recovery operator also needs to choose which tables to copy and come back later to test a restore. In Fabric, the operator can reopen a recovery plan while the notebook still does the copying.

This independent guide explains when a custom workspace item is worth building with the Microsoft Fabric Extensibility Toolkit. It follows the editor's requests to Fabric, OneLake and a publisher API, then covers hosting, tenant rollout and public distribution.

## Where to start

| Task | Reading path |
| --- | --- |
| Decide whether a custom item is worth maintaining | [Workloads and alternatives](https://fredgis.github.io/BookWorkload/#f-13-the-toolkit-when-to-use-it-and-its-limits) |
| Open Hello World and build an editor | [Prerequisites](https://fredgis.github.io/BookWorkload/#f-0-before-you-begin), then [sections 5 and 6](https://fredgis.github.io/BookWorkload/#f-5-the-toolkit-and-the-development-environment) |
| Trace a failed request | [Identity](https://fredgis.github.io/BookWorkload/#f-4-identity-and-access-with-microsoft-entra) and [diagnostics](https://fredgis.github.io/BookWorkload/#f-8-diagnostics-and-debugging) |
| Estimate capacity use | [Small Parquet previews](guide.md#62-separating-item-definitions-from-onelake-data) and [cost per completed task](guide.md#141-patterns-that-hold-up) |
| Prepare a release | [Production](https://fredgis.github.io/BookWorkload/#f-go-to-production), [distribution](https://fredgis.github.io/BookWorkload/#f-distribute) and the [release checklist](https://fredgis.github.io/BookWorkload/#f-appendix-e-release-and-compliance-checklist-diagnostics-quick-reference) |

## Two ways to run the work

The [recovery plan](guide.md#63-remote-jobs-lifecycle-events-and-other-capabilities) in section 6 uses the FabricPRA pattern. A custom editor starts or schedules a Fabric notebook that copies selected OneLake data to Azure storage. The notebook owns the job.

[GreenGrid](examples/greengrid/README.md) sends five fields to a Python scoring API with delegated Microsoft Entra access. Run the [five-site calculation](examples/greengrid/scoring.py) and preview the React table locally without a Fabric tenant. The [item manifests](examples/greengrid/workload/Manifest/items/GreenGridScorecardItem) and [editor](examples/greengrid/workload/GreenGridScorecardEditor.tsx) are ready to integrate into the starter kit.

[Appendix F](https://fredgis.github.io/BookWorkload/#f-appendix-f-glossary-and-resources) records the toolkit and SDK versions, sources and limits of the review. The examples illustrate the contracts. They do not certify a tenant deployment or Marketplace submission.

## Contribute

Found a command that changed or an example that doesn't match your SDK? [Open an issue](https://github.com/fredgis/BookWorkload/issues/new) with the section, version and expected result, or [send a correction](CONTRIBUTING.md). The [review log](review-log.md) explains the technical decisions behind this edition.

## Reuse

The original text and diagrams are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit FredGis and the BookWorkload contributors, link to [this guide](https://github.com/fredgis/BookWorkload) and the license, and indicate any changes. The code examples and publishing tools use the [MIT License](LICENSE). Screenshots, third-party material and trademarks remain subject to their owners' terms.
