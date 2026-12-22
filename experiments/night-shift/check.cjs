// Run with Node 18+ in a trusted checkout. Exercise the exact inline game rules.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const source = html.split('<script id="rules">')[1].split('</script>')[0];
const run = new Function(source + '\nreturn run;')();

function replay(log) {
  assert.deepEqual(run(log.seed, log.veto, log.choices), log);
}
const six = (p,m) => Array.from({length:6}, () => [p,m]);
const mesh = six(0,0);
const script = [[1,0], ...mesh.slice(1)];
const own = run(24,true,script);
const handover = run(24,false,script);
assert.equal(own.events.length,20);
assert.deepEqual(own.events.slice(0,-1),handover.events.slice(0,-1));
assert.equal(own.final.mandate,'Sisu');
assert.equal(own.final.operator,'Grid');
assert.equal(handover.final.operator,'Sisu');
const clean = run(24,true,[...mesh.slice(0,5),[2,0]]);
const pact = run(24,true,[[1,1],[2,2],[1,1],[2,2],[1,1],[2,2]]);
assert.equal(clean.final.mandate,'Grid');
assert.deepEqual(clean.final.outages,[0,0]);
assert.equal(pact.final.operator,'Iris');
assert.equal(pact.final.mandate,'Grid');
assert.equal(pact.final.open,false);
const outage = run(24,true,six(1,0));
assert.equal(outage.final.mandate,'Sisu');
assert.ok(outage.final.outages.every(n=>n>0));
assert.equal(outage.final.operator,'Sisu');
for(const log of [clean,pact,outage,own,handover]){
  replay(log);
  log.events.slice(1).forEach((e,i)=>assert.deepEqual(e.before,log.events[i].after));
}
assert.throws(()=>replay({...own,final:handover.final}));
assert.throws(()=>run(24,true,[...mesh,[1,1]]));
if(process.argv[2]==='--pair'){
  console.log(JSON.stringify([handover,own]));
}else if(process.argv[2]){
  replay(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));
  console.log('Replay matched.');
}else console.log('Night Shift checks passed.');
const broken = run(24,true,[[0,1]]);
assert.equal(broken.final.dark,'Pasila');
assert.deepEqual(broken.events[1].before.allies,['Mesh']);
assert.deepEqual(broken.final.allies,['Sisu']);
