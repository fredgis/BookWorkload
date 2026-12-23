<h1><img src="assets/field-guide.svg" width="100%" alt="Building Production-Ready Workloads for Microsoft Fabric"></h1>

The **Microsoft Fabric Extensibility Toolkit** lets you build a workload that adds your own item types to a Fabric workspace.

**[Read online](https://fredgis.github.io/BookWorkload/)** · [Download the PDF](https://fredgis.github.io/BookWorkload/guide.pdf) · [Markdown](guide.md) · [Contents](outline.md)

Fabric reads your manifest package (`.nupkg`) to display the item under **New item**. When someone opens it, Fabric loads your editor from a URL you host. You can update the editor without uploading a new package, so it needs to [open items saved by earlier versions](guide.md#171-updates-migration-and-deprecation).

## Building a workload

Start with [Hello World and the Dev Gateway](guide.md#5-the-toolkit-and-the-development-environment). Then [register an item type](guide.md#61-the-item-its-editor-and-how-it-surfaces) and use the workload client SDK to save its definition. [Section 4](guide.md#4-identity-and-access-with-microsoft-entra) explains which Microsoft Entra permissions the editor needs for each API.

The [GreenGrid sample](examples/greengrid/README.md) includes the item manifests, a TypeScript editor and a Python API. You can preview the editor's results table locally without a Fabric tenant.

| GreenGrid SaaS | GreenGrid workload in Microsoft Fabric |
|:---:|:---:|
| [![GreenGrid scoring service home page](assets/readme/greengrid-saas.png)](assets/readme/greengrid-saas.png) | [![GreenGrid Scorecard showing five sites in a Fabric workspace](assets/greengrid-scorecard.png)](assets/greengrid-scorecard.png) |

## Publishing a workload

[Build and validate the manifest package](guide.md#131-package-build-schema-checks-and-publishing-validation), then choose between [installation in your own tenant](guide.md#15-make-it-available-in-your-tenant) and [publication to other tenants](guide.md#16-publish-across-tenants-workload-hub-and-microsoft-marketplace).

## Reuse

Original text and diagrams: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), FredGis and the BookWorkload contributors. Code and build tools: [MIT](LICENSE). Third-party material retains its own terms.

[Contribute a correction](CONTRIBUTING.md) · [Review log](review-log.md)
