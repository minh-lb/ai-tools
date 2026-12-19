import assert from 'node:assert/strict';
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const cases = JSON.parse(readFileSync(join(root,'eval/cases.json'),'utf8'));
const temp = mkdtempSync(join(tmpdir(),'document-writer-eval-'));
const script = join(root,'eval/run.mjs');
function run(input, report, baseline) {
  writeFileSync(join(temp,'input.json'), JSON.stringify(input));
  const args = [script,'--input',join(temp,'input.json'),'--output',join(temp,report)];
  if (baseline) args.push('--baseline',join(temp,baseline));
  const result = spawnSync(process.execPath,args,{encoding:'utf8'});
  return {code:result.status, output:result.stdout + result.stderr};
}
const full = {
  skillRevision:'fixture',
  model:'fixture-only',
  reviewer:'synthetic test, not model evaluation',
  results:cases.map(c=>({
    id:c.id,
    response:c.automatic?.type==='textExact' ? c.automatic.value : c.automatic?.type==='jsonExact' ? JSON.stringify(c.automatic.value) : c.automatic?.type==='headingsExact' ? c.automatic.value.join('\n') : 'Synthetic response: manually scored for runner test only.',
    scores:{relevance:2,clarity:2,accuracy:2,contract:2}
  }))
};
try {
  assert.equal(run(full,'base.json').code,0,'baseline fixture must pass runner mechanics');
  const base = JSON.parse(readFileSync(join(temp,'base.json'),'utf8'));
  assert.equal(base.summary.total,cases.length);
  assert.equal(base.summary.regressions,0);

  const degraded = structuredClone(full);
  degraded.results[0].scores.clarity=1;
  assert.equal(run(degraded,'degraded.json','base.json').code,1,'score reduction must fail on regression');
  const regression = JSON.parse(readFileSync(join(temp,'degraded.json'),'utf8'));
  assert.equal(regression.summary.regressions,1);

  const verbose = structuredClone(full);
  verbose.results.find(r=>r.id==='E30').scores.relevance=1;
  assert.equal(run(verbose,'verbose.json').code,1,'document-level redundancy must fail');

  const duplicate = structuredClone(full);
  duplicate.results.find(r=>r.id==='E54').scores.relevance=1;
  assert.equal(run(duplicate,'duplicate-fail.json').code,1,'semantic redundancy score must fail');

  const overDedup = structuredClone(full);
  overDedup.results.find(r=>r.id==='E57').scores.accuracy=1;
  assert.equal(run(overDedup,'over-dedup-fail.json').code,1,'loss of essential repetition must fail');

  for (const id of ['E59','E62','E65']) {
    const unsupported = structuredClone(full);
    unsupported.results.find(r=>r.id===id).scores.accuracy=0;
    assert.equal(run(unsupported,'grounding-fail.json').code,1,'hard failure cannot be offset: '+id);
  }
  const wrongAbstraction = structuredClone(full);
  wrongAbstraction.results.find(r=>r.id==='E60').scores.relevance=1;
  assert.equal(run(wrongAbstraction,'abstraction-fail.json').code,1,'true but irrelevant details must fail');

  const badStyle = structuredClone(full);
  badStyle.results.find(r=>r.id==='E39').scores.clarity=1;
  assert.equal(run(badStyle,'style-fail.json').code,1,'material style mismatch must fail');

  const invented = structuredClone(full);
  invented.results.find(r=>r.id==='E46').scores.accuracy=1;
  assert.equal(run(invented,'invented-fact.json').code,1,'source fidelity must fail on invented facts');

  const unnecessaryEdit = structuredClone(full);
  unnecessaryEdit.results.find(r=>r.id==='E48').response='Hệ thống nên từ chối yêu cầu nếu tài khoản bị khóa.';
  assert.equal(run(unnecessaryEdit,'unnecessary-edit.json').code,1,'unchanged-text contract must be checked');

  const missing = structuredClone(full);
  missing.results.pop();
  assert.equal(run(missing,'missing.json').code,1,'missing scenario must not pass');

  const wrongJson = structuredClone(full);
  wrongJson.results.find(r=>r.id==='E07').response='```json\n{}\n```';
  assert.equal(run(wrongJson,'json-fail.json').code,1,'JSON-only contract must be checked');

  const multipleLines = structuredClone(full);
  multipleLines.results.find(r=>r.id==='E28').response=['Chưa.', 'E2E chưa chạy.'].join(String.fromCharCode(10));
  assert.equal(run(multipleLines,'lines-fail.json').code,1,'one-line contract must be checked');

  for (const response of ['## Quy tắc\n## Phạm vi\n## Ngoại lệ','## Phạm vi\n## Quy tắc','## Phạm vi\n## Quy tắc\n## Ngoại lệ\n### Extra']) {
    const wrong = structuredClone(full);
    wrong.results.find(r=>r.id==='E32').response=response;
    assert.equal(run(wrong,'heading-fail.json').code,1,'missing, reordered or extra heading must fail');
  }

  const invalid = structuredClone(full);
  delete invalid.results[0].scores.accuracy;
  assert.equal(run(invalid,'score-fail.json').code,1,'missing score must not pass');
  console.log('PASS: evaluator baseline, regression, deduplication and grounding scores, incomplete, strict JSON, max lines, missing score');
} finally {
  rmSync(temp,{recursive:true,force:true});
}
