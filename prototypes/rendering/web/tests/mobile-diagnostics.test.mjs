import {test} from 'node:test';import assert from 'node:assert/strict';
import {validateCommand,createLog,cleanMessage} from '../src/mobile-diagnostics.mjs';
test('bridge rejects wrong origin, malformed, oversized and unknown commands',()=>{
 const good=JSON.stringify({v:1,kind:'command',id:'one',command:'quality',value:'medium'}),origin='https://approved.example';
 assert.equal(validateCommand(good,origin,origin).value,'medium');
 for(const raw of ['oops','x'.repeat(2049),JSON.stringify({v:1,kind:'command',id:'x',command:'quality',value:'ultra'}),JSON.stringify({v:1,kind:'command',id:'x',command:'eval',value:'x'})])assert.equal(validateCommand(raw,origin,origin),null);
 assert.equal(validateCommand(good,'https://other.example',origin),null);
});
test('diagnostic storage is bounded and masks origins',()=>{const log=createLog();for(let i=0;i<100;i++)log.add('sample','https://192.168.1.5:8443/poc/');assert.equal(log.entries.length,64);assert.ok(!log.entries[0].detail.includes('192.168'));assert.ok(cleanMessage('x'.repeat(900)).length<=512);});

import {createStartupTrace} from '../src/mobile-diagnostics.mjs';
test('startup timing retains only bounded prior attempts and tolerates blocked storage',()=>{
 let text=null,t=100;const storage={getItem:()=>text,setItem:(k,v)=>{text=v;}};
 const first=createStartupTrace({runId:'one',buildId:'build',mode:'wasm',storage,now:()=>t});t=150;first.mark('wasm-init-start');t=200;first.leave('pagehide');
 const second=createStartupTrace({runId:'two',buildId:'build',mode:'wasm',storage,now:()=>t});assert.equal(second.snapshot().previous_attempts[0].phase,'wasm-init-start');assert.equal(second.snapshot().previous_attempts[0].status,'STARTING');
 t=240;second.mark('first-submission');assert.equal(second.snapshot().timing_ms['first-submission'],40);assert.equal(second.snapshot().status,'RUNNING');
 for(let i=0;i<12;i++)createStartupTrace({runId:'r'+i,buildId:'build',mode:'js',storage,now:()=>t});assert.equal(JSON.parse(text).length,8);
 const blocked={getItem(){throw Error('blocked')},setItem(){throw Error('blocked')}};const safe=createStartupTrace({runId:'x',buildId:'b',mode:'js',storage:blocked,now:()=>t});safe.fail('https://private.example/path');assert.equal(safe.snapshot().status,'FAIL');assert.throws(()=>safe.mark('unknown'));
});
