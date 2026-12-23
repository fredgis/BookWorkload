import type { WorkloadClientAPI } from '@ms-fabric/workload-client';
import { parse } from 'papaparse';

export interface Config {
  workspaceId: string;
  lakehouseId: string;
  serviceUrl: string;
  scoreScope: string;
}

interface Site {
  siteId: string;
  name: string;
  city: string;
  energyKwh: number;
  renewablePct: number;
}

interface ScoredSite extends Site {
  greenScore: number;
  efficiency: number;
  tier: 'A' | 'B' | 'C';
  tip: string;
}

export interface ScoreResponse {
  sites: ScoredSite[];
  summary: { totalSites: number; avgScore: number; best: ScoredSite; worst: ScoredSite };
}

function parseSites(csv: string): Site[] {
  const result = parse<Record<string, string>>(csv, {
    header: true, delimiter: ',', skipEmptyLines: 'greedy',
  });
  if (result.errors.length || result.data.length > 100) {
    throw new Error('Expected a CSV with a header and at most 100 sites.');
  }
  const ids = new Set<string>();
  return result.data.map((row, index) => {
    const { siteId, name, city } = row;
    const energyKwh = Number(row.energyKwh);
    const renewablePct = Number(row.renewablePct);
    if (!siteId?.trim() || !name?.trim() || !city?.trim() || !row.renewablePct?.trim() ||
        !Number.isFinite(energyKwh) || energyKwh <= 0 || !Number.isFinite(renewablePct) ||
        renewablePct < 0 || renewablePct > 100) {
      throw new Error(`Check the fields of site ${index + 1} in sites.csv.`);
    }
    if (ids.has(siteId.trim())) throw new Error('Duplicate site ID in sites.csv.');
    ids.add(siteId.trim());
    return { siteId: siteId.trim(), name, city, energyKwh, renewablePct };
  });
}

export async function loadScorecard(
  client: WorkloadClientAPI, config: Config, signal?: AbortSignal,
): Promise<ScoreResponse | null> {
  const { workspaceId, lakehouseId, serviceUrl, scoreScope } = config;
  const storage = await client.auth.acquireFrontendAccessToken({
    scopes: ['https://storage.azure.com/user_impersonation'],
  });
  const file = `https://onelake.dfs.fabric.microsoft.com/${workspaceId}/${lakehouseId}/Files/sites.csv`;
  const response = await fetch(file, {
    headers: { Authorization: `Bearer ${storage.token}` }, signal,
  });
  if (!response.ok) throw new Error(`OneLake returned ${response.status}. Check the file and read access.`);
  const sites = parseSites(await response.text());
  if (!sites.length) return null;

  const api = await client.auth.acquireFrontendAccessToken({ scopes: [scoreScope] });
  const result = await fetch(`${serviceUrl}/score`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${api.token}` },
    body: JSON.stringify({ sites }), signal,
  });
  if (!result.ok) throw new Error(`Scoring API returned ${result.status}. Check the API and consent.`);
  return result.json();
}
