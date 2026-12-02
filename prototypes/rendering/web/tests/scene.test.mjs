import {test} from 'node:test';import assert from 'node:assert/strict';
import {sphere,summarize} from '../src/scene.mjs';
test('fixed mesh bounds, normals and workload',()=>{const a=sphere(128,128),b=sphere(128,128);assert.deepEqual(a,b);assert.equal(a.indices.length,32768*3);assert.equal(a.vertices.length,129*129*6);assert.ok(a.indices.every(i=>i<129*129));for(let i=0;i<a.vertices.length;i+=6)assert.ok(Math.abs(Math.hypot(...a.vertices.slice(i,i+3))-1)<1e-6);});
test('percentile and empty report',()=>{assert.equal(summarize([]),null);const r=summarize([10,20,30,40,60]);assert.equal(r.p95_frame_ms,60);assert.equal(r.frame_drops_over_50ms,1);});
