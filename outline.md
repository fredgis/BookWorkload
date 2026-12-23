# Building Production-Ready Workloads for Microsoft Fabric

*From the ISV business case and architecture to secure delivery, operations, and distribution*

> Two examples run through the guide. FabricPRA starts a Fabric notebook from a recovery plan. GreenGrid calls a scoring API from a scorecard. In both cases the editor runs in Fabric, but different systems do the work.

## Contents

- [Choose your path](#choose-your-path)
- [0. Before you begin](#0-before-you-begin)
- [Understand](#understand): product fit, architecture, manifests and identity
- [Develop](#develop): local setup, item definitions, diagnostics and GreenGrid
- [Go to production](#go-to-production): hosting, data handling and releases
- [Distribute](#distribute): installation, publication and upgrades
- [Appendices](#appendices): commands, checks and sources

---

## Choose your path

| If you're deciding… | Start here |
|---|---|
| Whether to build an item at all | Sections 1, 2 and 16 compare the alternatives and the cost of supporting a second tenant. |
| How to get a working editor | Start with section 0. Follow sections 5 and 6, then use section 9 to connect a service. |
| Whether a release is ready | Work through sections 10 to 17 with the checklist in Appendix E. |

```mermaid
flowchart LR
    accDescr: Understand the workload model, develop an item with GreenGrid as an example, prepare a release and distribute it.
    U["UNDERSTAND<br/>business and model"]
    D["DEVELOP<br/>by hand and with AI"]
    PR["GO TO PRODUCTION<br/>ship, secure, package"]
    DI["DISTRIBUTE<br/>tenant, Workload Hub,<br/>Marketplace lifecycle"]
    U ==> D ==> PR ==> DI
    GG["Illustration: GreenGrid"]
    GG -.-> D
    style U fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style D fill:#247a47,stroke:#1b6b42,color:#ffffff
    style PR fill:#b94d00,stroke:#9c4300,color:#ffffff
    style DI fill:#8957e5,stroke:#6e40c9,color:#ffffff
    style GG fill:#e8f6ec,stroke:#2ea44f,color:#1b7a37
```

## 0. Before you begin

Check the development workspace, capacity, tenant settings and permission to use an Entra app. Run the starter's setup, inspect the generated configuration and open Hello World through Dev Gateway. Python and Azure hosting are optional for this first run.

## Understand

### 1. What a workload is, and why an ISV would build one

When the only requirement is a scheduled copy, a notebook may be enough. A recovery plan becomes useful when another operator needs to inspect, change and rerun it. Compare that choice with a custom visual, an Activator rule, a pipeline or a standalone service. Measure the time to a first result and the support effort on the next installation.

### 2. How a workload runs: architecture, the host, and one request

The publisher serves the frontend. The browser runs it inside a Fabric iframe. Follow a request from the editor to the host SDK and on to the target API. A user can list a lakehouse yet lack access to a particular file. The two calls ask for different tokens.

### 3. The manifest package: the contract with Fabric

Compare the toolkit source tree with the `.nupkg` archive. Its `BE` and `FE` directories contain declarations, not the deployed application. Each item type has an XML and a JSON manifest. Each saved instance has its own definition. Decide between an internal `Org.` name and a cross-tenant name before confirming the first upload.

### 4. Identity and access with Microsoft Entra

Read `tokenResult.token` from `acquireFrontendAccessToken`. Request the scopes of the API you're calling. On a publisher API, check the token version, issuer, audience and scope, then decide whether the caller can act on the requested resource. Use on-behalf-of only for a backend exchange.

## Develop

### 5. The toolkit and the development environment

Check out the toolkit revision in Appendix F. Dev Server serves the application on localhost. Dev Gateway registers it with Fabric. If the item stays blank, check personal Developer Mode and the browser's permission to reach localhost before changing the application.

### 6. Building an item: editor, data, and capabilities

Copy Hello World to create Forecast. Connect the route, icon and product metadata. Save the forecast horizon in `forecast.json` without dropping other parts, then reopen the item. Use a separate Storage token to read files.

The [FabricPRA recovery plan](guide.md#63-remote-jobs-lifecycle-events-and-other-capabilities) shows how a `FERemote` item can run a notebook. The editor submits the notebook ID and tracks the job instance. For a remote job on the custom item itself, Fabric instead calls a publisher endpoint. Section 6.2 covers a third case: previewing selected Parquet columns in the browser without starting Spark.

### 7. Developing with AI assistance

Ask the toolkit's `@fabric` agent to add one setting without changing permissions. Compare the result with the installed SDK and the checked-out generator. A successful build won't tell you whether the saved setting survives a second visit.

### 8. Diagnostics and debugging

Compare a failing editor with Hello World in the same workspace. Check whether the request left the browser and which service replied. Distinguish an authentication failure from a denied operation or a valid empty result. Keep correlation IDs, not bearer tokens, in support logs.

### 9. Illustration: GreenGrid

An energy analyst compares five sites. [Run GreenGrid locally](examples/greengrid/README.md) to reproduce the calculation and preview the React table. The Fabric editor uses the same table and calls a Python API with delegated Entra access.

Start with the five rows in memory. Once the scoring call works, read `Files/sites.csv` from a lakehouse instead. The editor sends only the selected fields. A scorecard and a map present the same result: Warsaw is the only Tier C site.

## Go to production

### 10. From developer mode to production

Disconnect Dev Gateway and open the item from another machine. Check the frontend origin, portal framing and API preflight separately. A successful local session doesn't exercise the deployed URL.

### 11. Hosting, domain, and identity

Check the verified domain and redirects. Distinguish user delegation, the backend app used in remote flows and managed identity for supported service calls. Confirm remote hosting eligibility for the intended publishing stage.

### 12. Security and compliance

Trace what leaves the tenant. GreenGrid sends measurements to a publisher. A recovery notebook copies selected data to storage. Record the destination, applicable controls and retention for each transfer. Don't assume a custom item inherits the source's sensitivity protection.

### 13. Packaging, validation, and CI/CD

Pin the workflow actions, review the npm lockfile and audit the dependencies that build the frontend. Check the tag against the XML and NuGet metadata inside the archive. Promote the reviewed frontend bundle without rebuilding it. Local XML checks, a working editor, publishing validation and Microsoft approval answer different questions.

### 14. Patterns and anti-patterns

Compare Fabric capacity use per completed task for Spark, a direct OneLake preview and a publisher API. Include separately billed compute and publisher costs. Then compare design choices with the failures they prevent, including stale definitions and mismatched frontend releases.

## Distribute

### 15. Make it available in your tenant

In **OneLake catalog > Govern > Configurations > Workloads**, upload the package and activate a version. Check consent and assignment separately, then test with an ordinary workspace user. An `Org.` workload stays internal even when the publisher makes the source public.

### 16. Publish across tenants: Workload Hub and Microsoft Marketplace

Select pilot tenants before a wider release. Check the permanent workload name, publishing tenant and the evidence needed for Preview and general availability. Workload Hub helps users find the workload. The Marketplace offer describes how customers get the service and who bills them.

### 17. The post-publish lifecycle

Try opening an old item with the new reader and a newly saved item with the old one. Decide whether switching versions is safe. A different active manifest doesn't undo changes to an editor, notebook or saved definition.

### 18. Recap and next steps

Ask a second operator to repeat the pilot task without the developer. Use what goes wrong to decide what the product, engineering and operations teams should fix before rollout.

## Appendices

| Appendix | Use it to |
|---|---|
| A. Manifest package | Look up files, limits and capability declarations. |
| B. Commands | Check the starting directory, parameters and expected output. |
| C. AI guidance | Find the repository instructions and verify generated changes. |
| D. Python services | Match examples to dependencies and identify missing production work. |
| E. Release and diagnostics | Assign release checks and narrow down a failure. |
| F. Sources and glossary | Compare versioned sources and find unresolved differences. |
| G. Quick reference | Recall the local commands and release steps. |
