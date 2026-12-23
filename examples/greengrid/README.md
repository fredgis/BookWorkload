# GreenGrid Scorecard

GreenGrid scores five sites from their electricity use and renewable share. The local preview and the Fabric editor share the same React table. The Python calculation runs locally for the preview and behind an Entra-protected API for Fabric. The preview never calls that API or asks for credentials.

## Reproduce the example without a tenant

Use Python 3.12 and Node.js 22 LTS or later. From this directory in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
python scoring.py
npm ci --ignore-scripts
npm run demo
```

In Bash use `source .venv/bin/activate`. The Python command alone prints the JSON results. `npm run demo` writes a standalone `dist/preview.html`. Open it in a browser. The [CSV](data/sites.csv) should produce Helsinki 80, Lisbon 74, Munich 71, Dublin 56 and Warsaw 19. The average is **60/100**. This is an illustrative formula, not a sustainability standard.

Run `python -m unittest discover` and `npm test` in this directory. The tests cover the five-site result, missing authorization, malformed portfolios, resource-specific calls and the fields sent to the API. They don't sign in to Fabric.

## Run the publisher service

The [FastAPI application](greengrid_saas.py) requires a single-tenant Entra API registration. Configure v2 access tokens, expose the delegated scope `score.run` and grant that permission to the workload frontend. Set `TENANT_ID` to the tenant GUID and `API_CLIENT_ID` to the API's client GUID. For a cross-origin call set `WORKLOAD_ORIGIN` to the exact iframe origin (including port), not the Fabric portal.

```powershell
python -m uvicorn greengrid_saas:create_app --factory --host 127.0.0.1 --port 8787
```

`GET /health` should return `{"status":"ok"}`. `POST /score` expects `{"sites":[...]}` with 1 to 100 distinct sites. An unauthenticated request returns 401. [The validator](auth.py) checks the API audience and delegated scope. A real publisher must also authorize access to the customer's records. Use HTTPS for a hosted service.

## Add the item to the starter kit

This directory supplies an item, not an entire copy of Microsoft's host or a preconfigured `.nupkg`. Start with Hello World working in a `FERemote` workload as described in [section 5](../../guide.md#5-the-toolkit-and-the-development-environment). The integration below targets the toolkit revision in Appendix F and SDK 3.1.1.

1. Copy [the item directory](workload/Manifest/items/GreenGridScorecardItem) into `Workload/Manifest/items/`. Add `GreenGridScorecard` to `ITEM_NAMES` in each environment you build.
2. Append [the creation card](workload/Manifest/card.json) to `createExperience.cards` in `Workload/Manifest/Product.json`. Add `GreenGridScorecard` to `homePage.recommendedItemTypes`. Merge [these strings](workload/Manifest/translations.json) into the starter's locale files. Both the card and item reuse `assets/images/Workload_Icon.png` from the starter. Don't copy the two fragments into the package root.
3. Copy [the editor](workload/GreenGridScorecardEditor.tsx) and [client](workload/client.ts) to `Workload/app/items/GreenGridScorecardItem/`. From `Workload`, install `papaparse@5.5.3` and the development dependency `@types/papaparse@5.3.16`.
4. Import `GreenGridScorecardEditor` into `Workload/app/App.tsx`. Add the following route inside the existing `Switch`. Substitute a trusted service base URL without a trailing slash, the exposed scope and your lakehouse GUIDs. Keep the API destination in publisher configuration, never in a user-editable item.

```tsx
<Route path="/GreenGridScorecardItem-editor/:itemObjectId">
  <GreenGridScorecardEditor workloadClient={workloadClient} config={{
    workspaceId: "<workspace-guid>",
    lakehouseId: "<lakehouse-guid>",
    serviceUrl: "https://scoring.example.com",
    scoreScope: "api://<api-client-id>/score.run",
  }} />
</Route>
```

Upload `data/sites.csv` as `Files/sites.csv` in the test lakehouse. Grant the frontend the delegated Storage `user_impersonation` permission and the user read access to the file. Rebuild the manifest and restart Dev Server and Dev Gateway. Create a GreenGrid Scorecard, review the destination and select **Score sites**. A denied read must stop before the API request. This sample reads a small, trusted CSV in memory. The row limit is not a download-size limit.

The map and Fabric-style shell in [section 9](../../guide.md#9-illustration-greengrid) are illustrations. The runnable editor focuses on the table and the two authenticated requests. It doesn't install a scheduler, update item definitions or start Spark.
