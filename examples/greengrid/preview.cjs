const { execFileSync } = require('node:child_process');
const { writeFileSync } = require('node:fs');
const { createElement } = require('react');
const { renderToStaticMarkup } = require('react-dom/server');
const { PortfolioView } = require('./dist/GreenGridScorecardEditor.js');

const data = JSON.parse(execFileSync('python', ['scoring.py'], { encoding: 'utf8' }));
const scorecard = renderToStaticMarkup(createElement(PortfolioView, { data }));
const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GreenGrid Scorecard | Local preview</title>
<style>
body { margin: 3rem auto; padding: 0 1rem; max-width: 65rem; color: #162b4d; font: 1rem/1.5 "Segoe UI", sans-serif; }
h2 { color: #1b6b42; } table { border-collapse: collapse; } th, td { padding: .7em; border-bottom: 1px solid #b9c6d3; }
thead { background: #162b4d; color: white; } tr:nth-child(even) { background: #f4f7fb; }
</style></head><body><main><h1>GreenGrid Scorecard</h1>
<p>Local preview using <code>data/sites.csv</code>. No Fabric or API connection.</p>
${scorecard}</main></body></html>`;
writeFileSync('dist/preview.html', html);
console.log('Open dist/preview.html in your browser.');
