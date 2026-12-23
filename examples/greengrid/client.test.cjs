const { test } = require('node:test');
const assert = require('node:assert/strict');
const { loadScorecard } = require('./dist/client.js');

const config = {
  workspaceId: 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
  lakehouseId: 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
  serviceUrl: 'https://scoring.example.com',
  scoreScope: 'api://example/score.run',
};
const host = {
  auth: { acquireFrontendAccessToken: async ({ scopes }) => ({ token: scopes[0] }) },
};

test('loads OneLake and sends only the five approved fields to the scoring API', async t => {
  const csv = 'siteId,name,city,energyKwh,renewablePct,owner\r\ns1,"Plant, West",Warsaw,880,24,internal\r\n';
  const requests = [];
  t.mock.method(globalThis, 'fetch', async (url, options) => {
    requests.push([url, options]);
    return requests.length === 1 ? new Response(csv) : Response.json({ sites: [], summary: {} });
  });
  await loadScorecard(host, config);
  const [[file, read], [endpoint, post]] = requests;
  assert.equal(file, `https://onelake.dfs.fabric.microsoft.com/${config.workspaceId}/${config.lakehouseId}/Files/sites.csv`);
  assert.equal(read.headers.Authorization, 'Bearer https://storage.azure.com/user_impersonation');
  assert.equal(endpoint, 'https://scoring.example.com/score');
  assert.equal(post.headers.Authorization, 'Bearer api://example/score.run');
  assert.deepEqual(JSON.parse(post.body), { sites: [
    { siteId: 's1', name: 'Plant, West', city: 'Warsaw', energyKwh: 880, renewablePct: 24 },
  ] });
});

test('does not submit a portfolio when the file is empty, denied or ambiguous', async t => {
  const header = 'siteId,name,city,energyKwh,renewablePct\n';
  const row = 's1,Plant,Warsaw,880,24\n';
  const files = [new Response(header), new Response('', { status: 403 }), new Response(header + row + row)];
  t.mock.method(globalThis, 'fetch', async () => files.shift());
  assert.equal(await loadScorecard(host, config), null);
  await assert.rejects(loadScorecard(host, config), /OneLake returned 403/);
  await assert.rejects(loadScorecard(host, config), /Duplicate site ID/);
  assert.equal(globalThis.fetch.mock.callCount(), 3);
});
