# Building Production-Ready Workloads for Microsoft Fabric

*From the ISV business case and architecture to secure delivery, operations, and distribution*

> December 23, 2026. [Appendix F](#appendix-f-glossary-and-resources) lists the versions, sources and checks behind the examples.

## Contents

**[Choose your path](#choose-your-path)**

**[0. Before you begin](#0-before-you-begin)**

- [First run](#first-run)
- [Common pitfalls](#common-pitfalls)

**Understand**

- **[1. What a workload is, and why an ISV would build one](#1-what-a-workload-is-and-why-an-isv-would-build-one)**
  - [1.1 The ISV business case: bring your service to Fabric data](#11-the-isv-business-case-bring-your-service-to-fabric-data)
  - [1.2 What Fabric gives you, and what a workload adds](#12-what-fabric-gives-you-and-what-a-workload-adds)
  - [1.3 The toolkit, when to use it, and its limits](#13-the-toolkit-when-to-use-it-and-its-limits)
- **[2. How a workload runs: architecture, the host, and one request](#2-how-a-workload-runs-architecture-the-host-and-one-request)**
  - [2.1 The Fabric host, your frontend, and an optional backend](#21-the-fabric-host-your-frontend-and-an-optional-backend)
  - [2.2 Items as native artifacts, with explicit integrations](#22-items-as-native-artifacts-with-explicit-integrations)
  - [2.3 A request, step by step](#23-a-request-step-by-step)
- **[3. The manifest package: the contract with Fabric](#3-the-manifest-package-the-contract-with-fabric)**
  - [3.1 Workload, product, and paired item manifests](#31-workload-product-and-paired-item-manifests)
  - [3.2 Identity and naming](#32-identity-and-naming)
- **[4. Identity and access with Microsoft Entra](#4-identity-and-access-with-microsoft-entra)**
  - [4.1 Delegated frontend tokens and backend OBO](#41-delegated-frontend-tokens-and-backend-obo)
  - [4.2 Entra applications, scopes, and service identities](#42-entra-applications-scopes-and-service-identities)

**Develop**

- **[5. The toolkit and the development environment](#5-the-toolkit-and-the-development-environment)**
  - [5.1 The starter kit, setup script, and Entra applications](#51-the-starter-kit-setup-script-and-entra-applications)
  - [5.2 Dev Server, Dev Gateway, and the Hello World checkpoint](#52-dev-server-dev-gateway-and-the-hello-world-checkpoint)
- **[6. Building an item: editor, data, and capabilities](#6-building-an-item-editor-data-and-capabilities)**
  - [6.1 The item, its editor, and how it surfaces](#61-the-item-its-editor-and-how-it-surfaces)
  - [6.2 Separating item definitions from OneLake data](#62-separating-item-definitions-from-onelake-data)
  - [6.3 Remote jobs, lifecycle events, and other capabilities](#63-remote-jobs-lifecycle-events-and-other-capabilities)
- **[7. Developing with AI assistance](#7-developing-with-ai-assistance)**
  - [7.1 Repository guidance: useful, mutable, and versioned](#71-repository-guidance-useful-mutable-and-versioned)
  - [7.2 The Copilot agent and the optional community UX MCP](#72-the-copilot-agent-and-the-optional-community-ux-mcp)
  - [7.3 What it generates, and keeping it honest](#73-what-it-generates-and-keeping-it-honest)
- **[8. Diagnostics and debugging](#8-diagnostics-and-debugging)**
  - [8.1 Reading the chain, and the token and manifest boundaries](#81-reading-the-chain-and-the-token-and-manifest-boundaries)
  - [8.2 The Dev Gateway, the iframe boundary, and correlation](#82-the-dev-gateway-the-iframe-boundary-and-correlation)
- **[9. Illustration: GreenGrid](#9-illustration-greengrid)**
  - [9.1 What GreenGrid is](#91-what-greengrid-is)
  - [9.2 The scoring service, in Python](#92-the-scoring-service-in-python)
  - [9.3 Milestone 1: the workload calls the service](#93-milestone-1-the-workload-calls-the-service)
  - [9.4 Milestones 2 and 3: real data and a native screen](#94-milestones-2-and-3-real-data-and-a-native-screen)

**Go to production**

- **[10. From developer mode to production](#10-from-developer-mode-to-production)**
  - [10.1 What changes](#101-what-changes)
  - [10.2 What to verify across the transition](#102-what-to-verify-across-the-transition)
- **[11. Hosting, domain, and identity](#11-hosting-domain-and-identity)**
  - [11.1 Hosting, the verified domain, and the resource ID](#111-hosting-the-verified-domain-and-the-resource-id)
  - [11.2 User delegation, backend credentials, and managed identities](#112-user-delegation-backend-credentials-and-managed-identities)
- **[12. Security and compliance](#12-security-and-compliance)**
  - [12.1 Data boundaries, labels, and publisher responsibility](#121-data-boundaries-labels-and-publisher-responsibility)
  - [12.2 Secrets, telemetry, monitoring, and support](#122-secrets-telemetry-monitoring-and-support)
- **[13. Packaging, validation, and CI/CD](#13-packaging-validation-and-cicd)**
  - [13.1 Package build, schema checks, and publishing validation](#131-package-build-schema-checks-and-publishing-validation)
  - [13.2 Automating the pipeline](#132-automating-the-pipeline)
- **[14. Patterns and anti-patterns](#14-patterns-and-anti-patterns)**
  - [14.1 Patterns that hold up](#141-patterns-that-hold-up)
  - [14.2 Anti-patterns to avoid](#142-anti-patterns-to-avoid)

**Distribute**

- **[15. Make it available in your tenant](#15-make-it-available-in-your-tenant)**
  - [15.1 Upload, activation, and assignment](#151-upload-activation-and-assignment)
  - [15.2 Internal publishing with Org.[Name]](#152-internal-publishing-with-orgname)
- **[16. Publish across tenants: Workload Hub and Microsoft Marketplace](#16-publish-across-tenants-workload-hub-and-microsoft-marketplace)**
  - [16.1 Selected tenants, Preview, and GA](#161-selected-tenants-preview-and-ga)
  - [16.2 Publishing requirements, commerce, and support](#162-publishing-requirements-commerce-and-support)
  - [16.3 Choosing a path](#163-choosing-a-path)
- **[17. The post-publish lifecycle](#17-the-post-publish-lifecycle)**
  - [17.1 Updates, migration, and deprecation](#171-updates-migration-and-deprecation)
  - [17.2 Monitoring, consent, rollback, and feature flags](#172-monitoring-consent-rollback-and-feature-flags)
- **[18. Recap and next steps](#18-recap-and-next-steps)**

**Appendices**

- [Appendix A: Manifest package reference](#appendix-a-manifest-package-reference)
- [Appendix B: Setup, development, package, and validator commands](#appendix-b-setup-development-package-and-validator-commands)
- [Appendix C: AI guidance reference](#appendix-c-ai-guidance-reference)
- [Appendix D: Python service reference](#appendix-d-python-service-reference)
- [Appendix E: Release and compliance checklist, diagnostics quick reference](#appendix-e-release-and-compliance-checklist-diagnostics-quick-reference)
- [Appendix F: Glossary and resources](#appendix-f-glossary-and-resources)
- [Appendix G: Quick reference](#appendix-g-quick-reference)

---

Suppose a customer asks you to back up a few OneLake tables every night. You can schedule a notebook for that. Now the customer wants each workspace owner to choose the tables, review the destination and come back a month later to test a restore. What should they open in Fabric?

One answer is a recovery plan. The plan is a custom workspace item with an editor. The notebook still does the copying. The [FabricPRA example](#63-remote-jobs-lifecycle-events-and-other-capabilities) uses that arrangement. It gives the operator a place to return to without asking them to edit Spark code.

An independent software vendor (ISV) might already run the calculation its customers need. GreenGrid, the fictional vendor in section 9, keeps its scoring algorithm behind an API. Its editor reads selected fields from OneLake and sends them to the service. That choice changes who processes the data and which permissions the customer must grant.

Both designs use the Microsoft Fabric Extensibility Toolkit. Start with what a user needs to save and reopen. Follow one request through the browser, build the item, then decide how to host it and who should be able to install it.

The starter kit uses TypeScript and React for the frontend that Fabric loads in an iframe. This guide uses Python for the optional publisher service. Any stack that implements the required HTTPS contracts can do that job.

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

## Choose your path

This guide is for ISVs and software development companies (SDCs) deciding whether to maintain a Fabric workload. If you build solutions for several clients, pay particular attention to the configuration that varies with each installation. It often determines whether you can support a single item type across customers.

You'll need some experience with web applications, REST and JSON, OAuth, source control and Fabric workspaces. You can follow the item examples without setting up a Python service.

| Path | Read | Outcome |
|---|---|---|
| Fast track | 0 → 2 → 5 → 6 → 9 | Open Hello World, save a forecast and trace the GreenGrid scoring request. Use section 8 if a request fails. |
| Production track | 10 through 17 | Decide what to deploy together, how to check access and how to recover a failed release. |
| Product and business | 1 → 16 → 18 | Choose a pilot customer and a distribution path, then decide what to measure. |

The snippets are excerpts. A file name above a function tells you where it belongs. The examples call out dependencies and omitted production checks where they matter.

---

## 0. Before you begin

For Hello World, start with the first two rows. You don't need a publisher API, an Azure hosting subscription or a Marketplace offer to open the starter item.

| Scenario | Required environment | Actor or permission | Observable readiness |
|---|---|---|---|
| Common | Entra tenant, Fabric workspace on a supported F, P, or Trial capacity, PowerShell 7, Node.js LTS, .NET SDK, Azure CLI, editor | Workspace admin for development, permission to register Entra apps or access to an existing registration | Repository cloned, tools available and app owner identified |
| Local frontend | Tenant settings enabled, personal Fabric Developer Mode, browser Local Network Access | Tenant admin for settings, workspace/capacity admin for access, developer for local mode | Dev Server and Dev Gateway run, and Hello World opens |
| Optional backend | HTTPS-capable runtime and identity configuration | Publisher engineering team | Health endpoint responds and token validation rejects an invalid audience |
| Azure hosting | Azure subscription, target resources, deployment identity | Azure subscription/resource owner | Frontend and any publisher API respond over HTTPS under the intended domain |
| Public Preview or GA | Publisher-named workload, verified publisher, support, privacy and terms documents, Marketplace offer | Fabric publisher, tenant admin, Partner Center roles | Publisher can submit the evidence for the target stage |

On macOS, the [implementation guide](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/implementation-guide) specifies the x64 .NET SDK. On macOS and Linux the [pinned package script](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L191-L197) also needs Mono to run NuGet.

For the optional Python examples, create a Python 3.12 environment with `python -m venv .venv`. Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run:

```bash
python -m pip install fastapi "uvicorn[standard]" "pydantic>=2" "pyjwt[crypto]>=2.8" requests pandas pytest
```

Add the Azure packages only for the identity, Key Vault, and telemetry examples:

```bash
python -m pip install azure-identity azure-keyvault-secrets azure-monitor-opentelemetry
```

### First run

Ask the tenant admin to check the settings in section 5.2 before you start.

1. Clone the toolkit and check out the revision in section 5.1.
2. In PowerShell 7, run `./SetupWorkload.ps1 -WorkloadName "Org.YourWorkload"` from `scripts/Setup`. Supply the development workspace and Entra registration when prompted.
3. From `scripts/Run`, run `./StartDevServer.ps1`, then `./StartDevGateway.ps1` in a second terminal.
4. Enable personal Fabric Developer Mode and open the Hello World item in the development workspace.

> Check the generated `Workload/.env.dev` and the archive under `build/Manifest/`. At the pinned revision, setup prints its success message **before** it invokes the development environment and package scripts. See Appendix B for the `-Force` argument and build checks.

If Hello World does not load, check the tenant settings, browser Local Network Access, environment files, and both local processes before changing code.

### Common pitfalls

| Symptom | What to check first | Continue in |
|---|---|---|
| Workload does not appear | Confirm capacity, tenant settings, assignment, and local registration independently | Sections 5 and 15 |
| Blank item surface | Inspect iframe/network loading, browser console, route, and CSP before changing identity | Sections 8 and 10 |
| 401 or 403 response | Identify the responding API. In the sample service, 401 means authentication failed and 403 means the caller lacks permission | Sections 4 and 8 |
| Unexpected version | Disconnect Dev Gateway, check the active package, and verify assignment scope | Sections 8, 15, and 17 |
| Duplicate-version upload error | Compare the package version with the published-version list | Sections 13 and 17 |

Appendix E lists likely causes and what to try after each check.

---

## Understand

> **Key takeaways**
>
> - A custom item gives users something they can save and reopen in a workspace. The editor runs in an iframe. Compute can stay in a notebook or run in a publisher service.
> - The package declares the workload, the product and the item types. Each instance has its own definition.
> - Check catalog, monitoring, Git and deployment support separately. A working editor proves none of them.
> - Document every field the editor sends to a publisher service.

### 1. What a workload is, and why an ISV would build one

Ask a customer to walk you through last week's run. Where did they choose the source? Who approved the destination? What did they have to copy into another application? If the same choices recur in every run, those choices may be worth saving as a Fabric item.

For GreenGrid, the user wants to reopen a scorecard for the same set of sites. The editor can remember which lakehouse to read. The vendor can change the scoring algorithm without distributing it to each customer.

#### 1.1 The ISV business case: bring your service to Fabric data

An ISV can keep its existing service and let customers configure it from a workspace. In a pilot, compare the new flow with the customer's usual export, upload and review process. Include the time an administrator spends approving access. A shorter demo can hide a longer installation.

An SDC may have written much the same notebook for several clients. A common editor could replace those forks if the differences fit in a small configuration. Someone still has to migrate older plans and support customers who haven't upgraded. Include that work when you price implementation, maintenance or a subscription.

```mermaid
flowchart LR
    accDescr: A Fabric item reads permitted OneLake data and sends an approved subset to the publisher's service.
    USER["Fabric user"]
    subgraph CUSTOMER["Customer's Fabric tenant"]
        ITEM["ISV workload item"]
        OL[("OneLake and Fabric data")]
        ITEM -->|"resource-scoped token"| OL
    end
    subgraph PUBLISHER["ISV / SDC cloud"]
        SERVICE["Existing SaaS or PaaS"]
        IP["Domain logic and IP"]
        SERVICE --> IP
    end
    USER --> ITEM
    ITEM -->|"approved API and data flow"| SERVICE
    style USER fill:#8957e5,stroke:#6f42c1,color:#ffffff
    style CUSTOMER fill:#e3f0fb,stroke:#1565c0,color:#0d47a1
    style ITEM fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style OL fill:#0d8078,stroke:#0a6b62,color:#ffffff
    style PUBLISHER fill:#e8f6ec,stroke:#2ea44f,color:#1b7a37
    style SERVICE fill:#247a47,stroke:#1b6b42,color:#ffffff
    style IP fill:#b94d00,stroke:#9c4300,color:#ffffff
```

Record a baseline before the pilot:

| Signal | What it tests |
|---|---|
| Time to the first useful result | How long it takes an operator to score their own sites, including setup and consent |
| Integration effort per deployment | Which steps a second customer still needs an engineer to perform |
| Active use after the pilot | Whether operators return for the next run without a guided session |
| Pilot conversion and support cost | How many pilots become paying customers and how much support each needs |
| Cost per completed task | The customer's Fabric capacity use, separately billed compute and storage, and the publisher's API bill for the same result |

Count how often the task runs. Opening a recovery plan ten times to inspect it shouldn't start ten backups. Measure the cost of the preview separately from the cost of the copy. Section 14 compares the execution choices.

If customers only need an API connection or a scheduled transformation, these gains may not justify a dedicated workload. Fabric distribution and Microsoft Marketplace can support discovery, evaluation, and acquisition, depending on the publishing and offer model. Microsoft co-sell is a separate commercial process with its own [eligibility requirements](https://learn.microsoft.com/en-us/partner-center/referrals/co-sell-requirements). The publisher still owns customer targeting, pricing, and the work required to convert interest into adoption.

#### 1.2 What Fabric gives you, and what a workload adds

Fabric is organized around workspaces and items, with OneLake as the shared data plane. A workload adds a publisher-defined item and experience to that model. The user gains one place to configure the product, work with permitted data, and return to its results.

Catalog, monitoring, Git, deployment, jobs, lifecycle, and protection still require their own declarations or implementation. Appendix A lists those capabilities and their limits.

#### 1.3 The toolkit, when to use it, and its limits

The Extensibility Toolkit is the supported starting point for new workloads. It provides a starter project, the workload client SDK, setup and build scripts, and the local Dev Server and Dev Gateway loop. It is the current evolution of the older Workload Development Kit.

It fits when users need a custom item with its own editor and lifecycle: a domain-specific authoring tool, governance console, industry workflow, or operational application. The baseline is frontend-first. Remote hosting exists in the toolkit, but its publication status must be confirmed for the intended stage. Appendix F records the current source discrepancy.

The toolkit does not run arbitrary server code inside a general-purpose Fabric runtime, bypass capacity quotas, or remove the publisher's responsibility for hosting and support. Development requires a supported F, P, or Trial capacity. Power BI Pro alone is not enough.

Choose the smallest component that handles the user's task. A workload can also call one of the other components in this table.

| Option | Choose it when | Ongoing cost |
|---|---|---|
| Fabric workload | Users need a persistent workspace item with its own editor and lifecycle, even within one tenant | Frontend and SDK compatibility, identity, consent, support, optional backend operations and public review if applicable |
| Power BI custom visual | The experience belongs inside a report visual | Visual certification, report compatibility, and visual-specific UX |
| Activator | The need is an event-driven rule, alert, or action | Event model, rule operations, and response handling |
| Pipeline, notebook, or function | The primary job is transformation, orchestration, or scheduled compute | Data and compute operations without a custom item editor |
| Separate SaaS experience | The product does not need a Fabric item or native lifecycle | Separate navigation, identity context, integration, and customer administration |

For a nightly copy with a fixed source and destination, start with the notebook. Add an editor when an operator needs to change the selection or rehearse a restore without editing code.

### 2. How a workload runs: architecture, the host, and one request

#### 2.1 The Fabric host, your frontend, and an optional backend

When a user opens an item, the Fabric portal creates an iframe and loads the frontend from the URL in `WorkloadManifest.xml`. The publisher serves the files. The user's browser runs the JavaScript, which talks to the host through the workload client SDK. Requests to the Fabric REST API, OneLake and a publisher API each have their own destination and permissions.

```mermaid
flowchart TB
    accDescr: The browser loads the publisher frontend and requests separate Fabric, Storage and API tokens. Only remote callbacks originate in Fabric.
    subgraph BROWSER["User browser"]
        direction LR
        HOST["Fabric portal"]
        IFRAME["Workload iframe<br/>publisher frontend runs here"]
        HOST <-->|"host API"| IFRAME
    end
    subgraph FAB["Microsoft Fabric"]
        direction LR
        APIS["Fabric public REST APIs"]
        OL[("OneLake")]
    end
    subgraph CLOUD["Publisher cloud"]
        direction TB
        FE["Frontend host<br/>serves SPA assets"]
        BE["Publisher API or remote endpoint<br/>(optional, separate contracts)"]
    end
    ENTRA["Microsoft Entra ID"]
    IFRAME -->|"loads assets"| FE
    IFRAME -->|"request resource token"| HOST
    HOST -->|"delegated token flow"| ENTRA
    IFRAME -->|"Fabric token"| APIS
    IFRAME -->|"Storage token"| OL
    IFRAME -->|"frontend API call"| BE
    APIS -->|"remote jobs / lifecycle only<br/>SubjectAndAppToken1.0"| BE
    BE -->|"validate, OBO, or app token"| ENTRA
    style BROWSER fill:#f4f7fb,stroke:#6e5494,color:#553c7b
    style FAB fill:#e3f0fb,stroke:#1565c0,color:#0d47a1
    style CLOUD fill:#e8f6ec,stroke:#2ea44f,color:#1b7a37
    style HOST fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style IFRAME fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style APIS fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style OL fill:#0d8078,stroke:#0a6b62,color:#ffffff
    style FE fill:#247a47,stroke:#1b6b42,color:#ffffff
    style BE fill:#b94d00,stroke:#9c4300,color:#ffffff
    style ENTRA fill:#8957e5,stroke:#6e40c9,color:#ffffff
```

`FERemote` means Fabric loads a publisher-hosted frontend. That frontend can call an existing API. Choose `Remote` when Fabric itself needs to call a workload endpoint, for example to deliver lifecycle events. A notebook started through the Fabric REST API belongs to a different item and doesn't require that switch (section 6.3).

| Relationship | Caller | Authentication contract | Typical purpose |
|---|---|---|---|
| Frontend → Fabric or OneLake | Workload iframe | Delegated resource token from `acquireFrontendAccessToken` | User-authorized data and item operations |
| Frontend → publisher API | Workload iframe | Delegated token whose audience is the publisher API | Product-specific frontend request |
| Fabric → publisher remote endpoint | Fabric service | `SubjectAndAppToken1.0`, with a required app token and an operation-dependent subject token | Jobs and item lifecycle callbacks |
| Publisher backend → target resource | Publisher service | OBO, backend application, or managed identity according to the target | Downstream user or service operation |

Section 4 defines the token and header rules for these calls. Appendix F records the version-specific sources and discrepancies.

The manifest tells Fabric where to load the frontend and which item capabilities exist. The SDK provides the supported bridge for theme, navigation, dialogs, notifications, item operations, and token acquisition. Code inside the iframe should use that contract rather than reaching into the portal DOM or assuming internal Fabric routes.

#### 2.2 Items as native artifacts, with explicit integrations

Register a recovery plan type once, and two workspace owners can create different plans from it. Each plan has its own identifier, permissions and definition. Check Appendix A before promising that a plan will appear in the catalog or participate in deployment pipelines.

> Save the selection in the plan. Keep the selected data out of it.

The item definition belongs to the control plane. Current [definition guidance](https://github.com/MicrosoftDocs/fabric-docs/blob/ae59e7adae05c1a99d9c4a9505e382d774859bd0/docs/extensibility-toolkit/how-to-store-item-definition.md#L35-L60) recommends a reasonable number of human-readable text parts, up to five. It does not document five as an enforced API rejection threshold. Fabric does not schema-validate custom part contents for you. Those parts can support Git integration and deployment because they are compact and reviewable. Files, tables, model outputs, and other large data belong in OneLake or another declared data store.

| Concern | Control plane | Data plane |
|---|---|---|
| Purpose | Describe and configure the item | Hold business data and large results |
| Typical content | Small text definition parts, identifiers, settings, schema version | OneLake files and tables, or an explicitly governed publisher store |
| Delivery | Fabric item APIs, Git, and deployment where supported | Data-engineering and application data paths |
| Design rule | Human-readable, reviewable, no secrets | Access, residency, retention, and scale designed explicitly |

That separation also clarifies ownership. Fabric stores and moves the definition through its item APIs. The workload code interprets it. The publisher remains responsible for any external state held by its own service. If a value must follow the item through source control or deployment, it is a candidate for the definition. If it is customer data, a large result set, or shared operational state, it needs an appropriate data-plane design.

#### 2.3 A request, step by step

Consider an editor that lists lakehouses and then reads a CSV. It makes this trip twice. The first time it asks for permission to list items through the Fabric API. The second time it requests a Storage token and reads the file from OneLake. A successful list doesn't tell you whether the user can read the file.

```mermaid
sequenceDiagram
    accDescr: After opening an item, the editor requests a delegated token through the host, calls the matching resource and displays the result.
    participant U as User
    participant H as Fabric host
    participant W as Workload (iframe)
    participant E as Microsoft Entra
    participant A as Fabric APIs / OneLake
    U->>H: Open the item
    H->>W: Load iframe, bootstrap from manifest
    W->>H: acquireFrontendAccessToken({ scopes })
    H->>E: Request delegated resource token
    E-->>H: Resource-scoped token
    H-->>W: Return token to iframe
    W->>A: Call with the bearer token
    A-->>W: Data
    W-->>U: Render the screen
```

If the list works and the file read fails, look for the second token request and the response from OneLake. The publisher service hasn't been involved in either data call.

### 3. The manifest package: the contract with Fabric

#### 3.1 Workload, product, and paired item manifests

A workload package contains several declarations with different jobs. `WorkloadManifest.xml` defines the workload identity, hosting mode, Entra applications, and service endpoints. `Product.json` holds product-level presentation and support metadata. Each item type then has two files: an XML platform definition and a JSON frontend definition.

The pinned toolkit uses this source layout:

```text
Workload/Manifest/
├── WorkloadManifest.xml
├── Product.json
├── ManifestPackage.nuspec
├── *.xsd
├── assets/
│   ├── images/
│   └── locales/
└── items/
    └── ForecastItem/
        ├── ForecastItem.xml
        └── ForecastItem.json
```

With `Forecast` in `ITEM_NAMES`, the build flattens the selected files into two segments of the `.nupkg`. This view omits NuGet bookkeeping:

```text
BE/
├── WorkloadManifest.xml
└── ForecastItem.xml
FE/
├── Product.json
├── ForecastItem.json
└── assets/
    ├── images/
    └── locales/
```

`BE` and `FE` are manifest segments, not hosted backend and frontend binaries. The frontend bundle is built and released separately. The pinned release script copies it to `release/app`. Application source, remote-service code, environment files, XSDs, nested source folders, business data, and item-instance definitions are not workload payloads in the `.nupkg`. The [manifest package contract](https://github.com/MicrosoftDocs/fabric-docs/blob/76887dfc1fd1aab5b6ce571bcddc60d009f5f551/docs/extensibility-toolkit/manifest-overview.md#L22-L55), [pinned nuspec](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/Manifest/ManifestPackage.nuspec#L12-L18), [package build](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L42-L100), and [separate application release](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildRelease.ps1#L37-L95) define the boundary.

The XML and JSON item manifests are a pair, not interchangeable versions of the same file. The XML side describes the item type to Fabric's platform services. The JSON side describes frontend behavior and presentation. The current schema and starter kit remain the authority for exact fields because remote hosting, lifecycle, and publishing support continued to change during 2026.

Do not confuse item-type manifests with an item-instance definition:

| Object | Level | Primary owner | Delivery or storage | Changed when |
|---|---|---|---|---|
| `WorkloadManifest.xml` | Workload release | Publisher | Manifest package | Hosting, identity, endpoints, or workload version changes |
| `Product.json` | Product release | Publisher | Manifest package | Product metadata, support, listing, or presentation changes |
| `{Item}.xml` | Item type | Publisher | Manifest package | Platform capabilities or contracts change |
| `{Item}.json` | Item type | Publisher | Manifest package | Frontend behavior or presentation changes |
| Item definition parts | Item instance | Fabric stores the parts. The publisher defines the schema | Fabric item-definition APIs and supported ALM paths | A user configures an item or the definition schema migrates |

The item-definition API represents one instance as parts with `path`, `payload`, and `payloadType`. Workload-owned parts hold functional state, while Fabric can own platform material such as `.platform`. Those parts are not the XML/JSON item-type manifest pair. See the [item-definition contract](https://github.com/MicrosoftDocs/fabric-docs/blob/ae59e7adae05c1a99d9c4a9505e382d774859bd0/docs/extensibility-toolkit/how-to-store-item-definition.md#L14-L43).

This example follows the [starter's frontend manifest](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/Manifest/WorkloadManifest.xml). Substitute your application ID and endpoint at build time:

```xml
<WorkloadManifestConfiguration SchemaVersion="2.0.0">
  <Workload WorkloadName="Org.YourWorkload" HostingType="FERemote">
    <Version>1.0.0</Version>
    <RemoteServiceConfiguration>
      <CloudServiceConfiguration>
        <Cloud>Public</Cloud>
        <AADFEApp><AppId>00000000-0000-0000-0000-000000000000</AppId></AADFEApp>
        <EnableSandboxRelaxation>false</EnableSandboxRelaxation>
        <Endpoints>
          <ServiceEndpoint>
            <Name>Frontend</Name>
            <Url>https://your-frontend.example.com</Url>
            <IsEndpointResolutionService>false</IsEndpointResolutionService>
          </ServiceEndpoint>
        </Endpoints>
      </CloudServiceConfiguration>
    </RemoteServiceConfiguration>
  </Workload>
</WorkloadManifestConfiguration>
```

Package limits affect item count, asset count and size, `Product.json`, and item filenames. Appendix A keeps the current values and sources in one place.

The package declares what Fabric needs to load and present the workload. It does not contain the running frontend or backend, which remain at the declared publisher endpoints. Every upload needs a package version Fabric has not seen before.

#### 3.2 Identity and naming

Choose the audience before you name the workload. Fabric uses that name to register the package. The [publishing overview](https://github.com/MicrosoftDocs/fabric-docs/blob/a929e26060592bc75c59daee88dccd30a47f9d6f/docs/extensibility-toolkit/publishing-overview.md#L15-L73) distinguishes these two cases.

| Aspect | `Org.[Name]` (internal) | `[Publisher].[Workload]` (cross-tenant) |
|---|---|---|
| Audience | Your own tenant | Other tenants |
| Registration | No separate workload-name registration | Name and publishing tenant reserved permanently on first confirmation |
| Availability | Upload, activate, then assign to tenant, capacity, or workspace | Selected tenants, then Preview, then GA |
| Publishing requirements | General hosting, manifest, identity, and tenant requirements | General, workload, item, attestation, support, and public-review requirements |
| Commercial setup | Not required for an internal workload | Microsoft Marketplace SaaS offer required for Preview and GA |
| Publisher identity | Verified domain | Verified domain plus Microsoft verified publisher requirements |
| Name length | Up to 32 characters after `Org.` | Up to 32 characters after the publisher prefix |

The [manifest reference](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/manifest-workload) calls the suffix `WorkloadId`. For cross-tenant publication, confirming the first upload permanently reserves the full workload name in the publishing tenant. Check both before confirming. Moving later from `Org.*` to a publisher identity affects the package, application registrations, endpoints and installed tenants.

### 4. Identity and access with Microsoft Entra

#### 4.1 Delegated frontend tokens and backend OBO

The frontend calls `acquireFrontendAccessToken` with scopes for one resource. The [SDK](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-javascript-api) returns an object. Its `token` property holds the bearer string. Fabric REST, OneLake Storage, Microsoft Graph and the publisher's API each expect their own audience.

Keep the URL and scopes together. For example, this call can list workspaces, but its token cannot read `Files/sites.csv` from OneLake. Keep the destination under application control rather than accepting an arbitrary URL from the item definition.

```ts
import type { WorkloadClientAPI } from "@ms-fabric/workload-client";

export async function listWorkspaces(client: WorkloadClientAPI) {
  const tokenResult = await client.auth.acquireFrontendAccessToken({
    scopes: ["https://api.fabric.microsoft.com/Workspace.Read.All"],
  });
  const res = await fetch("https://api.fabric.microsoft.com/v1/workspaces", {
    headers: { Authorization: `Bearer ${tokenResult.token}` },
  });
  if (!res.ok) throw new Error(`List workspaces: ${res.status}`);
  return res.json();
}
```

This returns one page. Follow the [continuation token](https://learn.microsoft.com/en-us/rest/api/fabric/core/workspaces/list-workspaces) for longer lists. The token in the request header represents the signed-in user; Fabric still limits the result to workspaces the user can access.

On-behalf-of (OBO) has a narrower meaning. It is the backend exchange in which a remote service accepts a user's subject token and obtains a new token for another resource. Do not call the frontend token itself an OBO token, and do not forward a Fabric token to OneLake or another API with a different audience.

#### 4.2 Entra applications, scopes, and service identities

The frontend app needs `Fabric.Extend` under Power BI Service. Configure the `/close` redirect and the portal sign-in redirects for the hosting mode you use. Grant the additional delegated permissions for each API the editor calls. A remote workload backend has its own app registration, scopes and preauthorization. Check the [authentication guidelines](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-guidelines) and the setup script for your version.

Define narrow scopes for a publisher API, such as separate read and write operations, and validate them on the server. The following dependency illustrates a single-tenant internal API. A cross-tenant service also needs an issuer and tenant-validation strategy. Do not reuse a fixed-tenant validator for public distribution.

Token version determines the audience contract. For a v2 access token, `aud` is the client ID of the target API. A v1 token can use a client ID or resource URI according to the resource configuration. Pair the expected audience with the matching issuer and version instead of treating the Application ID URI as a universal audience. See the [Entra access-token claims reference](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference).

The validator below is deliberately single-tenant and v2-specific. A production service also needs tenant policy, resource authorization, key-cache behavior, telemetry, and security review.

```python
# auth.py: delegated access to this publisher API, not to Fabric REST.
import os
import jwt                      # PyJWT
from jwt import PyJWKClient
from fastapi import Header, HTTPException

TENANT_ID = os.environ["TENANT_ID"]
# For a v2 token issued to this custom API, aud is the API application's client ID.
API_CLIENT_ID = os.environ["API_CLIENT_ID"]
ISSUER = f"https://login.microsoftonline.com/{TENANT_ID}/v2.0"
JWKS_URL = f"https://login.microsoftonline.com/{TENANT_ID}/discovery/v2.0/keys"

_jwks = PyJWKClient(JWKS_URL)                   # caches signing keys

def require_scope(required: str):
    def dependency(authorization: str = Header(default="")) -> dict:
        scheme, _, token = authorization.partition(" ")
        if scheme.lower() != "bearer" or not token.strip():
            raise HTTPException(401, "Missing bearer token", headers={"WWW-Authenticate": "Bearer"})
        try:
            signing_key = _jwks.get_signing_key_from_jwt(token).key
            claims = jwt.decode(
                token, signing_key, algorithms=["RS256"],
                audience=API_CLIENT_ID, issuer=ISSUER,
                options={"require": ["exp", "tid", "oid"]},
            )
        except jwt.PyJWKClientConnectionError as exc:
            raise HTTPException(503, "Signing keys unavailable") from exc
        except jwt.PyJWTError as exc:
            raise HTTPException(401, "Invalid bearer token", headers={"WWW-Authenticate": "Bearer"}) from exc
        scopes = claims.get("scp", "").split()
        if claims.get("ver") != "2.0" or claims["tid"] != TENANT_ID:
            raise HTTPException(401, "Unexpected issuer or version", headers={"WWW-Authenticate": "Bearer"})
        if required not in scopes:
            raise HTTPException(403, "Required scope is missing")
        return claims
    return dependency
```

Use the dependency at the route boundary:

```python
from fastapi import FastAPI, Depends
from auth import require_scope

app = FastAPI()

@app.get("/forecasts")
def list_forecasts(claims: dict = Depends(require_scope("data.read"))):
    user = claims["oid"]
    return {"user": user, "forecasts": []}
```

Validating the token and scope authenticates the caller and constrains the delegated operation. It does not prove that the caller may access a particular tenant, workspace, item, or publisher-side record. Apply resource authorization after token validation.

Three identities may therefore appear in one product: the signed-in user represented by a delegated token, the backend application used for remote workload and OBO flows, and a managed identity used by the publisher's Azure-hosted service for supported service-to-service calls. They are not interchangeable. Section 11 separates them in the production design, and section 12 covers what happens when data or tokens cross into publisher-operated systems.

| Boundary | Identity represented | Expected audience | Server checks | Resource authorization |
|---|---|---|---|---|
| Frontend → Fabric API | Signed-in user | Fabric resource | Microsoft resource validation | Fabric workspace/item permissions |
| Frontend → OneLake | Signed-in user | Storage / OneLake resource | Microsoft resource validation | OneLake data permissions |
| Frontend → ISV API with v2 token | Signed-in user | ISV API client ID | Signature, v2 issuer, client-ID audience, expiry, scope | Publisher tenant/workspace/item or product policy |
| Fabric → publisher remote endpoint | Fabric app plus operation-dependent subject | Backend endpoint contract | `SubjectAndAppToken1.0`, required app token, optional subject token, operation, tenant and correlation headers where specified | Publisher endpoint and item policy |
| Backend → Fabric or OneLake through OBO | Signed-in user | Downstream target resource | OBO acquisition and downstream validation | Fabric/OneLake permissions |
| Backend → service as application | Backend app or managed identity | Target service | Application token and credential/identity validation | Application permissions or RBAC |

---

## Develop

> **Key takeaways**
>
> - Dev Server hosts the local frontend. Dev Gateway registers the development instance with Fabric.
> - An item combines a control-plane definition, a frontend experience, and explicit integrations with Fabric and data services.
> - Check generated code against the installed SDK. A plausible method name can hide a wrong argument list.
> - If an item fails to open, compare its requests with Hello World in the same workspace.

### 5. The toolkit and the development environment

#### 5.1 The starter kit, setup script, and Entra applications

Run this in PowerShell 7 from the directory where you keep your projects. The checkout matches the scripts described in Appendix B. Replace `Org.YourWorkload` with your internal workload name.

```powershell
git clone https://github.com/microsoft/fabric-extensibility-toolkit
cd fabric-extensibility-toolkit
git switch --detach dacab1b391d03010ba61a0446126d05515c487f0
cd scripts/Setup
./SetupWorkload.ps1 -WorkloadName "Org.YourWorkload"
cd ../..
```

Setup creates or reuses the Entra registration and writes local configuration. Check that the workspace and frontend app IDs match your choices. Create a working branch with `git switch -c my-workload` before making your own commits. Keep environment files out of Git.

#### 5.2 Dev Server, Dev Gateway, and the Hello World checkpoint

Two long-running processes drive local development. Dev Server hosts the SPA and development manifests. Dev Gateway registers the local instance and points Fabric to Dev Server.

Open two PowerShell 7 terminals at the toolkit root. Start Dev Server in the first:

```powershell
cd scripts/Run
./StartDevServer.ps1
```

Start Dev Gateway in the second:

```powershell
cd scripts/Run
./StartDevGateway.ps1
```

Appendix B records the script parameters and the Linux login flag.

```mermaid
flowchart LR
    accDescr: Dev Gateway registers the local instance. The Fabric portal loads its iframe from Dev Server.
    DEV["Your machine"]
    subgraph LOCAL["Localhost"]
        direction TB
        T1["Dev Server - workload UI and APIs"]
        T2["Dev Gateway - the bridge"]
    end
    PORTAL["Fabric portal"]
    DEV --> T1
    DEV --> T2
    T2 ==>|"registers the dev instance"| PORTAL
    PORTAL ==>|"renders the iFrame from"| T1
    style DEV fill:#6e5494,stroke:#553c7b,color:#ffffff
    style LOCAL fill:#e8f6ec,stroke:#2ea44f,color:#1b7a37
    style T1 fill:#247a47,stroke:#1b6b42,color:#ffffff
    style T2 fill:#0d8078,stroke:#0a6b62,color:#ffffff
    style PORTAL fill:#1565c0,stroke:#0d47a1,color:#ffffff
```

Under **OneLake catalog > Govern > Configurations > Tenant settings**, the [setup guide](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/setup-guide) names three settings:

1. **Capacity admins and contributors can add and remove additional workloads**
2. **Workspace admins can develop partner workloads**
3. **Users can see and work with additional workloads not validated by Microsoft**

The separate [preview setting for workspace admins to add and remove workloads](https://learn.microsoft.com/en-us/fabric/admin/service-admin-portal-additional-workloads) controls installation in a workspace, not the development switch. Each developer also enables personal **Fabric Developer Mode**. Use a supported F, P, or Trial capacity. In Chromium browsers, check Local Network Access if both processes are healthy but the portal can't reach localhost.

Prove the environment with the Hello World item before adding your own type. If Hello World opens, the gateway and portal path works. If it does not, inspect the tenant settings, personal developer mode, browser local-network permission, capacity, environment files, and both terminal processes.

### 6. Building an item: editor, data, and capabilities

#### 6.1 The item, its editor, and how it surfaces

From the toolkit root in a new PowerShell 7 terminal, copy the `HelloWorld` item. `ItemName` takes the base name, without the `Item` suffix:

```powershell
cd scripts/Setup
./CreateNewItem.ps1 -ItemName "Forecast" -srcItemName "HelloWorld"
```

Check `Workload/Manifest/items/ForecastItem/` for the XML and JSON pair. Add `Forecast` to `ITEM_NAMES` in each environment you build, register the item in `Product.json`, and supply the locale strings and icon. In `App.tsx`, match the editor path from the JSON exactly, including case. The [generator's last steps](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/CreateNewItem.ps1#L157-L192) are instructions for you, not edits the script makes.

At this revision, the [copy step](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/CreateNewItem.ps1#L147-L156) looks for `HelloWorldItem-icon.png`, but the [starter assets](https://github.com/microsoft/fabric-extensibility-toolkit/tree/dacab1b391d03010ba61a0446126d05515c487f0/Workload/Manifest/assets/images) use `HelloWorldItem_Icon.png`. Supply `ForecastItem_Icon.png` or adjust the JSON to match your file. Rebuild and check that exact path under `FE/assets/images/`.

Keep the forecast definition compact:

```ts
// ForecastItemDefinition.ts
export interface ForecastItemDefinition {
  horizonDays: number;
  sourceItemId?: string;
  schemaVersion: number;
}

export const DEFAULT_FORECAST: ForecastItemDefinition = {
  horizonDays: 14,
  schemaVersion: 1,
};
```

Fabric provides the item creation surface. The editor route maps the Fabric item identifier to your component:

```tsx
<Route path="/ForecastItem-editor/:itemObjectId">
  <ForecastItemEditor workloadClient={workloadClient} />
</Route>
```

For an existing item, read its definition before writing. The editor owns `forecast.json`. Another component may own a different part, and Fabric may supply `.platform`. Replacing the entire collection with one file would discard the rest. This example uses the [3.1.1 SDK declarations](https://cdn.jsdelivr.net/npm/@ms-fabric/workload-client@3.1.1/src/workload-client.d.ts) and assumes a small, validated definition:

```ts
import { PayloadType, type WorkloadClientAPI } from "@ms-fabric/workload-client";
import type { ForecastItemDefinition } from "./ForecastItemDefinition";

export async function saveForecast(
  client: WorkloadClientAPI, itemId: string, def: ForecastItemDefinition,
) {
  const { definition } = await client.itemCrud.getItemDefinition({ itemId });
  const path = "forecast.json";
  const parts = definition.parts ?? [];
  if (parts.filter(p => p.path === path).length > 1) {
    throw new Error("Duplicate forecast definitions. No changes saved.");
  }
  const bytes = new TextEncoder().encode(JSON.stringify(def));
  const part = {
    path,
    payloadType: PayloadType.InlineBase64,
    payload: btoa(String.fromCharCode(...bytes)),
  };
  await client.itemCrud.updateItemDefinition({
    itemId,
    payload: {
      definition: { ...definition, parts: [...parts.filter(p => p.path !== path), part] },
    },
  });
}
```

Set the horizon to seven days, save, close the item and reopen it. Decode `forecast.json` as Base64 and then UTF-8. You should see `horizonDays: 7`, the original format and all unrelated parts. Base64 is a transport encoding. Anyone who can read the part can recover its contents.

This example assumes a single editor. For a shared recovery plan, check the revision before writing and read it back afterwards. That catches stale edits, but two writers can still race between read and write. Decide how to resolve a conflict before sharing the item.

#### 6.2 Separating item definitions from OneLake data

A workload often needs data from OneLake. Keep the data source behind a function so the screen does not care whether development uses seed data or a real file. Request a Storage-scoped delegated token for OneLake. Do not reuse a Fabric API token with a different audience.

In the browser, the frontend reads a OneLake file with the user's Storage-scoped token:

```ts
import type { WorkloadClientAPI } from "@ms-fabric/workload-client";

export async function readSitesCsv(
  client: WorkloadClientAPI, workspaceId: string, lakehouseId: string,
): Promise<string> {
  const tokenResult = await client.auth.acquireFrontendAccessToken({
    scopes: ["https://storage.azure.com/user_impersonation"],
  });
  const url =
    `https://onelake.dfs.fabric.microsoft.com/${workspaceId}/` +
    `${lakehouseId}/Files/sites.csv`;
  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${tokenResult.token}` },
  });
  if (!res.ok) throw new Error(`OneLake ${res.status}`);
  return res.text();
}
```

Use the workspace and lakehouse GUIDs, not display names, in this URL. The Storage scope is for file access. Fabric scopes cover item operations. The [GreenGrid client](examples/greengrid/workload/client.ts) makes a separate request for the scoring API scope after it reads the file.

If your backend reads the file for the user, exchange a token issued to that backend for a Storage token through OBO. The reader below assumes that exchange has already happened. It loads a small CSV into memory. For larger inputs, stream or partition the data and handle retries.

```python
# onelake.py - read a OneLake CSV in a Python backend, as the calling user.
import io
import pandas as pd
import requests

ONELAKE = "https://onelake.dfs.fabric.microsoft.com"

def read_sites(onelake_token: str, workspace_id: str, lakehouse_id: str) -> pd.DataFrame:
    url = f"{ONELAKE}/{workspace_id}/{lakehouse_id}/Files/sites.csv"
    resp = requests.get(url, headers={"Authorization": f"Bearer {onelake_token}"}, timeout=30)
    resp.raise_for_status()
    return pd.read_csv(io.StringIO(resp.text))
```

The item definition can hold small settings such as a horizon, a source item identifier, and a schema version. It should not contain copied table data, large results, secrets, or opaque binary state. Those belong in OneLake or a publisher store with an explicit data-governance model.

> **Previewing a small Parquet file without starting Spark**
>
> Suppose the last run wrote `Files/preview/sites.parquet`. The editor only needs site names and scores. Request the Storage scope above and use a browser reader such as [hyparquet](https://github.com/hyparam/hyparquet) to read the footer, select the two columns and stop after the first screen of rows. Send the authorization header on each OneLake request, including byte ranges. Verify that the browser can read the response headers and that range requests return partial content.
>
> Limit downloaded bytes as well as rows. A reader can fetch a whole column chunk even for one row. If a file exceeds the preview budget, stop and offer a smaller extract or a server-side query. Never silently fall back to downloading the entire table.
>
> A [Delta table](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables) is more than a directory of Parquet files. Reading every file can bring back deleted or superseded rows. Use a Delta-aware reader that understands the snapshot and table features, or have the job publish a small, authorized snapshot under `Files`. Check access to that extract separately. A column selection in JavaScript is not an access policy.

#### 6.3 Remote jobs, lifecycle events, and other capabilities

When someone clicks **Run**, first identify the item that owns the job. It may be a notebook, even if the button sits in your custom editor.

| Who runs the work? | What the editor or platform calls | Where to check the result |
|---|---|---|
| Fabric, on an existing notebook | The editor uses the notebook ID with the [item job API](https://learn.microsoft.com/en-us/rest/api/fabric/core/job-scheduler/run-on-demand-item-job) or the [notebook execution API](https://learn.microsoft.com/en-us/rest/api/fabric/notebook/background-jobs/run-on-demand-notebook) | The notebook's job instance and execution history |
| The publisher, on behalf of a custom item | Fabric calls a remote endpoint for a job declared in the item's XML | The publisher's job state and the configured Fabric monitoring views |
| A publisher API called directly by the browser | The editor sends a request such as GreenGrid's `POST /score` | The API response or a publisher-specific job ID |

In FabricPRA, the recovery plan is a `FERemote` item. Both the run and schedule requests target the **notebook ID**, not the recovery plan ID. The plan describes the selection. The Spark notebook copies the selected files and Delta snapshots to Azure Data Lake Storage Gen2. Account for that destination in your data flow even though no publisher job service handles the copy.

A `202 Accepted` response means Fabric accepted the run. Keep the job instance reference from `Location`, observe `Retry-After` before polling and wait for a terminal state before reporting success. A [schedule](https://learn.microsoft.com/en-us/rest/api/fabric/core/job-scheduler/create-item-schedule) is a separate resource. Test what happens to it when someone changes or removes the notebook linked to the plan.

For a custom remote job, declare `<JobScheduler>` on the item and implement the publisher endpoint. Fabric schedules and monitors the job; your service runs it. Cancellation, retry, detail views and Recent Runs need their own declarations or handlers. The conflicting callback routes in Appendix F concern calls **from** Fabric to that service, not the REST URLs an editor uses to start a notebook.

Here is a local simulation of a worker and its status store. It doesn't implement Fabric callbacks or authentication. A process restart loses the jobs, and other workers can't see this dictionary.

```python
# jobs.py
from fastapi import FastAPI, BackgroundTasks, HTTPException, Query
from uuid import uuid4

app = FastAPI()
_status: dict[str, dict] = {}

def run_forecast(job_id: str, horizon_days: int) -> None:
    _status[job_id] = {"state": "running", "progress": 0}
    for step in range(horizon_days):
        ...  # compute one day of the forecast
        _status[job_id] = {"state": "running",
                           "progress": round((step + 1) / horizon_days * 100)}
    _status[job_id] = {"state": "succeeded", "progress": 100}

@app.post("/jobs/forecast")
def start(tasks: BackgroundTasks, horizon_days: int = Query(gt=0, le=365)) -> dict:
    job_id = str(uuid4())
    _status[job_id] = {"state": "queued", "progress": 0}
    tasks.add_task(run_forecast, job_id, horizon_days)
    return {"jobId": job_id}

@app.get("/jobs/{job_id}")
def status(job_id: str) -> dict:
    if job_id not in _status:
        raise HTTPException(404, "Job not found")
    return _status[job_id]
```

Remote lifecycle notifications cover creation, updates, soft and hard deletion, and restore. If you enable `OnDelete`, implement restore as well. A delete may arrive without a subject token. The publisher can reject create, update or restore in the cases documented in Appendix A, but can't block deletion. Make cleanup safe to repeat and keep enough state to restore a soft-deleted item.

### 7. Developing with AI assistance

Copying the Hello World editor is a reasonable task for a coding assistant. Choosing which customer data to send to a publisher is a decision for the team that operates the product.

> Ask for a change you can check. An editor that compiles can still point to the wrong route.

| Step | What to ask for | What to inspect |
|---|---|---|
| Frame | Let the operator change the forecast horizon | One setting with a default and validation |
| Ground | Use the installed SDK and the checked-out generator | The actual `updateItemDefinition` signature and the route in the item JSON |
| Bound | Leave app registrations and tenant settings alone | File list and permission diff |
| Review | Show the part that changes on save | Other definition parts survive a round trip |
| Verify | Build, then reopen a saved forecast in a test workspace | The saved value, plus a clear error when the user cannot save |

#### 7.1 Repository guidance: useful, mutable, and versioned

The `.ai/` files explain the platform, project structure, and common tasks. They are guidance, not executable product commands. If an instruction names a command that the repository does not ship, use the actual script or documented API. Appendix C contains the file map and authority order.

#### 7.2 The Copilot agent and the optional community UX MCP

In a client that supports the toolkit's `@fabric` agent, try a request like this:

```text
@fabric Create a Forecast item from HelloWorld. Give it a horizon in days.
Update the manifest pair, product entry, localization, icon and editor route.
Keep the existing permissions. Build locally and show me the package contents.
List the checks that still require my Fabric workspace.
```

The agent can scaffold and wire the item, but the developer still owns the data contract, permission model, and user experience. The optional Fabric UX MCP referenced by the toolkit is community-maintained. Its configuration and review points are in Appendix C.

#### 7.3 What it generates, and keeping it honest

Look for a mistake that a build won't catch. For example, `` `Bearer ${tokenResult}` `` is legal JavaScript, but the SDK returns an object. The header needs `tokenResult.token`. Check the request with a test double, then use a test workspace to confirm the editor opens, saves and handles a denied request. Record which checks actually ran.

### 8. Diagnostics and debugging

The item opens, the spinner disappears and the table is empty. Before changing the query, check whether the browser sent one. A blocked iframe, a rejected token and a valid response with zero rows need different fixes.

#### 8.1 Reading the chain, and the token and manifest boundaries

Open Hello World in the same workspace. If both editors are blank, inspect Dev Server, Dev Gateway and the browser's network permissions. If only Forecast is blank, compare the route in the packaged JSON with the one registered in `App.tsx`. Look for the first failed asset request or JavaScript error.

For a request to your own API, log the validation category on the server without logging the token or personal data. Add this helper to `auth.py` from section 4.2. Keep the issuer, audience and required claims unchanged:

```python
import logging

logger = logging.getLogger("workload.auth")

def record_rejection(exc: jwt.PyJWTError) -> None:
    reason = {
        jwt.ExpiredSignatureError: "expired",
        jwt.InvalidAudienceError: "wrong audience",
        jwt.InvalidIssuerError: "unexpected issuer",
    }.get(type(exc), "invalid token")
    logger.warning("access token rejected: %s", reason)
```

Call `record_rejection(exc)` inside the `except jwt.PyJWTError` block before returning 401. For a 403 from this sample, check `scp` first. In a deployed API, also check the caller's access to the particular item. A browser CORS error may hide the HTTP response altogether.

For a missing item type, inspect the package. `BuildManifestPackage.ps1 -ValidateFiles $true` checks XML against the schemas. It can't tell you whether a user can open the editor. The publishing validator runs later, against a workload already in a tenant. Neither check constitutes Microsoft approval. Appendix E lists the next test for each symptom.

#### 8.2 The Dev Gateway, the iframe boundary, and correlation

Dev Gateway registers the local workload and points Fabric at Dev Server. It does not provide identity. While it is connected, the local workload can take precedence over an uploaded version for the configured workspaces. A blocked browser local-network permission can look like a stopped gateway, so test both before changing application code.

Use the host SDK and keep loading, empty, and error states distinct:

```tsx
if (error) return <MessageBar intent="error">Could not load sites. Check the source and retry.</MessageBar>;
if (!data) return <Spinner label="Loading sites..." />;
if (data.length === 0) return <p>No sites match this filter. Clear it to see all sites.</p>;
return <SiteGrid rows={data} />;
```

Fabric-initiated operations can carry `ActivityId` and `RequestId`. Record them when present. A browser request may carry neither, so give it a local trace ID. Pass that ID to your downstream client if the operation continues in another service:

```python
# Propagate documented Fabric correlation IDs without logging request data.
import logging
from fastapi import Request
from uuid import uuid4

logger = logging.getLogger("workload")

@app.middleware("http")
async def correlate(request: Request, call_next):
    request.state.trace_id = str(uuid4())
    fields = {"trace_id": request.state.trace_id,
              "activity_id": request.headers.get("ActivityId"),
              "request_id": request.headers.get("RequestId")}
    logger.info("request start", extra=fields)
    response = await call_next(request)
    logger.info("request end status=%s", response.status_code, extra=fields)
    response.headers["X-Request-ID"] = request.state.trace_id
    return response
```

### 9. Illustration: GreenGrid

GreenGrid is a fictional vendor. An energy analyst wants to compare five sites without leaving a Fabric workspace. GreenGrid wants to keep its scoring algorithm on its own servers. The interesting decision is which fields the editor sends across that boundary.

The [GreenGrid example](examples/greengrid/README.md) lives alongside this guide. You can run the calculation and render the React table without a Fabric tenant. For a connected test, add the [item manifests and editor](examples/greengrid/README.md#add-the-item-to-the-starter-kit) to the starter kit, then configure the Storage and scoring permissions. The preview calls the Python function locally. It never disables authentication on the service.

#### 9.1 What GreenGrid is

In this version, the editor reads `Files/sites.csv` from the customer's lakehouse. It sends the site ID, name, city, energy use and renewable percentage to GreenGrid's `/score` endpoint. The API returns a score and a tier for each site, along with a portfolio summary.

The original CSV stays in OneLake, but those five fields leave the tenant. Only the two measurements affect the score. In a deployment where site names and locations are sensitive, keep them in the editor and join the scores back by an opaque ID. Document the fields, processing location, retention period and subprocessors for the design you ship.

```mermaid
flowchart LR
    accDescr: The GreenGrid editor reads OneLake site rows, sends selected fields to the scoring API and displays the returned scores.
    OL[("OneLake<br/>customer site data")]
    SA["GreenGrid SaaS<br/>Entra-protected scoring API (Python)"]
    W["GreenGrid workload<br/>the item you build (TypeScript)"]
    R["Scorecard<br/>inside Fabric"]
    OL --> W
    W -->|"approved site fields"| SA
    SA -->|"scores"| W
    W --> R
    style OL fill:#0d8078,stroke:#0a6b62,color:#ffffff
    style SA fill:#8957e5,stroke:#6e40c9,color:#ffffff
    style W fill:#247a47,stroke:#1b6b42,color:#ffffff
    style R fill:#1565c0,stroke:#0d47a1,color:#ffffff
```

Figures 9.1 and 9.2 illustrate two ways to present the results in a Fabric-style shell. They aren't captures of a tenant session. The [local preview](examples/greengrid/preview.cjs) renders the editor's results table, without the portal shell or map.

![GreenGrid demo scorecard for five sites, with a portfolio average of 60 out of 100](assets/greengrid-scorecard.png)

*Figure 9.1 · The GreenGrid demo shows the five sites of the fictional Contoso Energy portfolio.*

From `examples/greengrid`, activate a Python 3.12 virtual environment and run:

```bash
python -m pip install -r requirements-test.txt
python scoring.py
python -m unittest discover
npm ci --ignore-scripts
npm run demo
```

Open `dist/preview.html` and compare the results with the [five CSV rows](examples/greengrid/data/sites.csv). Helsinki scores 80, Lisbon 74, Munich 71, Dublin 56 and Warsaw 19. The average is 60 out of 100. Warsaw uses 880 kWh with a 24 percent renewable share. Its efficiency score is 12, so the weighted score is `0.4 × 12 + 0.6 × 24 = 19.2`, rounded to 19 (Tier C).

#### 9.2 The scoring service, in Python

The [calculation](examples/greengrid/scoring.py) is independent of FastAPI and Entra. The input model accepts up to 100 sites and rejects duplicate IDs so the same plant can't skew the average by appearing twice. Here is the calculation for one site:

```python
# scoring.py (excerpt)
from math import floor

def score_one(site: Site) -> dict:
    efficiency = max(0.0, 100.0 - site.energyKwh / 10.0)
    # Match JavaScript's Math.round for nonnegative scores, including ties.
    green = floor(0.4 * efficiency + 0.6 * site.renewablePct + 0.5)
    tier = "A" if green >= 75 else "B" if green >= 50 else "C"
    tip = ("Increase renewable sourcing" if site.renewablePct < 40
           else "Improve energy efficiency" if efficiency < 50
           else "On track")
    return {**site.model_dump(), "efficiency": floor(efficiency + 0.5),
            "greenScore": green, "tier": tier, "tip": tip}
```

For the [FastAPI service](examples/greengrid/greengrid_saas.py), set `TENANT_ID` to the directory GUID and `API_CLIENT_ID` to the scoring API's client GUID. Expose the delegated `score.run` scope, grant it to the frontend and configure the API to receive v2 access tokens. The [validator](examples/greengrid/auth.py) reads the environment when the application starts. These two routes live inside `create_app`:

```python
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

@app.post("/score", dependencies=[Depends(require_scope("score.run"))])
def score(body: Portfolio) -> dict:
    return score_portfolio(body)
```

For a cross-origin call, set `WORKLOAD_ORIGIN` to the exact origin of the iframe (scheme, host and port), not the Fabric portal. Start the local service with `python -m uvicorn greengrid_saas:create_app --factory --port 8787`. In a second terminal, check the process:

```bash
curl -s http://localhost:8787/health
```

`/health` should return `{"status":"ok"}` even without a token. A POST to `/score` with a valid body but no bearer should return 401. The [service test](examples/greengrid/test_service.py) exercises this without a live token. You can also test individual sites without importing the service:

```python
from scoring import Site, score_one

def test_high_renewable_site_scores_tier_a():
    s = Site(siteId="s1", name="Helsinki DC", city="Helsinki",
             energyKwh=320, renewablePct=88)
    result = score_one(s)
    assert result["greenScore"] == 80
    assert result["tier"] == "A"

def test_low_renewable_site_is_warned():
    s = Site(siteId="s2", name="Warsaw Plant", city="Warsaw",
             energyKwh=880, renewablePct=24)
    result = score_one(s)
    assert result["tier"] == "C"
    assert result["greenScore"] == 19
    assert "renewable" in result["tip"].lower()
```

To package the service, use the [runtime dependencies](examples/greengrid/requirements.txt) and supply the environment at runtime. Pin tested dependency versions, configure health probes and enforce tenant, resource and request limits before deployment.

```dockerfile
# Dockerfile - GreenGrid packages and hosts its own scoring service.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY greengrid_saas.py auth.py scoring.py ./
USER 10001
EXPOSE 8787
CMD ["uvicorn", "greengrid_saas:create_app", "--factory", "--host", "0.0.0.0", "--port", "8787"]
```

#### 9.3 Milestone 1: the workload calls the service

To isolate the API call, use the five sample rows before adding OneLake permissions. Set `serviceUrl` to your service's base URL (`http://localhost:8787` for local testing only) and `scoreScope` to the full delegated scope, for example `api://<api-client-id>/score.run`. Use the actual Application ID URI of your API. The scope string and the v2 token's `aud` claim have different formats.

Here is the scoring half of the [client](examples/greengrid/workload/client.ts), shown as a separate function so you can test it with rows in memory. The full client validates the CSV and selects the five fields before requesting the API token.

```ts
import type { WorkloadClientAPI } from "@ms-fabric/workload-client";

export type SiteRecord = {
  siteId: string; name: string; city: string; energyKwh: number; renewablePct: number;
};
export type ScoredSite = SiteRecord & {
  efficiency: number; greenScore: number; tier: "A" | "B" | "C"; tip: string;
};
export type ScoreResponse = {
  sites: ScoredSite[];
  summary: { totalSites: number; avgScore: number; best: ScoredSite; worst: ScoredSite };
};

export async function scorePortfolio(
  client: WorkloadClientAPI,
  sites: SiteRecord[],
  serviceUrl: string,
  scoreScope: string,
): Promise<ScoreResponse> {
  const tokenResult = await client.auth.acquireFrontendAccessToken({
    scopes: [scoreScope],
  });
  const rows = sites.map(({ siteId, name, city, energyKwh, renewablePct }) =>
    ({ siteId, name, city, energyKwh, renewablePct }));
  const res = await fetch(`${serviceUrl}/score`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${tokenResult.token}`,
    },
    body: JSON.stringify({ sites: rows }),
  });
  if (!res.ok) throw new Error(`GreenGrid SaaS error ${res.status}`);
  return res.json();
}
```

TypeScript doesn't strip extra CSV columns at runtime. The projection above does. The [client tests](examples/greengrid/client.test.cjs) include a row with a comma inside the site name and an extra column that must not reach the service. Run `npm test` to check both requests without signing in.

The [editor](examples/greengrid/workload/GreenGridScorecardEditor.tsx) names the destination before the user clicks **Score sites**. Its click handler runs the following sequence, with state and cancellation details omitted here:

```tsx
async function score() {
  setData(null);
  setMessage("Reading sites and requesting scores...");
  try {
    const result = await loadScorecard(workloadClient, config);
    setMessage(result ? "Scores updated." : "No sites found. Check Files/sites.csv.");
    setData(result);
  } catch {
    setMessage("Check file access and the scoring service.");
  }
}
```

Stop the service and try again. The editor should report a failure rather than show yesterday's score. An empty file should produce the file message without a scoring request. Closing the editor aborts outstanding browser requests. It can't undo processing that has already started on the server.

#### 9.4 Milestones 2 and 3: real data and a native screen

Put `sites.csv` under `Files` in a test lakehouse. Follow the [item registration instructions](examples/greengrid/README.md#add-the-item-to-the-starter-kit). Match the route to the [JSON editor path](examples/greengrid/workload/Manifest/items/GreenGridScorecardItem/GreenGridScorecardItem.json). Use your workspace and lakehouse GUIDs and the publisher's configured API destination.

```tsx
<Route path="/GreenGridScorecardItem-editor/:itemObjectId">
  <GreenGridScorecardEditor workloadClient={workloadClient} config={config} />
</Route>
```

Check that the editor requests the Storage scope for the read, then the GreenGrid scope for scoring. Removing access to the lakehouse should stop the call before any site data reaches the publisher. This design needs neither a remote job nor a lifecycle endpoint.

For a third milestone, you could add a map beside the table using Fabric's theme. A map helps locate the outlier. Keep the score and tier in text so the analyst doesn't need to distinguish red from green.

![A map view of the same scored sites, colored by tier](assets/greengrid-sites-map.png)

*Figure 9.2 · The same five demo sites on a map. Warsaw is the only Tier C site.*

---

## Go to production

> **Key takeaways**
>
> - Disconnect Dev Gateway before testing the hosted release. Otherwise the developer may still be looking at localhost.
> - Host the frontend under a verified domain and separate user delegation, backend application credentials, and managed identities.
> - Treat data sent to publisher-hosted code as a disclosed external boundary. Custom items do not receive sensitivity protection automatically.
> - Build the package with local schema checks, then use the separate publishing validator at the correct stage.

### 10. From developer mode to production

#### 10.1 What changes

Try opening the item from a second machine with no development tooling. Fabric should load it from the HTTPS endpoint in the uploaded manifest. If that machine still needs a local process, the hosted deployment is incomplete.

| Concern | Developer mode | Production |
|---|---|---|
| Delivery to Fabric | Dev Gateway bridges localhost | Fabric loads your hosted URL directly |
| Frontend host | localhost (Dev Server) | Your cloud, HTTPS, on a verified domain |
| Backend identity | Development app and local credentials | Backend app credential for remote flows, managed identity where supported |
| Telemetry | Console and local logs | Monitored service logs with correlation IDs, for example in Application Insights |
| Reaching users | You, in your dev workspace | Upload, activate, assign, or publish across tenants |

The table captures configuration substitutions. It does not cover the design and operational work added by production:

| Change type | Examples | Exit evidence |
|---|---|---|
| Configuration | URLs, domains, CORS, CSP, app IDs, environment values | Reviewed configuration and successful deployment |
| Design | Authorization, tenant isolation, data retention, definition migration, permission evolution | Architecture decision, threat model, compatibility tests |
| Operations | Monitoring, support, incident response, release recovery, capacity and service ownership | Dashboards, alerts, runbooks, support contacts, recovery exercise |

Domain and hosting come first because application registrations and manifest endpoints depend on them. Identity comes next: configure delegated frontend scopes, the backend application and its rotated credential where remote OBO is used, and managed identity for supported service calls. Telemetry and packaging wrap a workload that already runs.

#### 10.2 What to verify across the transition

Check which browser request failed. If the portal can't display the editor, inspect the frontend's framing policy. If the editor opens but the browser blocks a request to your API, inspect the preflight response from that API. A successful preflight doesn't grant access to data. The API must still validate the token and authorize the operation.

Two header settings often decide whether the product works inside Fabric. The frontend host must allow portal framing:

```text
Content-Security-Policy: frame-ancestors https://*.fabric.microsoft.com https://*.powerbi.com;
```

A backend called by that frontend must allow only the required origin and methods:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend.example.com"],   # your verified frontend
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)
```

Treat the header as an example, not a permanent allow-list. Check the current publishing requirements and test item creation under both portal domain families before release.

### 11. Hosting, domain, and identity

#### 11.1 Hosting, the verified domain, and the resource ID

The [general publishing requirements](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-requirements-general) apply to internal and cross-tenant publishing. Host the frontend over HTTPS under a verified custom domain. An `*.onmicrosoft.com` subdomain doesn't qualify. Where the backend resource ID is required, the documented pattern is:

```text
https://<verified-domain>/<frontend>/<backend>/<workload-id>/<optional>
```

The frontend and backend URLs sit below the verified domain, the reply URL matches the frontend host, the redirect URI ends in `/close`, and every endpoint uses HTTPS. For a fictional workload under `contoso.com`:

```text
Resource ID:  https://datafactory.contoso.com/feserver/beserver/Contoso.SalesInsights/1
Frontend:     https://feserver.datafactory.contoso.com
Backend:      https://beserver.datafactory.contoso.com/workload
Redirect URI: https://feserver.datafactory.contoso.com/close
```

The presence of a backend URL in this example doesn't establish that Microsoft will accept a `Remote` submission. The same requirements page currently rules out backend configurations, while the toolkit ships a remote implementation. Confirm support for the intended stage before committing to callbacks. A `FERemote` editor calling an independent SaaS API doesn't declare a remote workload callback.

#### 11.2 User delegation, backend credentials, and managed identities

Production identity is a set of flows, not one credential. The frontend requests delegated resource tokens for the signed-in user. The current remote-hosting reference uses a backend Entra application credential for OBO and service-to-service workload control. That credential stays on the server, belongs in Key Vault or an equivalent secret store, and must be rotated. Public distribution also requires a multitenant setup and verified-publisher prerequisites.

Managed identity remains useful for supported Azure and Fabric API calls made as the publisher service. It does not replace every backend application credential in the remote workload flow. `DefaultAzureCredential` supports developer identity locally and managed identity in Azure:

```python
# backend_identity.py - service access where managed identity is supported.
from azure.identity import DefaultAzureCredential

# DefaultAzureCredential tries a chain. Check which identity wins in each environment.
_credential = DefaultAzureCredential()

def fabric_token() -> str:
    token = _credential.get_token("https://api.fabric.microsoft.com/.default")
    return token.token

def call_fabric(path: str) -> dict:
    import requests
    resp = requests.get(
        f"https://api.fabric.microsoft.com/v1/{path}",
        headers={"Authorization": f"Bearer {fabric_token()}"}, timeout=30,
    )
    resp.raise_for_status()
    return resp.json()
```

Decide whose authority each call needs. A call made for the user uses delegation and, when the backend needs another resource, OBO. A publisher operation may use the backend application or a managed identity where the target API supports it. Document application permissions separately from delegated permissions and do not use a broad service identity as a shortcut around user authorization.

### 12. Security and compliance

#### 12.1 Data boundaries, labels, and publisher responsibility

A workload can read Fabric data in place, but that does not mean all data stays in the tenant. Microsoft warns administrators that workload interactions can send user data and access tokens, including identity information, to the publisher. Any call from the iframe to a publisher API creates that boundary. The publisher must document what crosses it, where processing occurs, how long data is retained, how tenants are isolated, and which subprocessors receive it.

> Trace one real operation. The GreenGrid API receives site fields. A backup notebook writes data to a destination chosen by the operator. These transfers need different permissions and retention policies.

| Risk or boundary | Expected control | Responsible party | Evidence before release |
|---|---|---|---|
| Cross-tenant data mix | Tenant-aware keys, authorization, storage, cache, and tests | Publisher | Isolation test results and architecture record |
| User access to workspace/item data | Resource authorization after token validation | Fabric and publisher | Permission matrix and negative access tests |
| Data sent to publisher | Minimized payload, documented purpose, residency, retention, and subprocessors | Publisher | Data-flow inventory, privacy material, attestation |
| Logs and telemetry | No tokens or customer payloads, controlled retention and access | Publisher | Logging schema, sample records, retention policy |
| Backend credentials | Server-side storage, least privilege, rotation, alerting | Publisher | Secret-store policy and rotation evidence |
| New permissions | Versioned consent change with customer communication | Publisher and customer admin | Permission diff, release notes, consent test |
| Platform incident escalation | Correlation identifiers propagated where available | Fabric and publisher | Trace showing `ActivityId` / `RequestId` propagation |

Microsoft's [additional-workloads warning](https://github.com/MicrosoftDocs/fabric-docs/blob/92d282ec2be7621803b252f430b48406be845027/docs/admin/service-admin-portal-additional-workloads.md#L16-L34) states that sensitivity labels and protection settings, including encryption, are not applied to items created with workloads. The workload still has to respect controls on source data and prevent unauthorized export. It cannot claim that the custom item inherits encryption or DLP behavior without implementing and validating that behavior. The publishing attestation and privacy material must describe what the product provides.

Design for the smallest useful transfer. If a scoring service needs site identifier, energy use, and renewable percentage, send those fields rather than the whole table. Do not write customer rows to logs, shared caches, or analytics stores unless the product contract explicitly requires it and the customer has accepted the residency, retention, and access model.

Current public publishing requirements also include security and privacy assessments, Conditional Access support, SDK-based Entra token acquisition, no third-party cookies, and only essential same-origin HTTP-only cookies after authentication. These are release criteria, not optional polish.

#### 12.2 Secrets, telemetry, monitoring, and support

Nothing sensitive belongs in the frontend bundle or a URL. Store backend credentials in Key Vault or an equivalent server-side store and rotate them. Use managed identity where the target supports it:

```python
# vault_client.py
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

_client = SecretClient(
    vault_url="https://your-vault.vault.azure.net",
    credential=DefaultAzureCredential(),
)

def backend_client_secret() -> str:
    return _client.get_secret("workload-backend-client-secret").value
```

Where Fabric provides `ActivityId` or `RequestId`, carry those values into publisher logs. Application Insights can capture the service telemetry:

```python
# telemetry.py - send traces and metrics to Application Insights.
from azure.monitor.opentelemetry import configure_azure_monitor
import logging
import os

configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)
logger = logging.getLogger("workload")

def record_scoring(site_count: int, activity_id: str | None) -> None:
    logger.info(
        "scored portfolio",
        extra={"site_count": site_count, "activity_id": activity_id},
    )
```

Use the identifiers available on a request to correlate publisher telemetry with Fabric activity. Alert on failed requests, job failures, and authentication errors without logging tokens or customer payloads.

Support remains the publisher's responsibility. Public publishing requires working help and support links, documented contact methods and service expectations, and a livesite contact at GA. Microsoft can investigate platform requests when you provide the relevant request identifiers. It does not operate the publisher's SaaS or customer support process.

### 13. Packaging, validation, and CI/CD

#### 13.1 Package build, schema checks, and publishing validation

A workload is delivered as a `.nupkg`, the NuGet archive format reused for the Fabric manifest package. It contains declarations, assets, and locale files, not the running frontend or backend. Every upload needs a unique version.

Treat a release as a compatibility set, even though its components are deployed through different channels:

| Component | Version source | Delivery | Compatibility evidence |
|---|---|---|---|
| Manifest package | Release tag, `WORKLOAD_VERSION` in `Workload/.env.prod` | `.nupkg` upload | Compare packaged XML and NuGet versions with the tag, check XML/XSD results and record the hash |
| Hosted frontend | Immutable artifact or image digest | Frontend hosting platform | Item smoke tests against target package/backend |
| Hosted backend, if used | Immutable artifact or image digest | Backend hosting platform | API/OBO contract tests and health evidence |
| Linked notebook, if used | Reviewed notebook source and target item ID | Fabric notebook deployment or link | Run history, destination check and schedule ownership |
| Item-definition schema | `schemaVersion` in definition parts | Read/write through item APIs | Migration and backward-compatibility tests |
| Permission set | Entra configuration plus package requirements | Admin consent | Permission diff and consent-path test |

Changing only the package does not roll back a separately deployed frontend or backend. Record all component versions in the release evidence and define which combinations are supported.

Use a clean checkout and prepare `Workload/.env.prod` with the intended application IDs, endpoints, item names and `WORKLOAD_VERSION`. For tag `v1.2.0`, use `WORKLOAD_VERSION=1.2.0`. Run the script directly in PowerShell 7 from the toolkit root so `ValidateFiles` receives a Boolean:

```powershell
./scripts/Build/BuildManifestPackage.ps1 `
  -Environment prod `
  -ValidateFiles $true
```

Review the validation log as well as the exit code. The [pinned XML validator](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/Manifest/ValidationScripts/ManifestValidator.ps1#L42-L47) can print an exception, and the [build script](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L153-L197) doesn't check every native pack exit code. Fail your pipeline on validator errors and verify the archive before upload.

For the separate publishing check, first publish the test workload to a tenant where the validator user can access it. From the parent of the validator checkout, run:

```powershell
cd fabric-extensibility-toolkit-validator/validator
npm install
node index.js --workload-name "Contoso.MyWorkload" --workload-stage "Preview"
```

Appendix B records the validator version, prerequisites, options, and output. A successful self-validation is evidence for the publishing review, not Microsoft approval.

The [source XML](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/Manifest/WorkloadManifest.xml#L1-L4) and `.nuspec` both contain `{{WORKLOAD_VERSION}}`. Comparing a tag to that template would fail even on a correct build. Save this check as `build/verify_version.py` in your project and run it **after** packaging. It expects one new archive and a three-part release version:

```python
# verify_version.py
import os
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

expected = os.environ["RELEASE_VERSION"].removeprefix("v")
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", expected):
    raise SystemExit("Expected a release tag like v1.2.0")

packages = list(Path("build/Manifest").glob("*.nupkg"))
if len(packages) != 1:
    raise SystemExit(f"Expected one new package, found {len(packages)}")

with ZipFile(packages[0]) as package:
    manifest = ET.fromstring(package.read("BE/WorkloadManifest.xml"))
    spec_name, = [p for p in package.namelist() if p.endswith(".nuspec")]
    spec = ET.fromstring(package.read(spec_name))
    workload = manifest.findtext("{*}Workload/{*}Version")
    nuget = spec.findtext("{*}metadata/{*}version")
    if workload != expected or nuget != expected:
        raise SystemExit(f"Tag {expected}, workload {workload}, NuGet {nuget}")
print(f"Verified {packages[0].name}: {expected}")
```

#### 13.2 Automating the pipeline

The pipeline builds the hosted components and package as one compatibility set. This Bicep excerpt shows the hosting shape, not a complete landing zone:

```bicep
// hosting.bicep - publisher hosting, with managed identity for supported service access.
param location string = resourceGroup().location

resource identity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'id-workload-backend'
  location: location
}

resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: 'plan-workload'
  location: location
  sku: { name: 'P1v3' }
}

resource backend 'Microsoft.Web/sites@2023-12-01' = {
  name: 'beserver-yourworkload'
  location: location
  identity: { type: 'UserAssigned', userAssignedIdentities: { '${identity.id}': {} } }
  properties: { serverFarmId: plan.id, httpsOnly: true }
}
```

This build job uses Windows so the pinned pack script can run NuGet directly. It assumes you've committed a tested `Workload/package-lock.json` for `npm ci` and the version checker above. Set the `WORKLOAD_PROD_CONFIG` repository variable to the **non-secret** contents of your production environment file, excluding `WORKLOAD_VERSION`. The job writes that value from the tag. Never put a backend credential in a file the frontend build reads.

Treat the static frontend as a release in its own right. The browser loads it from the publisher's URL, so replacing JavaScript can change what runs even when the `.nupkg` stays the same. Review lockfile changes, run `npm ci` and apply your [npm audit threshold](https://docs.npmjs.com/cli/v11/commands/npm-audit/) to build dependencies as well as runtime code. The example stops on high or critical findings. Review fixes in a pull request rather than changing dependencies during deployment.

[Pin actions to full commit SHAs](https://docs.github.com/en/actions/reference/security/secure-use) and review updates to those pins. Build with read-only repository permissions. Store a digest for the reviewed frontend bundle, verify it in the protected deployment job and promote that same bundle instead of rebuilding it with deployment credentials.

```yaml
# .github/workflows/release.yml
name: release-workload
on:
  push:
    tags: ["v*"]
permissions:
  contents: read
jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v6
        with: { persist-credentials: false }
      - uses: actions/setup-node@249970729cb0ef3589644e2896645e5dc5ba9c38 # v6
        with: { node-version: "22" }
      - uses: actions/setup-python@ece7cb06caefa5fff74198d8649806c4678c61a1 # v6
        with: { python-version: "3.12" }
      - name: Prepare the production configuration
        shell: pwsh
        env:
          CONFIG: ${{ vars.WORKLOAD_PROD_CONFIG }}
        run: |
          if (!$env:CONFIG) { throw 'Missing workload configuration' }
          if ($env:GITHUB_REF_NAME -notmatch '^v[0-9]+\.[0-9]+\.[0-9]+$') { throw 'Invalid tag' }
          $version = $env:GITHUB_REF_NAME.Substring(1)
          @($env:CONFIG, "WORKLOAD_VERSION=$version") | Set-Content Workload/.env.prod -Encoding utf8
      - name: Build frontend
        run: npm ci && npm audit --audit-level=high && npm run build:prod
        working-directory: Workload
      - name: Build package and validate XML/XSD
        shell: pwsh
        run: >
          ./scripts/Build/BuildManifestPackage.ps1
          -Environment prod
          -ValidateFiles $true
      - name: Verify both packaged versions
        run: python build/verify_version.py
        env:
          RELEASE_VERSION: ${{ github.ref_name }}
      - name: Retain the manifest and hosted frontend together
        uses: actions/upload-artifact@b7c566a772e6b6bfb58ed0dc250532a479d7789f # v6
        with:
          name: workload-${{ github.ref_name }}
          if-no-files-found: error
          path: |
            build/Manifest/*.nupkg
            build/Frontend/
```

This job retains build artifacts in GitHub. It doesn't deploy the frontend or upload the workload to Fabric. The Fabric Admin Workloads APIs document [listing workloads](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads/list-workloads) and [listing](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads/list-workload-assignments), [creating](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads/create-workload-assignment) and [deleting](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads/delete-workload-assignment) assignments. These operations each state a maximum of 200 requests per hour and `PrivateLinksUnsupported`. The documentation doesn't specify how the limit is partitioned or expose a package upload operation.

Deploy the hosted files and any backend through your hosting platform. For Azure, use a separate deployment job with a federated identity, `id-token: write` and `azure/login`. Check the hosted URL before uploading the `.nupkg` through the Workloads page in section 15. Automate assignments separately.

| Validation stage | Input | Output | Responsible party | Release evidence |
|---|---|---|---|---|
| Build and local schema checks | Source, release version, manifest package | Frontend/backend artifacts and `.nupkg` | Engineering pipeline | Logs, hashes, version match |
| Item behavior | Deployed services plus development or test package | Verified create/open/save/error flows | Engineering and QA | Test run with item/workspace IDs |
| Publishing validator | Workload published to the target stage | Automated and manual findings | Publisher | Validator report and issue disposition |
| Stage review and activation | Package, evidence, support/compliance material | Selected, Preview, or GA availability | Publisher and Fabric administrators | Approval, activation, assignment, consent record |

### 14. Patterns and anti-patterns

#### 14.1 Patterns that hold up

Before you choose where to run a calculation, compare the same task on the same input. For example, opening yesterday's scorecard and recomputing the whole portfolio are different tasks. The customer pays for different resources in each case.

| Execution path | What the customer consumes | What to measure |
|---|---|---|
| Spark notebook on every refresh | Active Spark compute against shared capacity by default, plus applicable OneLake operations. With [autoscale billing](https://learn.microsoft.com/en-us/fabric/data-engineering/billing-capacity-management-for-spark), Spark compute is billed separately. | Completed runs, compute time, retries and CU seconds or autoscale charges. Use Spark for transformations that justify reading the full input. |
| Direct OneLake preview | No Spark run for the read. [OneLake data operations](https://learn.microsoft.com/en-us/fabric/onelake/onelake-consumption) still consume capacity units (CUs). The browser does the decoding. | Requests, transferred bytes, CU seconds and time to display. Many small files or repeated range requests can erase the saving. |
| Publisher API | The customer still pays for any Fabric reads or writes. The publisher pays for external compute and may charge per call or subscription. | Fabric CU seconds, request size, service latency, API charges and any data transfer costs. Include the cost of producing an extract if the API needs one. |

Use the [Fabric Capacity Metrics app](https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app) to compare attributable CU seconds over matched test windows. Divide by completed user tasks, including the work spent on retries. Track storage, separately billed compute and publisher invoices alongside that figure. CU seconds measure capacity use; they don't translate directly into a saving on a fixed capacity bill.

The same decisions affect how the team maintains the workload:

| Decision | Pattern | Consequence |
|---|---|---|
| Let the data source evolve without rewriting the view | Put data access behind a typed function | Seed, OneLake, and publisher sources can change behind one UI contract |
| Keep item state reviewable and recoverable | Store compact configuration in the item definition and business data in the data plane | Git, migration, and data recovery have separate contracts |
| Preserve identity boundaries | Request a token for the called resource, use OBO only for a downstream resource, and use managed identity only where supported | A bearer cannot drift between audiences or replace item authorization |
| Claim only configured integrations | Validate catalog, jobs, monitoring, Git, deployment, labels, and remote operations separately | Product documentation matches the behavior customers can observe |
| Make failures operable | Provide loading, empty, and error states, then propagate available correlation identifiers | Support can distinguish UI state, transport, identity, and service failures |
| Limit publisher access | Transfer only required fields and document publisher processing | The customer knows which data leaves the tenant, who processes it and for how long |

#### 14.2 Anti-patterns to avoid

| Anti-pattern | Failure it creates |
|---|---|
| Secret in the frontend or URL | Any user or intermediary that can inspect the request can recover it |
| Token sent to the wrong audience | The target rejects it, or an API accepts a bearer it was not designed to trust |
| Service identity used instead of user and item authorization | The backend can cross the caller's intended resource boundary |
| Customer payload written to shared logs or caches | Tenant isolation and retention become harder to prove |
| Built-in integration claimed without configuration and a test | Product documentation promises behavior the item might not provide |
| Local schema check treated as publishing approval | A technically valid package reaches review without satisfying the target stage |
| Package version reused | The upload is rejected and the release cannot be traced cleanly |
| Existing item assumed to match the latest definition schema | Older items fail to open or lose configuration during migration |

---

## Distribute

> **Key takeaways**
>
> - Upload through the Workloads page in OneLake catalog, then activate and assign the workload at tenant, capacity or workspace scope.
> - Users discover workloads in Workload Hub. Microsoft Marketplace lists the commercial offer for public distribution. Neither grants permission to read a lakehouse.
> - The naming form follows the audience: `Org.[Name]` is internal, while `[Publisher].[Workload]` supports cross-tenant publication.
> - Test an upgrade with an existing item and a user who hasn't granted the new permissions.
> - Selected-tenant testing, Preview, and GA are distinct stages with different requirements.

### 15. Make it available in your tenant

#### 15.1 Upload, activation, and assignment

Older instructions refer to the Admin Portal. The [current upload tutorial](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/tutorial-publish-workload) uses **OneLake catalog > Govern > Configurations > Workloads**. Sign in with the appropriate admin rights and disconnect Dev Gateway before testing the published version.

1. On **Publish**, choose **Upload workload** and open a `.nupkg` with a new version number. Check the workload name before confirming it.
2. Select the uploaded version and choose **Add**. Check for **Active in tenant**.
3. Use **Manage my tenant** to review availability and permissions. An administrator with sufficient Entra rights can grant organization-wide consent. Otherwise individual consent may be needed, subject to tenant policy.
4. Assign the workload to the intended workspace, capacity or tenant. Check **New item** as an ordinary user in the target workspace, then check a workspace outside the assignment.

An active version can't be deleted. Deactivate it first. Section 17 covers changing versions without losing access to older items.

#### 15.2 Internal publishing with Org.[Name]

An `Org.[Name]` workload needs no separate workload-name registration and is intended for the publishing tenant. General hosting, identity, manifest, security, and tenant requirements still apply. Assign it only where it is needed rather than enabling it across the organization by default.

For example, a team can publish the [GreenGrid source](examples/greengrid/README.md) and still install the item under `Org.GreenGrid`. Each tenant needs its own configuration, hosted frontend and installation. A public repository and a public Workload Hub listing are separate decisions.

### 16. Publish across tenants: Workload Hub and Microsoft Marketplace

#### 16.1 Selected tenants, Preview, and GA

The publisher confirms the full `[Publisher].[Workload]` name on first upload. That reserves the name permanently in the publishing tenant. Under **Publish > Publish to > Selected tenants**, add up to 20 tenant IDs. The [publishing overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-overview) allows up to ten minutes for the name to propagate. Check the target tenant's setting for unvalidated workloads before assuming publication failed.

| Stage | Audience | Publisher action | Customer or administrator action | Result |
|---|---|---|---|---|
| Internal | Publishing tenant | Upload and activate `Org.[Name]` | Assign it to the intended scope | The item is available inside the organization |
| Selected tenants | Up to 20 nominated tenants | Confirm the workload name and nominate pilot tenants | Enable unvalidated workloads and check access, consent and assignment | Eligible pilot tenants can find the workload |
| Preview | All Fabric tenants, with a Preview indication | Submit the publishing request and evidence | Consent and assign after approval | The workload is publicly discoverable in Preview |
| GA | All Fabric tenants | Submit GA evidence and operating readiness | Consent, assign, and use the supported product | The Preview indication is removed |

Appendix F keeps the exact stage sources and current discrepancies.

The actions are separate:

- **Publish** registers a package version in the publishing tenant.
- **Activate** makes a published version eligible for use.
- **Consent** grants the requested application permissions for the user or organization. It doesn't replace workspace or data permissions.
- **Assign** makes the workload available at the selected tenant, capacity, or workspace scope.

```mermaid
flowchart TB
    accDescr: Internal workloads are activated and assigned in one tenant. Cross-tenant publication progresses through selected tenants, Preview and general availability.
    PKG["Workload package (.nupkg)"]
    subgraph A["Internal path"]
        direction TB
        UP["Workloads page: upload"]
        ACT["Activate and assign"]
        TEN["Tenant / capacity / workspace"]
        UP --> ACT --> TEN
    end
    subgraph B["Cross-tenant path"]
        direction TB
        SELECTED["Up to 20 selected tenants"]
        PREVIEW["Preview"]
        GA["General availability"]
        SELECTED --> PREVIEW --> GA
    end
    OFFER["Microsoft Marketplace<br/>SaaS offer"]
    HUB["Fabric Workload Hub<br/>discovery"]
    PKG --> UP
    PKG --> SELECTED
    OFFER --> PREVIEW
    PREVIEW --> HUB
    GA --> HUB
    style PKG fill:#1565c0,stroke:#0d47a1,color:#ffffff
    style A fill:#fdece0,stroke:#e36209,color:#8a3b00
    style B fill:#efe7fb,stroke:#8957e5,color:#4f2c91
    style UP fill:#b94d00,stroke:#9c4300,color:#ffffff
    style ACT fill:#b94d00,stroke:#9c4300,color:#ffffff
    style TEN fill:#b94d00,stroke:#9c4300,color:#ffffff
    style SELECTED fill:#8957e5,stroke:#6e40c9,color:#ffffff
    style PREVIEW fill:#8957e5,stroke:#6e40c9,color:#ffffff
    style GA fill:#8957e5,stroke:#6e40c9,color:#ffffff
    style OFFER fill:#0d8078,stroke:#0a6b62,color:#ffffff
    style HUB fill:#1565c0,stroke:#0d47a1,color:#ffffff
```

Selected tenants let the publisher test installation, consent, onboarding, support, and real customer boundaries before public distribution.

#### 16.2 Publishing requirements, commerce, and support

Customers can discover a workload in Workload Hub. Administrators control its availability in Fabric. For Preview and GA, the [workload requirements](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-requirements-workload) also call for a published Marketplace offer, a working license link and a consistent publisher name. For a SaaS product, prepare the offer in Partner Center even if you handle billing yourself.

The current [SaaS listing options](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/plan-saas-offer) are **Contact me**, **Free trial**, **Get it now (Free)**, and **Sell through Microsoft**. Only the transactable option uses Microsoft-facilitated billing. Existing licensing or publisher-managed sales can use a nontransactable listing, but the Marketplace offer remains part of the public Fabric publishing requirements.

Try the installation with two accounts. An existing customer should be able to link a paid subscription without buying it again. A new customer needs to know what they can try, when billing starts and who can approve the purchase. In both cases, check the service entitlement independently of the user's workspace role.

The [monetization guide](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/how-to-monetize-workload) covers external billing as well as Marketplace billing. The toolkit doesn't implement either for you. Microsoft co-sell has separate [eligibility requirements](https://learn.microsoft.com/en-us/partner-center/referrals/co-sell-requirements).

Prepare support and privacy materials and verify the publisher identity. Check trial requirements at the workload and item levels separately (Appendix F). If Microsoft handles the transaction, see the fulfillment webhook example in Appendix D.

#### 16.3 Choosing a path

First apply the product-fit criteria from section 1.3. If a workload is justified, choose distribution according to audience and operating commitment:

| Path | Choose it when | Durable cost | Hard-to-change decision |
|---|---|---|---|
| Internal `Org.[Name]` | One organization needs the item and public discovery adds no value | Tenant administration, compatibility, support | Later migration to a publisher identity |
| Selected tenants | The publisher needs real customer validation before a public program | Multitenant operations, consent, support, customer onboarding | Full workload name and publishing tenant |
| Preview | Product, support, security evidence, and Marketplace setup are ready for a broader audience | Review findings, Marketplace operations, public support | Public product and permission contract |
| GA | The service can sustain production customers and livesite obligations | Ongoing compatibility, support, commerce, monitoring, incident response | Long-lived item types, migrations, and deprecation policy |

For a cross-tenant pilot, have a customer install the workload without a developer on the call. Note where they stop, who resolves the problem and whether they come back for the next run. Compare the result with the baseline in section 1.1 before expanding the rollout. Show the customer the measurements from section 14 at their expected refresh frequency. State which costs land on their Fabric capacity and which appear on your invoice.

### 17. The post-publish lifecycle

#### 17.1 Updates, migration, and deprecation

Package versions and definition versions change independently. Suppose a forecast created in section 6 now needs a `source` field. Migrate a copy, preserve the user's horizon and reject versions the reader doesn't understand. Don't overwrite the stored part until the migration succeeds:

```python
# migrate.py - bring an item definition forward across versions on load.
def migrate(definition: dict) -> dict:
    version = definition.get("schemaVersion", 1)
    if type(version) is not int or version not in (1, 2):
        raise ValueError("Unsupported forecast definition version")
    updated = definition.copy()
    if version == 1:
        updated.setdefault("source", "item" if updated.get("sourceItemId") else "seed")
        updated["schemaVersion"] = 2
    return updated
```

Retiring a version or item type is a managed step. Existing items still need to open or migrate, and an active workload version must be deactivated before deletion. Keep customer data separate from the definition so a frontend release does not become the only way to recover it.

#### 17.2 Monitoring, consent, rollback, and feature flags

Telemetry can measure adoption and failures without collecting customer payloads. A release that adds permissions changes the tenant consent contract, so explain the change before administrators are asked to approve it.

For a tenant installation, [changing the active version](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/tutorial-publish-workload#update-a-workload) and uploading another package are different operations. If the earlier version is still available and compatible, check whether you can select it under **Add > Edit**. A fresh upload always needs a new version. If you can't reactivate the earlier one, ship the known-good behavior under a new number.

Switching manifests won't restore a changed frontend at the same URL, revert a notebook or undo a saved definition migration. Rehearse recovery with an item saved by the newer editor. If the older reader rejects it, keep the compatible reader and disable the affected feature while you fix the release.

### 18. Recap and next steps

Return to the recovery plan from the opening example. A successful copy tells you the notebook ran. The more useful pilot is to ask another operator to reopen the plan and restore a small selection into a test workspace. Record what they needed from the developer and what they could verify on their own.

Run the same exercise for your product. Pick a task the customer will repeat, agree on what counts as success and decide who will support the second run.

| Role | Next action | Use |
|---|---|---|
| Product owner / ISV or SDC lead | Name the target customer, problem, pilot, value signal, and intended commercial path | Sections 1 and 16 |
| Architect / security lead | Approve the boundary, identity, data-transfer, and evidence models | Sections 2, 4, 11, and 12 |
| Developer | Follow the Fast track and record the first successful and failed item flows | Sections 0, 2, 5, 6, 8, and 9 |
| Release engineer | Define the release version source, component compatibility set, and validation evidence | Sections 10, 13, and 17 |
| Publisher / operations owner | Prepare assignment, consent, support, Marketplace, monitoring, and recovery processes | Sections 15 through 17 and Appendices E through G |

---

## Appendices

### Appendix A: Manifest package reference

| File | Scope | Review before release |
|---|---|---|
| `WorkloadManifest.xml` | Workload identity, version, hosting mode, Entra applications, service endpoints | Workload name, schema, app IDs, URLs, version |
| `Product.json` | Product presentation, support, privacy, terms, certification, license links | Working URLs, publisher metadata, localization |
| `{Item}.xml` | Platform definition for one item type | Item name, capabilities, jobs, lifecycle, catalog integration |
| `{Item}.json` | Frontend presentation and behavior for the same item type | Editor route, create experience, settings, operations |

Source-to-package map:

| Source input | Built package location | Packaging note |
|---|---|---|
| `WorkloadManifest.xml` | `BE/WorkloadManifest.xml` | Workload-level XML |
| `items/<Item>/<Item>.xml` | `BE/<Item>.xml` | Selected item XML files are flattened |
| `Product.json` | `FE/Product.json` | Product and support metadata |
| `items/<Item>/<Item>.json` | `FE/<Item>.json` | Selected item JSON files are flattened |
| `assets/images`, `assets/locales` | `FE/assets/...` | Only packaged assets and locale material |
| XSDs and `ManifestPackage.nuspec` | Build input and NuGet metadata | Not hosted application code |
| Frontend bundle, backend code, environment files, business data, item-instance definitions | Not included | Deploy or store through their own runtime and data-plane paths |

[Manifest package limits](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/manifest-overview):

| Package limit | Maximum |
|---|---:|
| Item types | 10 |
| Package size | 20 MB |
| Packaged assets | 15 |
| Size per asset | 1.5 MB |
| `Product.json` | 50 KB |

Check for missing or unreferenced images. The manifest overview describes localized resources under assets but lists only `.jpeg`, `.jpg` and `.png` as permitted files there. The toolkit also [ships translation JSON](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/Manifest/assets/locales/en-US/translations.json) and packages the assets directory. Keep the locale files and verify the actual archive against the target stage. Don't assume all JSON files qualify as image assets.

Other limits and recommendations:

| Area | Current value | Qualification and source |
|---|---|---|
| Workload name | Up to 32 characters in the `WorkloadId` portion | [Manifest naming rule](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/manifest-workload). Applies to both `Org.` and publisher-prefixed names |
| Item manifest filenames | At most 32 English alphanumeric or hyphen characters, unique in the package | [Manifest package limits](https://github.com/MicrosoftDocs/fabric-docs/blob/76887dfc1fd1aab5b6ce571bcddc60d009f5f551/docs/extensibility-toolkit/manifest-overview.md#L43-L55) |
| OneLake Catalog categories | Maximum two per item | [Catalog configuration](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/how-to-integrate-with-onelake-catalog.md#L26-L50) |
| Item-definition files | Guidance says a reasonable number, up to five | [Definition guidance](https://github.com/MicrosoftDocs/fabric-docs/blob/ae59e7adae05c1a99d9c4a9505e382d774859bd0/docs/extensibility-toolkit/how-to-store-item-definition.md#L35-L43). Not documented as a hard API threshold |
| Publisher hosting | Publishing text requires a 99.9 percent uptime SLA and page load under three seconds | [General requirements](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/publishing-requirements-general.md#L98-L105). Measurement method is not specified |
| Lifecycle response | Thirty seconds recommended | [Lifecycle endpoint guidance](https://github.com/MicrosoftDocs/fabric-docs/blob/a7bd3bc889b21e925ab40fd9206cd6a7d89a49e3/docs/extensibility-toolkit/how-to-enable-remote-item-lifecycle.md#L199-L209). Not stated as a hard timeout |

Use `Org.[Name]` for the publishing tenant. Use `[Publisher].[Workload]` for selected tenants, Preview and GA. Confirming the first publisher-named upload permanently reserves the full workload name in the publishing tenant.

Capability matrix:

| Capability | Mechanism or declaration | Publisher work | Conditions and limits | Source | Implementation section |
|---|---|---|---|---|---|
| Workspace item and permissions | Workload/item manifests plus Fabric item APIs | Define the item type and test authorization | Does not imply every built-in integration | [Architecture](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/architecture) | 2.2, 6.1 |
| OneLake Catalog | `oneLakeCatalogCategory` and separate `supportedInDatahubL1` flag | Select accurate categories and test both discovery surfaces | At least one category is required for catalog appearance. Maximum two categories | [Catalog configuration](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/how-to-integrate-with-onelake-catalog.md#L15-L63) | 2.2, 6.3 |
| Item definitions, Git, deployment | Human-readable definition parts | Define schema, serialization, compatibility, and migrations | Guidance says a reasonable number of files, up to five. It is not documented as an enforced API quota | [Definition structure and Git](https://github.com/MicrosoftDocs/fabric-docs/blob/ae59e7adae05c1a99d9c4a9505e382d774859bd0/docs/extensibility-toolkit/how-to-store-item-definition.md#L35-L60) | 2.2, 6.1, 6.2, 17 |
| Notebook run | Fabric REST call for a notebook item | Check the target ID, permissions and destination, then track the run | The notebook owns the job. No remote scheduler declaration on the custom item | [Item jobs](https://learn.microsoft.com/en-us/rest/api/fabric/core/job-scheduler/run-on-demand-item-job) | 6.3 |
| Custom remote job | `<JobScheduler>` plus publisher endpoint | Execute jobs and implement status, cancel, retry or detail paths | Fabric schedules and monitors. The publisher runs the job. Deduplication is not a concurrency quota | [Remote jobs](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/how-to-enable-remote-jobs.md#L27-L77) | 6.3 |
| Monitoring | Configured jobs plus optional `supportedInMonitoringHub`, `itemJobActionConfig`, handlers, and Recent Runs settings | Verify base listing, filters, actions, and Recent Runs separately | Configured jobs appear in Monitoring Hub. The extra integrations require their own declarations and handlers | [Monitoring and actions](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/how-to-enable-remote-jobs.md#L169-L221), [Recent Runs](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/how-to-enable-remote-jobs.md#L241-L271) | 6.3 |
| Item lifecycle | Remote lifecycle declarations and endpoint | Handle create/update, soft delete, hard delete, and restore | Delete may lack a subject token and cannot be blocked. Enabling `OnDelete` also requires restore handling | [Lifecycle behavior](https://github.com/MicrosoftDocs/fabric-docs/blob/a7bd3bc889b21e925ab40fd9206cd6a7d89a49e3/docs/extensibility-toolkit/how-to-enable-remote-item-lifecycle.md#L59-L101), [restore requirement](https://github.com/MicrosoftDocs/fabric-docs/blob/a7bd3bc889b21e925ab40fd9206cd6a7d89a49e3/docs/extensibility-toolkit/how-to-enable-remote-item-lifecycle.md#L175-L197) | 6.3, 17 |
| Remote backend/endpoints | Remote hosting configuration and Entra backend app | Implement `SubjectAndAppToken1.0`, operation authorization, availability, and support | Lifecycle REST contracts are published. Generic remote-endpoint material and official job-route samples remain inconsistent, so validate the target stage | [Remote authentication](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-remote), [incomplete endpoint specification](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/how-to-enable-remote-endpoint.md#L31-L50) | 2.1, 4, 11 |
| Sensitivity labels and protection | Source-data policy plus publisher controls and attestation | Prevent unauthorized transfer and document the behavior the product provides | Microsoft states that sensitivity labels and protection settings, including encryption, are not applied to items created with workloads | [Additional-workloads warning](https://github.com/MicrosoftDocs/fabric-docs/blob/92d282ec2be7621803b252f430b48406be845027/docs/admin/service-admin-portal-additional-workloads.md#L16-L34) | 12 |

### Appendix B: Setup, development, package, and validator commands

These commands match the revisions in Appendix F. Run the `.ps1` files directly in PowerShell 7 from the indicated directories. Passing a Boolean across a new `pwsh` process can turn it into a string.

| Developer task and directory | Command | What to check |
|---|---|---|
| Configure the app and workspace in `scripts/Setup` | `./SetupWorkload.ps1 -WorkloadName "Org.YourWorkload"` | With app registration and development rights, check the generated environment, workspace and package. [Parameters](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SetupWorkload.ps1#L39-L61): `WorkloadName`, `WorkloadDisplayName`, `FrontendAppId`, `BackendAppId`, `DevWorkspaceId`, Boolean `Force`, `WorkloadVersion`. |
| Alternative setup from the toolkit root | `./scripts/Setup/Setup.ps1` | The [compatibility wrapper](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/Setup.ps1#L1-L32) forwards setup parameters. Run one setup path, not both. |
| Copy an item in `scripts/Setup` | `./CreateNewItem.ps1 -ItemName Forecast -srcItemName HelloWorld` | `ItemName` is required. `srcItemName` [defaults to HelloWorld](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/CreateNewItem.ps1#L1-L20). Check the icon and complete the registration in section 6.1. |
| Serve the frontend in `scripts/Run` | `./StartDevServer.ps1` | Check that the [server](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Run/StartDevServer.ps1#L1-L20) serves the SPA, assets and local manifest endpoints with your generated environment. |
| Register locally in `scripts/Run` (second terminal) | `./StartDevGateway.ps1` | The gateway [rebuilds the dev manifest](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Run/StartDevGateway.ps1#L1-L16). `InteractiveLogin` defaults to `$true`. On [Linux](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Run/StartDevGateway.ps1#L33-L82) use `-InteractiveLogin $false` and sign in with Azure CLI. |

The [last setup call](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SetupWorkload.ps1#L287-L294) passes `-Force` to a [build script](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L1-L14) with no such parameter. With this simple `param` block PowerShell leaves the extra arguments in `$args`. They don't force a rebuild or prove setup failed. Inspect `build/Manifest/` instead.

For remote hosting, review [SwitchToRemoteHosting.ps1](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SwitchToRemoteHosting.ps1#L43-L82) in `scripts/Setup` before running it. Its parameters are `WorkloadRoot`, `BackendAppId`, `BackendAudience`, `BackendUrl`, `TenantId`, `EnableOneLakeLogging`, `BackendClientSecret` and the `Force` switch. At this pin it writes a backend secret to `.env.dev` and `.env.test` and migrates only `HelloWorldItem.xml`. Keep those files local, exclude secrets from browser builds and review every other item yourself.

For a release, run `./scripts/Build/BuildManifestPackage.ps1 -Environment prod -ValidateFiles $true` from the toolkit root. The defaults are `dev` and `$false`. Check the [selected files and validation output](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L41-L205), verify both versions as in section 13, then upload on the Workloads page. The Admin APIs list workloads and manage assignments.

For publishing validation, use Node.js 20 or later, Chrome or Chromium and a user who can access the published workload in the signed-in tenant. In `fabric-extensibility-toolkit-validator/validator`, run `npm install` and the command in section 13.1. Use `Preview` or `GeneralAvailability` as the [stage](https://github.com/microsoft/fabric-extensibility-toolkit-validator/blob/78e17c385ad182f4a293dcab02c2eaa50aa7b361/validator/orchestrators/validation_stage.js#L34-L47). The CLI also accepts `--print-testcases`, `--skipInteractiveTests`, `--skipPassedTests` and `--skipUpdates`. Keep the results from `Results/<workload>/<stage>/<validation-id>/` and record any skipped checks.

### Appendix C: AI guidance reference

| Source | Purpose | Authority level |
|---|---|---|
| Microsoft Learn | Current platform behavior and publishing requirements | Product authority |
| Repository scripts and installed SDK types | Commands and APIs present in the checked-out version | Executable truth for that version |
| `.ai/context` and `.ai/commands` | Repository knowledge and task procedures | Useful guidance, may become stale |
| `copilot-instructions.md`, scoped instructions, `@fabric` | Copilot-specific routing and conventions | Host-specific guidance |
| Community UX MCP referenced by the toolkit | Optional retrieval over UX material | Community dependency, review before use |

Repository guidance map:

```text
.ai/
├── context/
│   ├── fabric.md
│   └── fabric-workload.md
└── commands/
    ├── item/
    └── workload/
```

The optional community UX MCP needs a locally reviewed command and dependency set before it is enabled:

```json
{
  "mcpServers": {
    "fabric-ux-community": {
      "command": "<command from the reviewed community repository>",
      "args": []
    }
  }
}
```

Apply the same four gates to every agent-authored change:

1. **SDK:** the method and type exist.
2. **Manifests:** all package declarations agree.
3. **Build:** the real scripts succeed.
4. **Runtime:** the item opens in Fabric with the intended identity and failure behavior.

### Appendix D: Python service reference

| Example and location | Dependencies | Demonstrates | Production work still required |
|---|---|---|---|
| `auth.py`, section 4.2 | FastAPI, PyJWT, Entra JWKS | Signature, issuer, version, audience, scope | Multitenant issuer policy, resource authorization, key cache, telemetry |
| `onelake.py`, section 6.2 | `requests`, `pandas`, acquired OneLake token | Read with a resource token | OBO acquisition, streaming, retries, large files |
| `jobs.py`, section 6.3 | FastAPI background task | Long-running execution shape | Fabric remote-job contract, durable state, cancellation, scale |
| `greengrid_saas.py`, section 9.2 | FastAPI, Pydantic, `auth.py` | Entra-protected publisher API | Tenant isolation, rate limits, threat model, operational controls |
| `backend_identity.py`, section 11.2 | `azure-identity` | Managed identity for a supported target API | RBAC, resource scopes, environment policy |
| `vault_client.py`, section 12.2 | `azure-identity`, `azure-keyvault-secrets` | Server-side Key Vault access | Rotation, alerting, break-glass process |
| `telemetry.py`, section 12.2 | `azure-monitor-opentelemetry` | Correlated publisher telemetry | Sampling, retention, privacy, customer-facing monitoring |
| `verify_version.py`, section 13.1 | Python standard library, release tag and `.nupkg` | Checks the manifest and NuGet versions inside the archive | Artifact integrity and component compatibility record |
| `migrate.py`, section 17.1 | Definition decoder/encoder | Definition schema migration | Backups, idempotency, failure recovery, compatibility tests |
| Marketplace webhook, Appendix D | FastAPI, Marketplace token validation and fulfillment client | Subscription-event dispatch | Fulfillment v2, retries, idempotency, 24/7 operations |

#### Marketplace webhook example

For a transactable offer, first check how the plan activates. In the standard flow the publisher resolves the purchase token, provisions the account and [activates the subscription](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/pc-saas-fulfillment-subscription-api). With auto activation, Microsoft activates the plan at purchase and sends a `Subscribe` notification instead.

The [webhook contract](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/pc-saas-fulfillment-webhook) requires you to validate the caller and verify the operation with Microsoft before acting. This excerpt shows dispatch. The identity, [Get Operation](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/pc-saas-fulfillment-operations-api) and storage helpers are application code you must supply.

```python
# marketplace_webhook.py: dispatch only
from fastapi import FastAPI, Header, HTTPException, Request

app = FastAPI()

@app.post("/marketplace/webhook")
async def webhook(
    request: Request,
    authorization: str = Header(default=""),
) -> dict:
    if not validate_marketplace_token(authorization):
        raise HTTPException(401, "Invalid Marketplace token")
    event = await request.json()
    operation = await get_operation(event["subscriptionId"], event["id"])
    if not matches_offer_and_operation(event, operation):
        raise HTTPException(400, "Unexpected Marketplace operation")
    # Persist once per subscription and operation ID, even on redelivery.
    await record_for_fulfillment(operation)
    return {"status": "accepted"}
```

HTTP 200 acknowledges receipt. It doesn't complete a plan or quantity change. The webhook table gives `ChangePlan` and `ChangeQuantity` a ten-second response window before automatic acceptance. Handle the Operations API response within that window, not on a slow batch queue. Reconcile `Suspend`, `Reinstate`, `Renew` and `Unsubscribe` against subscription state. A suspension can be reversed; don't delete customer data on receipt.

### Appendix E: Release and compliance checklist, diagnostics quick reference

Release sign-off:

| Control | Responsible | Expected evidence | Status |
|---|---|---|---|
| Distribution name and publishing tenant match the intended path | Product owner / publisher | Naming decision and tenant record | [ ] |
| Frontend/backend use HTTPS under the verified domain | Platform engineering | DNS, certificate, and endpoint evidence | [ ] |
| Fabric and Power BI portal framing works | Frontend / QA | Test results from both portal families | [ ] |
| Delegation, audiences, OBO, backend credentials, and managed identities are separated | Identity / security | Identity-flow diagram and permission matrix | [ ] |
| Definition parts are small, readable, and free of secrets/customer data | Item owner | Definition sample and schema review | [ ] |
| Publisher data transfers have residency, retention, isolation, and subprocessor evidence | Security / privacy | Data-flow inventory, privacy material, attestation | [ ] |
| Package limits and support/privacy/terms/certification/license links pass | Release owner | Package report and link check | [ ] |
| Package version matches the release source and local XML/XSD checks pass | Release engineering | Version check, logs, artifact hash | [ ] |
| Item behavior passes in Fabric | Engineering / QA | Create, open, save, error, and migration test record | [ ] |
| Public Preview or GA submission passes the separate publishing validator | Publisher | Validator report and resolution of findings | [ ] |
| Activation, assignment, consent, monitoring, support, and recovery are exercised | Operations / publisher | Runbooks and exercise records | [ ] |

Diagnostics quick reference:

| Symptom | Plausible causes | First discriminating test | Expected observation | Next step |
|---|---|---|---|---|
| Workload does not appear | Tenant setting, capacity, assignment, registration, Dev Gateway | Check published/assigned state separately from local registration | One missing state identifies the administration boundary | Correct that state, then reload the discovery surface |
| Blank iframe | Local Network Access, DNS/TLS, CSP, route, asset load, JavaScript failure | Inspect iframe request and browser console | Failed network request or first runtime error identifies the next boundary | Fix network/policy first, then route or code |
| 401 from publisher API | Missing bearer or invalid signature, issuer, version, audience or expiry | Log the failed category without token contents | The request fails authentication | Check the target API and token contract |
| 403 from publisher API | Missing delegated scope or denied access to this item | Check the granted scope and the user's resource permissions separately | Caller authenticated, operation denied | Request the necessary consent or correct the item policy |
| 401 from Fabric or OneLake | Token requested for the wrong resource, missing scope, failed OBO | Compare token audience/scopes with the called endpoint | Audience mismatch or downstream denial becomes visible | Request the correct resource token or fix permissions |
| Item shows no data | Valid empty response, failed request, stale component state, wrong source item/path | Inspect HTTP status/body and UI state transition | Distinguishes empty data from transport or rendering failure | Follow data, authorization, or UI branch |
| Job never starts | Missing scheduler declaration, endpoint resolution, remote authentication, queue failure | Check whether Fabric called the publisher endpoint | Callback absent points to manifest or endpoint. Callback present points to service | Continue at the identified side |
| Wrong version appears | Local precedence, inactive version, different assignment, cache | Disconnect Dev Gateway and inspect active version/assignment | Version source becomes identifiable | Correct activation/assignment or local session |
| Publishing review fails | Validator finding, missing evidence, broken support link, offer/publisher mismatch | Map each finding to its requirement and evidence owner | Each finding has a reproducible rule or an explicit open question | Fix, document, or escalate the specific rule |

### Appendix F: Glossary and resources

#### Reference record

| Field | Recorded value |
|---|---|
| Toolkit repository | `microsoft/fabric-extensibility-toolkit` |
| Pinned commit | [`dacab1b391d03010ba61a0446126d05515c487f0`](https://github.com/microsoft/fabric-extensibility-toolkit/commit/dacab1b391d03010ba61a0446126d05515c487f0) |
| Latest observed tag | `v2026.03` at commit [`fbdc891e83d14fbfefd4f7e7e27194fd97f153ed`](https://github.com/microsoft/fabric-extensibility-toolkit/commit/fbdc891e83d14fbfefd4f7e7e27194fd97f153ed), five commits behind the implementation pin |
| Frontend SDK | The starter [declares `^3.1.1`](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/package.json#L5-L20) without a lockfile. The [GreenGrid package](examples/greengrid/package.json) pins 3.1.1 for the client examples. |
| Recovery plan | The [notebook pattern in section 6.3](#63-remote-jobs-lifecycle-events-and-other-capabilities) describes FabricPRA. It illustrates a design choice; it isn't a second project you need to install. |
| GreenGrid | [Run the example](examples/greengrid/README.md) with the [input CSV](examples/greengrid/data/sites.csv), [Python scoring function](examples/greengrid/scoring.py), [API](examples/greengrid/greengrid_saas.py), [item declaration](examples/greengrid/workload/Manifest/items/GreenGridScorecardItem/GreenGridScorecardItem.xml) and [React editor](examples/greengrid/workload/GreenGridScorecardEditor.tsx). |
| Publishing validator | Tag `v2025.12.1`, commit [`78e17c385ad182f4a293dcab02c2eaa50aa7b361`](https://github.com/microsoft/fabric-extensibility-toolkit-validator/commit/78e17c385ad182f4a293dcab02c2eaa50aa7b361). Source-inspected, not run |
| Technical verification | December 23, 2026: toolkit and validator revisions, SDK contracts, sample implementations, setup, packaging and publishing guidance. Earlier source comparisons retain their dates below. |
| Editorial revision | December 23, 2026 |
| Scope checked | Source inspection, local examples, Markdown structure, links, diagrams, HTML and PDF. The [review log](review-log.md) separates those checks from live deployment. |
| Scope not executed | Fabric tenant setup, remote endpoint calls, package upload, publishing validator, consent or assignment, and Marketplace fulfillment |

#### Provenance register

| Rule | Scope | Exact source | Version or date | Status | Documentary decision |
|---|---|---|---|---|---|
| New projects use Extensibility Toolkit terminology | Product naming | [Toolkit overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/extensibility-toolkit-overview), [pinned README](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/README.md#L1-L6) | Commit `dacab1b...`, checked Sep. 17, 2026 | Established | Use Extensibility Toolkit. Refer to WDK only for legacy or still-current pages |
| `acquireFrontendAccessToken` returns an object whose bearer is in `token` | Frontend SDK examples | [Declared interface](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/authentication-javascript-api.md#L17-L28), [toolkit return type](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/app/controller/AuthenticationController.ts#L1-L13), [toolkit usage](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/Workload/app/playground/ClientSDKPlayground/ApiAuthenticationFrontend.tsx#L33-L38) | Declared range `^3.1.1`, no resolved lock | Established | Use `tokenResult.token`. Do not copy stale `acquireAccessToken` examples |
| v2 custom-API `aud` is the API client ID. v1 rules differ | Publisher API validation | [Entra access-token claims](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference) | Checked Sep. 17, 2026 | Established, scenario-dependent | Keep the teaching validator single-tenant and v2-specific. State the v1 distinction |
| Fabric-initiated remote calls use `SubjectAndAppToken1.0` | Jobs and lifecycle endpoints | [Remote authentication](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-remote) | Checked Sep. 17, 2026 | Established | Do not apply this contract to browser calls into a publisher API |
| Remote hosting exists in the tagged toolkit, while general publishing text remains narrower | Hosting and publication | [v2026.03 release notes](https://github.com/microsoft/fabric-extensibility-toolkit/blob/fbdc891e83d14fbfefd4f7e7e27194fd97f153ed/docs/ReleaseNotes/2026/v2026.03.md#L3-L16), [general requirements](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/publishing-requirements-general.md#L113-L122) | Tag `v2026.03`, checked Sep. 17, 2026 | First-party inconsistency | Describe the current architecture and require target-stage confirmation before a publication promise |
| The package contains manifest material under `BE` and `FE`, not the hosted application binaries | Package output | [Manifest overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/manifest-overview) | Checked Sep. 17, 2026 | Established | Show source and built-package trees separately |
| An item definition is control-plane state, separate from business data | Item persistence and ALM | [Store an item definition](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/how-to-store-item-definition) | Checked Sep. 17, 2026 | Established | Keep compact text parts in the definition and place business data in OneLake or an explicit publisher store |
| `SetupWorkload.ps1` configures development. `Setup.ps1` is a compatibility wrapper | Local setup | [Wrapper](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/Setup.ps1#L1-L32), [parameters](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SetupWorkload.ps1#L39-L61), [final build call](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SetupWorkload.ps1#L287-L294) | Commit `dacab1b...` | Source inspection only | Use one setup path. Check the generated environment and package separately. |
| Selected tenants, Preview, and GA are distinct distribution stages | Distribution and naming | [Publishing overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-overview) | Checked Sep. 17, 2026 | Current platform behavior | Keep actor, prerequisite, validation, and result separate for each stage |
| Trial requirements depend on what is being evaluated | Public publication | [Item sample or trial](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/publishing-requirements-item.md#L936-L944), [legacy workload trial](https://github.com/MicrosoftDocs/fabric-docs/blob/fb19ffac3f53b90a7da31cebb045bfe066e05ff9/docs/workload-development-kit/publish-workload-requirements.md#L31-L38), [legacy trial UX](https://github.com/MicrosoftDocs/fabric-docs/blob/fb19ffac3f53b90a7da31cebb045bfe066e05ff9/docs/workload-development-kit/publish-workload-requirements.md#L65-L73) | Reviewed Dec. 23, 2026 | Different scopes | Check the workload offer, trial UX and item sample separately. Ask the publishing team which checks apply to the stage. |
| Publishing self-validation uses the separate validator repository | Publication evidence | [Validator README](https://github.com/microsoft/fabric-extensibility-toolkit-validator/blob/78e17c385ad182f4a293dcab02c2eaa50aa7b361/README.md#L39-L106), [CLI options](https://github.com/microsoft/fabric-extensibility-toolkit-validator/blob/78e17c385ad182f4a293dcab02c2eaa50aa7b361/validator/index.js#L41-L82) | Tag `v2025.12.1` | Source contract established, execution not performed | Use canonical `Preview` or `GeneralAvailability` and retain the generated evidence. Do not present self-validation as Microsoft approval |
| Public Admin Workloads APIs list and assign but do not document package upload | Release automation | [Admin Workloads API](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads), [upload tutorial](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/tutorial-publish-workload) | Checked Dec. 23, 2026 | Documented operations | Upload on the Workloads page under OneLake catalog > Govern > Configurations |

#### Differences between first-party sources

| Conflict | Exact evidence | Practical decision |
|---|---|---|
| The authentication page defines `acquireFrontendAccessToken` and `AccessToken.token`, then later uses stale `acquireAccessToken` and `expiresOn` examples | [Declared API](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/authentication-javascript-api.md#L17-L28), [stale call](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/authentication-javascript-api.md#L199-L214), [undeclared expiry](https://github.com/MicrosoftDocs/fabric-docs/blob/5156dc524b5f03f820d4d6b55aa69caeded0cce5/docs/extensibility-toolkit/authentication-javascript-api.md#L239-L250) | Follow the declared interface and pinned toolkit usage: `acquireFrontendAccessToken(...).token` |
| Entra's version-specific claims reference says v2 `aud` is the client ID, while a broader article says APIs must accept an App ID URI | [Claims reference](https://github.com/MicrosoftDocs/entra-docs/blob/d22109cb4be37407375d2d7efd44066f411cf351/docs/identity-platform/access-token-claims-reference.md#L42-L46), [broader sentence](https://github.com/MicrosoftDocs/entra-docs/blob/5389cde10e56c2d65e380e7e047f702d2a940ee0/docs/identity-platform/access-tokens.md#L70-L87) | Use the version-specific rule: v2 client ID, v1 client ID or resource URI |
| One remote-auth sample reads `ms-client-tenant-id`, while lifecycle docs, REST contracts, and toolkit code use `x-ms-client-tenant-id` | [Remote sample](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/authentication-remote.md#L284-L289), [lifecycle contract](https://github.com/MicrosoftDocs/fabric-docs/blob/a7bd3bc889b21e925ab40fd9206cd6a7d89a49e3/docs/extensibility-toolkit/how-to-enable-remote-item-lifecycle.md#L114-L125), [toolkit code](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/remote/authentication.js#L267-L274) | Use `x-ms-client-tenant-id` |
| Remote guidance allows operations without a subject token, while pinned job handlers use authentication that requires one by default | [Absence cases](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/authentication-remote.md#L41-L47), [pinned default](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/remote/authentication.js#L205-L218) | Define explicit app-only authorization for operations that legitimately lack user context |
| Official repositories expose different job route shapes | [Toolkit routes](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/remote/jobsApi.js#L19-L35), [Python sample create route](https://github.com/microsoft/Microsoft-Fabric-workload-development-sample/blob/bfb75b15fbd0caf492163fb3f8bf711689a7dbad/Backend/python/src/fabric_api/apis/jobs_api.py#L85-L111) | Treat the exact job URL contract as unresolved and confirm it for the target stage |
| The setup script passes `-Force` but the build script doesn't declare it | [Setup call](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Setup/SetupWorkload.ps1#L287-L294), [build parameters](https://github.com/microsoft/fabric-extensibility-toolkit/blob/dacab1b391d03010ba61a0446126d05515c487f0/scripts/Build/BuildManifestPackage.ps1#L1-L14) | Don't depend on that argument. Verify the `.nupkg` as described in Appendix B. |
| Validator README says Node.js 14 or later, while its locked Commander dependency requires Node.js 20 or later | [README prerequisite](https://github.com/microsoft/fabric-extensibility-toolkit-validator/blob/78e17c385ad182f4a293dcab02c2eaa50aa7b361/README.md#L15-L23), [locked engine](https://github.com/microsoft/fabric-extensibility-toolkit-validator/blob/78e17c385ad182f4a293dcab02c2eaa50aa7b361/validator/package-lock.json#L1090-L1097) | Use Node.js 20 or later for the pinned validator |
| Fabric publishing text overstates verified publisher status compared with the owning Entra definition | [Fabric statement](https://github.com/MicrosoftDocs/fabric-docs/blob/e03d8d938bcc3db2d9d92c803cf43fb14431b9a9/docs/extensibility-toolkit/publishing-requirements-overview.md#L33-L42), [Entra definition](https://github.com/MicrosoftDocs/entra-docs/blob/a4be4ac419c4e857b1c4de7dee22c9f7e0c750f9/docs/identity-platform/publisher-verification-overview.md#L77-L83) | Treat publisher verification as organizational identity, not security or compliance certification |
| Legacy and split Preview/GA requirement matrices disagree on ALM, Private Links, Data Hub, labels, and Monitoring Hub | [Legacy matrix](https://github.com/MicrosoftDocs/fabric-docs/blob/fb19ffac3f53b90a7da31cebb045bfe066e05ff9/docs/workload-development-kit/publish-workload-requirements.md#L104-L112), [split workload matrix](https://github.com/MicrosoftDocs/fabric-docs/blob/5e656ad02e4f1c7ed83363f727785c1b4a08522c/docs/extensibility-toolkit/publishing-requirements-workload.md#L1472-L1480), [split item matrix](https://github.com/MicrosoftDocs/fabric-docs/blob/bd2c3018e8ee6feb445c2868d83123641a58f946/docs/extensibility-toolkit/publishing-requirements-item.md#L902-L910) | Do not synthesize a universal matrix. Confirm the active validator and publishing-team rule for the target stage |

#### Glossary

| Term | Definition and relationship |
|---|---|
| Workload | Publisher product registered with Fabric, containing one or more item types and publisher-hosted experiences |
| Item type | Release-time contract declared by paired platform and frontend manifests |
| Item instance | Workspace object created by a user from an item type |
| Manifest package | Versioned `.nupkg` containing workload, product, item-type declarations, assets, and locale material |
| Item definition | Small control-plane parts describing one item instance, separate from business data |
| Data plane | OneLake or another explicitly governed store holding files, tables, and large results |
| Delegated token | Resource-specific token representing the signed-in user |
| OBO | Backend exchange of a subject token for a token targeting another resource |
| Application token | Token representing a backend application or managed identity rather than a user |
| `Fabric.Extend` | Permission required for the workload integration flow |
| Workload Hub | Where Fabric users discover available workloads. The Workloads page in OneLake catalog provides administrative controls. |
| Microsoft Marketplace | SaaS listing, licensing, and commercial surface used by public publishing |
| `ActivityId` / `RequestId` | Correlation identifiers available on documented Fabric paths and propagated by the publisher where present |

#### Primary references

Toolkit and item model:

- [Extensibility Toolkit overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/extensibility-toolkit-overview)
- [Architecture](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/architecture)
- [Manifest package overview and limits](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/manifest-overview)
- [Store an item definition](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/how-to-store-item-definition)
- [Official toolkit repository](https://github.com/microsoft/fabric-extensibility-toolkit)

Development and identity:

- [Setup guide](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/setup-guide)
- [Frontend authentication API](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-javascript-api)
- [Remote authentication](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/authentication-remote)
- [Entra access-token claims](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference)

Publishing and administration:

- [Publishing overview](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-overview)
- [Workload publishing requirements](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/publishing-requirements-workload)
- [Publish a workload to a tenant](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/tutorial-publish-workload)
- [Publishing validator](https://learn.microsoft.com/en-us/fabric/extensibility-toolkit/tutorial-validate-workload)
- [Official validator repository](https://github.com/microsoft/fabric-extensibility-toolkit-validator)
- [Fabric Admin Workloads APIs](https://learn.microsoft.com/en-us/rest/api/fabric/admin/workloads)
- [Entra publisher verification](https://learn.microsoft.com/en-us/entra/identity-platform/publisher-verification-overview)

Commerce:

- [Microsoft Marketplace SaaS offer options](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/plan-saas-offer)
- [Microsoft co-sell requirements](https://learn.microsoft.com/en-us/partner-center/referrals/co-sell-requirements)

#### Maintenance rule

When a dependency or publishing rule changes, recheck the affected example. Date technical checks separately from edits. Say what you read, compiled or ran, and in which environment. If Microsoft sources disagree, name the open question and the decision that depends on it.

### Appendix G: Quick reference

From the toolkit root in PowerShell 7, run each command at the indicated stage. Use separate terminals for the two running processes. See Appendix B for prerequisites.

```powershell
Push-Location scripts/Setup
./SetupWorkload.ps1 -WorkloadName "Org.YourWorkload"
Pop-Location

# Terminal 1 and terminal 2, respectively
./scripts/Run/StartDevServer.ps1
./scripts/Run/StartDevGateway.ps1

# After Hello World opens, create and wire the new type (section 6.1).
./scripts/Setup/CreateNewItem.ps1 -ItemName Forecast -srcItemName HelloWorld

# Release build with Workload/.env.prod configured
./scripts/Build/BuildManifestPackage.ps1 `
  -Environment prod `
  -ValidateFiles $true
```

Verify the `.nupkg` file, archive contents, version, and hash.

The manifest package:

| File | Declares |
|------|----------|
| `WorkloadManifest.xml` | workload identity, hosting mode, Entra applications, endpoints |
| `Product.json` | product presentation, support, privacy, terms, and listing metadata |
| `{Item}.xml` | platform definition for one item type |
| `{Item}.json` | frontend behavior and presentation for the same item type |

The identity split. Use a delegated frontend token for its requested resource. Use backend OBO when the service must exchange the subject token for another resource. Use a backend application credential for the documented remote flows that require it, stored and rotated server-side. Use managed identity for supported publisher service calls.

Moving to production:

| Development | Production |
|-------------|------------|
| Dev Gateway from localhost | frontend hosted under a verified domain |
| local registration | `.nupkg` uploaded, activated, and assigned |
| development app configuration | production frontend and backend app registrations |
| local developer identity | delegated user, backend application, and managed-identity flows |
| local manifest build | package build with XML/XSD checks plus publishing validation |

Diagnostics use observations, not symptom shortcuts. For a 401, separate authentication, authorization, token audience, and transport. For a blank iframe, inspect network loading and the browser console before selecting a boundary. Propagate `ActivityId` and `RequestId` only on paths where they are present. Use the full table in Appendix E.

The naming fork. `Org.[Name]` is for the publishing tenant. `[Publisher].[Workload]` supports selected tenants, Preview, and GA. Public stages require the Fabric publishing review and a Microsoft Marketplace SaaS offer.

Before handing the release to a customer, disconnect Dev Gateway. Have a user open an existing item, save a change and run it with their own permissions.
