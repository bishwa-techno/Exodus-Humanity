import assert from 'node:assert/strict';import fs from 'node:fs';import path from 'node:path';
import {catalog,freeze,ticks,timeLabel,relative,trajectory,advance,diagnostic} from './adapter.mjs';
const root=process.argv[2],read=n=>JSON.parse(fs.readFileSync(path.join(root,n),'utf8'));let passed=0;
function test(id,fn){fn();passed++;console.log(JSON.stringify({id,status:'PASS'}));}
test('eight canonical files',()=>assert.equal(catalog(read('catalog.json')).files.length,8));const t=read('s03-time.json').payload.data;
test('exact huge age fine increments',()=>{assert.equal(ticks(t.plus_ns)-ticks(t.base),1n);assert.equal(ticks(t.plus_ms)-ticks(t.base),1000000n);assert.match(timeLabel(t.base),/31557600000000000/);});
test('invalid timestamps',()=>{for(const seconds of t.invalid_seconds)assert.throws(()=>ticks({...t.base,seconds}));assert.throws(()=>ticks({...t.base,nanos:1e9}));assert.throws(()=>ticks({...t.base,scale:'UTC'}));});
test('precision before projection',()=>{const d=read('s02-frames.json').payload.data;assert.deepEqual(relative(d.point_m,d.camera_m),d.expected_relative_m);assert.equal(Math.fround(d.point_m[0])-Math.fround(d.camera_m[0]),0);});
test('immutable finite projection',()=>{const p=freeze([1,2,3]),before=JSON.stringify(p);relative(p,[1,0,0]);assert.equal(JSON.stringify(p),before);assert.throws(()=>relative([Infinity,0,0],[0,0,0]));assert.throws(()=>{p[0]=2;});});
const tracks=read('s05-trajectories.json').payload.data.trajectories;
test('recorded playback end',()=>{for(const x of tracks){const v=trajectory(x);assert.equal(ticks(v.samples.at(-1).time),ticks(v.validity.until));let i=0;while(!advance(i,v.samples.length).ended)i=advance(i,v.samples.length).index;assert.equal(advance(i,v.samples.length).index,v.samples.length-1);assert.equal(advance(v.samples.length-1,v.samples.length).index,v.samples.length-1);}});
test('nonmonotonic expired playback',()=>{const x=structuredClone(tracks[0]);x.samples[1].time=x.samples[0].time;assert.throws(()=>trajectory(x));const y=structuredClone(tracks[0]);y.validity.until=y.samples[1].time;assert.throws(()=>trajectory(y));});
test('mismatch remains red diagnostic',()=>{assert.equal(diagnostic({status:'PASS',comparison_match:false}),'MISMATCH');assert.match(diagnostic({status:'PASS',error:{code:'E_TIME'}}),/REJECTION/);});
test('canonical mapping and unknown',()=>{const w=read('s01-solar.json').payload.data;assert.equal(w.entities.length,6);assert.equal(w.entities.find(e=>e.id==='moon').kinematics.frame,'root');assert.equal(read('s06-context.json').payload.data.fields.find(f=>f.id==='unknown-field').acceleration_m_s2,null);});
console.log(JSON.stringify({status:'PASS',passed,scope:'Windows Node adapter, not manual browser acceptance'}));
