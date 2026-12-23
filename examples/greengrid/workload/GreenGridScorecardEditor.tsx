import * as React from 'react';
import type { WorkloadClientAPI } from '@ms-fabric/workload-client';
import { loadScorecard, type Config, type ScoreResponse } from './client';

export function PortfolioView({ data }: { data: ScoreResponse }) {
  const { totalSites, avgScore } = data.summary;
  return <section aria-label="Sustainability scores">
    <h2>Portfolio score: {avgScore}/100</h2>
    <p>{totalSites} sites. Highest score first.</p>
    <div style={{ overflowX: 'auto' }} tabIndex={0}>
      <table style={{ width: '100%', textAlign: 'left', borderSpacing: '0.8em' }}>
        <thead><tr>
          <th scope="col">Site</th><th scope="col">Energy (kWh)</th>
          <th scope="col">Renewable</th><th scope="col">Score</th>
          <th scope="col">Tier</th><th scope="col">Recommendation</th>
        </tr></thead>
        <tbody>{data.sites.map(site => <tr key={site.siteId}>
          <th scope="row">{site.name}</th>
          <td>{site.energyKwh}</td><td>{site.renewablePct}%</td>
          <td>{site.greenScore}</td><td>{site.tier}</td><td>{site.tip}</td>
        </tr>)}</tbody>
      </table>
    </div>
  </section>;
}

interface EditorProps {
  workloadClient: WorkloadClientAPI;
  config: Config;
}

export function GreenGridScorecardEditor({ workloadClient, config }: EditorProps) {
  const [data, setData] = React.useState<ScoreResponse | null>(null);
  const [busy, setBusy] = React.useState(false);
  const [message, setMessage] = React.useState('');
  const current = React.useRef<AbortController | null>(null);
  React.useEffect(() => () => current.current?.abort(), []);

  async function score() {
    const request = new AbortController();
    current.current = request;
    setBusy(true);
    setMessage('Reading sites and requesting scores...');
    setData(null);
    try {
      const result = await loadScorecard(workloadClient, config, request.signal);
      if (request.signal.aborted) return;
      setMessage(result ? 'Scores updated.' : 'No sites found. Check Files/sites.csv.');
      setData(result);
    } catch (error) {
      if (!request.signal.aborted) {
        setMessage(error instanceof Error ? error.message : 'Check file access and the scoring service.');
      }
    } finally {
      if (!request.signal.aborted) setBusy(false);
    }
  }

  return <section>
    <h1>GreenGrid Scorecard</h1>
    <p>Scoring sends the site ID, name, city, energy use and renewable share from
      {' '}<code>Files/sites.csv</code> to <code>{config.serviceUrl}</code>.</p>
    <button type="button" disabled={busy} onClick={score} style={{ minHeight: 44 }}>Score sites</button>
    <p role="status">{message}</p>
    {data && <PortfolioView data={data} />}
  </section>;
}
