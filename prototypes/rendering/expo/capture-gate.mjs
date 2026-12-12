// Freshness gate for explicit diagnostics requests, never per-frame traffic.
export function createCaptureGate(){let pending=null;return {
 invalidate(){pending=null;},
 begin(id){pending=id;},
 accept(id){if(pending===null||id!==pending)return false;pending=null;return true;}
};}
