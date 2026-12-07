const fs = require('fs');
const csv = fs.readFileSync('memory/token-usage.csv', 'utf8').trim().split('\n');
const rows = csv.slice(1);

const today = '2026-12-07';
const N = 7;

function parseDateStr(d) {
  const [y, m, day] = d.split('-').map(Number);
  return new Date(y, m - 1, day);
}

const todayDate = parseDateStr(today);
const cutoff = new Date(todayDate);
cutoff.setDate(cutoff.getDate() - N);
const priorCutoff = new Date(todayDate);
priorCutoff.setDate(priorCutoff.getDate() - 2 * N);

const PRICING = {
  'claude-opus-4-7':           { input: 15.00, output: 75.00, cache_read: 1.50,  cache_write: 18.75 },
  'claude-sonnet-4-6':         { input: 3.00,  output: 15.00, cache_read: 0.30,  cache_write: 3.75  },
  'claude-haiku-4-5-20251001': { input: 0.80,  output: 4.00,  cache_read: 0.08,  cache_write: 1.00  },
};

let malformed = 0;
const inWindow = [], priorWindow = [];
const unknownModels = {};

for (const line of rows) {
  const parts = line.split(',');
  if (parts.length < 7) { malformed++; continue; }
  const [date, skill, model, input_tokens, output_tokens, cache_read, cache_creation] = parts;
  const inp = parseInt(input_tokens), out = parseInt(output_tokens),
        cr = parseInt(cache_read), cc = parseInt(cache_creation);
  if (isNaN(inp) || isNaN(out) || isNaN(cr) || isNaN(cc)) { malformed++; continue; }

  const d = parseDateStr(date);
  const p = PRICING[model];
  const rates = p || PRICING['claude-opus-4-7'];
  const row_cost = inp / 1e6 * rates.input + out / 1e6 * rates.output +
                   cr / 1e6 * rates.cache_read + cc / 1e6 * rates.cache_write;

  if (!p) {
    if (!unknownModels[model]) unknownModels[model] = { tokens: 0, cost: 0 };
    unknownModels[model].tokens += inp + out + cr + cc;
    unknownModels[model].cost += row_cost;
  }

  const rec = {
    date, skill, model, inp, out, cr, cc, row_cost,
    input_cost:       inp / 1e6 * rates.input,
    output_cost:      out / 1e6 * rates.output,
    cache_read_cost:  cr  / 1e6 * rates.cache_read,
    cache_write_cost: cc  / 1e6 * rates.cache_write,
  };

  if (d >= cutoff && d <= todayDate) inWindow.push(rec);
  else if (d >= priorCutoff && d < cutoff) priorWindow.push(rec);
}

// Core aggregates
const totalCost           = inWindow.reduce((s, r) => s + r.row_cost, 0);
const totalInputCost      = inWindow.reduce((s, r) => s + r.input_cost, 0);
const totalOutputCost     = inWindow.reduce((s, r) => s + r.output_cost, 0);
const totalCacheReadCost  = inWindow.reduce((s, r) => s + r.cache_read_cost, 0);
const totalCacheWriteCost = inWindow.reduce((s, r) => s + r.cache_write_cost, 0);

// Per-skill
const skillMap = {};
for (const r of inWindow) {
  if (!skillMap[r.skill]) skillMap[r.skill] = { runs: 0, tokens: 0, cost: 0 };
  skillMap[r.skill].runs++;
  skillMap[r.skill].tokens += r.inp + r.out + r.cr + r.cc;
  skillMap[r.skill].cost += r.row_cost;
}
const topSkills = Object.entries(skillMap)
  .sort((a, b) => b[1].cost - a[1].cost)
  .slice(0, 10)
  .map(([skill, d]) => ({ skill, runs: d.runs, tokens: d.tokens, cost: d.cost, avg: d.cost / d.runs }));

// Per-model
const modelMap = {};
for (const r of inWindow) {
  if (!modelMap[r.model]) modelMap[r.model] = { runs: 0, tokens: 0, cost: 0 };
  modelMap[r.model].runs++;
  modelMap[r.model].tokens += r.inp + r.out + r.cr + r.cc;
  modelMap[r.model].cost += r.row_cost;
}

// WoW
const priorTotal = priorWindow.reduce((s, r) => s + r.row_cost, 0);
const wow = priorWindow.length > 0 ? (totalCost - priorTotal) / priorTotal * 100 : null;

// Anomaly detection: per (skill, model) pairs with >= 3 runs
const smMap = {};
for (const r of inWindow) {
  const k = r.skill + '|' + r.model;
  if (!smMap[k]) smMap[k] = [];
  smMap[k].push(r);
}

const anomalies = [];
for (const [k, runs] of Object.entries(smMap)) {
  if (runs.length < 3) continue;
  const mu = runs.reduce((s, r) => s + r.row_cost, 0) / runs.length;
  const sigma = Math.sqrt(runs.reduce((s, r) => s + Math.pow(r.row_cost - mu, 2), 0) / runs.length);
  for (const r of runs) {
    if (r.row_cost > mu + 2 * sigma && r.row_cost > 0.10) {
      anomalies.push({
        skill: r.skill, model: r.model, date: r.date,
        run_cost: r.row_cost, mu, sigma,
        inp: r.inp, out: r.out, cc: r.cc,
      });
    }
  }
}

// Skill-level WoW anomalies
const priorSkillMap = {};
for (const r of priorWindow) {
  if (!priorSkillMap[r.skill]) priorSkillMap[r.skill] = 0;
  priorSkillMap[r.skill] += r.row_cost;
}
const skillWoWAnomalies = [];
for (const [skill, d] of Object.entries(skillMap)) {
  const prior = priorSkillMap[skill] || 0;
  if (prior >= 0.25 && d.cost >= 2 * prior) {
    skillWoWAnomalies.push({ skill, thisCost: d.cost, priorCost: prior, ratio: d.cost / prior });
  }
}

// Optimization: model downgrade (opus with output/input < 0.3 AND avg > $0.25)
const opusSkills = {};
for (const r of inWindow) {
  if (r.model !== 'claude-opus-4-7') continue;
  if (!opusSkills[r.skill]) opusSkills[r.skill] = { runs: 0, total_inp: 0, total_out: 0, cost: 0 };
  opusSkills[r.skill].runs++;
  opusSkills[r.skill].total_inp += r.inp;
  opusSkills[r.skill].total_out += r.out;
  opusSkills[r.skill].cost += r.row_cost;
}
const optDowngrade = [];
for (const [skill, d] of Object.entries(opusSkills)) {
  const avg_cost = d.cost / d.runs;
  const ratio = d.total_out / (d.total_inp || 1);
  if (ratio < 0.3 && avg_cost > 0.25) {
    // sonnet/opus rate mix approx = (3+15)/(15+75) = 0.2
    const savings = d.cost * (1 - 18 / 90);
    optDowngrade.push({ skill, avg_cost, ratio: ratio.toFixed(3), cost: d.cost, savings, runs: d.runs });
  }
}
optDowngrade.sort((a, b) => b.savings - a.savings);

// Optimization: cache underuse (cache_read / (cache_read + input) < 0.2 AND avg_cost > $0.10)
const cacheUnderuse = {};
for (const r of inWindow) {
  if (!cacheUnderuse[r.skill]) cacheUnderuse[r.skill] = { total_cr: 0, total_inp: 0, total_cost: 0, runs: 0 };
  cacheUnderuse[r.skill].total_cr += r.cr;
  cacheUnderuse[r.skill].total_inp += r.inp;
  cacheUnderuse[r.skill].total_cost += r.row_cost;
  cacheUnderuse[r.skill].runs++;
}
const optCache = [];
for (const [skill, d] of Object.entries(cacheUnderuse)) {
  const avg_cost = d.total_cost / d.runs;
  if (avg_cost <= 0.10) continue;
  const ratio = d.total_cr / (d.total_cr + d.total_inp + 1);
  if (ratio < 0.2) {
    optCache.push({ skill, ratio: ratio.toFixed(3), avg_cost, total_cost: d.total_cost });
  }
}
optCache.sort((a, b) => b.total_cost - a.total_cost);

console.log(JSON.stringify({
  N,
  totalCost, totalInputCost, totalOutputCost, totalCacheReadCost, totalCacheWriteCost,
  topSkills,
  modelMap,
  priorTotal,
  wow,
  anomalies,
  skillWoWAnomalies,
  malformed,
  unknownModels,
  optDowngrade: optDowngrade.slice(0, 3),
  optCache: optCache.slice(0, 3),
  inWindowCount: inWindow.length,
  priorWindowCount: priorWindow.length,
}, null, 2));
