// Read-only display adapter; no scientific propagation.
export function freeze(v){if(v&&typeof v==='object'){Object.values(v).forEach(freeze);Object.freeze(v);}return v;}
export function ticks(t){if(!t||typeof t.seconds!=='string'||!/^(0|-?[1-9][0-9]*)$/.test(t.seconds))throw Error('E_CANONICAL_INTEGER');const s=BigInt(t.seconds);if(s<-(1n<<63n)||s>=(1n<<63n))throw Error('E_OVERFLOW');if(!Number.isInteger(t.nanos)||t.nanos<0||t.nanos>=1e9)throw Error('E_RANGE');if(t.epoch!=='genesis-epoch'||t.scale!=='coordinate')throw Error('E_TIME');return s*1000000000n+BigInt(t.nanos);}
export function timeLabel(t){ticks(t);return `${t.seconds} s + ${t.nanos} ns [${t.epoch}/${t.scale}]`;}
export function relative(p,o){if(p.length!==3||o.length!==3||![...p,...o].every(Number.isFinite))throw Error('E_FINITE');const a=p.map((v,i)=>v-o[i]);if(!a.every(Number.isFinite))throw Error('E_FINITE');return a;}
export function trajectory(t){if(t.samples.length<2||t.samples.length>256)throw Error('E_BUDGET');const lo=ticks(t.validity.from),hi=ticks(t.validity.until);let prev=null;for(const s of t.samples){const n=ticks(s.time);if(n<lo||n>hi||(prev!==null&&n<=prev))throw Error('E_TIME');prev=n;}return freeze(t);}
export function advance(i,n){if(!Number.isInteger(i)||i<0||i>=n)throw Error('E_RANGE');return {index:Math.min(i+1,n-1),ended:i+1>=n-1};}
export function diagnostic(c){return c.comparison_match===false?'MISMATCH':c.error?`${c.status==='PASS'?'EXPECTED':'UNEXPECTED'} REJECTION: ${c.error.code}`:c.status;}
export function catalog(c){if(c.schema_version!==1||c.files.length!==8||new Set(c.files).size!==8||c.files.some(x=>!/^s0[1-8]-[a-z]+\.json$/.test(x)))throw Error('E_SCHEMA');return freeze(c);}
