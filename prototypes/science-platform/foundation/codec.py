"""Independent structural reader. Decoded transport is NEVER accepted science."""
from dataclasses import dataclass
import json,math
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from wire import decode as wire_decode,StructureError,MAX_BYTES
Invalid=StructureError
def ticks(t):return int(t['seconds'])*1000000000+t['nanos']
def summary(value):
    d=value['payload']['data'];k=value['payload']['kind']
    if k=='world':
        mass=0.0
        for e in d['entities']:
            if e['mass_kg'] is not None:mass+=e['mass_kg']
        return dict(entities=len(d['entities']),sum_of_declared_mass_entries_kg=mass if math.isfinite(mass) else None,revision=d['revision'])
    if k=='time':return dict(delta_ns=str(ticks(d['plus_ns'])-ticks(d['base'])),delta_ms=str(ticks(d['plus_ms'])-ticks(d['base'])),base_ticks=str(ticks(d['base'])))
    if k=='frames':
        relative=[p-o for p,o in zip(d['point_m'],d['camera_m'])]
        return dict(relative_m=relative) if all(math.isfinite(x) for x in relative) else dict(relative_m=None,diagnostic='UNAVAILABLE_OVERFLOW')
    if k=='trajectory':return dict(sample_counts=[len(t['samples']) for t in d['trajectories']])
    return dict(cases=len(d.get('cases',d.get('proposals',[]))))
@dataclass(frozen=True)
class Decoded:
    fixture_id:str
    kind:str
    projection_bytes:bytes
    @property
    def scientific_status(self):return 'NOT_EVALUATED'
    @property
    def structural_status(self):return 'STRUCTURALLY_VALID'
    def projection(self):return json.loads(self.projection_bytes)
    def summary(self):return summary(self.projection())
def decode(value):
    data=wire_decode(json.dumps(value,allow_nan=False,ensure_ascii=False).encode('utf-8'))
    return Decoded(data['fixture_id'],data['payload']['kind'],json.dumps(data,allow_nan=False,ensure_ascii=False).encode('utf-8'))
def load(path):
    with Path(path).open('rb') as f:raw=f.read(MAX_BYTES+1)
    data=wire_decode(raw)
    return Decoded(data['fixture_id'],data['payload']['kind'],json.dumps(data,allow_nan=False,ensure_ascii=False).encode('utf-8'))
if __name__=='__main__':
    import sys
    try:
        d=load(sys.argv[1]);print(json.dumps(dict(status='STRUCTURALLY_VALID',structural_status='STRUCTURALLY_VALID',scientific_status='NOT_EVALUATED',authority='transport-only; invoke canonical Rust for scientific acceptance',fixture_id=d.fixture_id,semantics=d.summary(),projection=d.projection()),allow_nan=False,ensure_ascii=True))
    except (ValueError,TypeError,KeyError,OverflowError,RecursionError,OSError) as e:
        print(json.dumps(dict(status='REJECTED_STRUCTURE',structural_status='REJECTED_STRUCTURE',scientific_status='NOT_EVALUATED',error=str(e))));sys.exit(1)
