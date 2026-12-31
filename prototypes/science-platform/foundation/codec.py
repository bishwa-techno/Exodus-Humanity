"""Independent strict Python boundary codec; no Rust calls or reference imports."""
from dataclasses import dataclass
import json, math, re
from pathlib import Path

class Invalid(ValueError): pass
def need(ok,reason):
    if not ok: raise Invalid(reason)
def obj(x,keys):
    need(type(x) is dict and set(x)==set(keys.split()),'E_SCHEMA: required/unknown fields')
def array(x): need(type(x) is list and len(x)<=256,'E_BUDGET: bounded array');return x
def number(x): need(type(x) in (int,float) and math.isfinite(x),'E_FINITE');return x
def ident(x): need(type(x) is str and re.fullmatch(r'[a-z0-9_.-]{1,64}',x) is not None,'E_ID')
def vector(x): need(type(x) is list and len(x)==3,'E_SCHEMA: vector3');return tuple(number(v) for v in x)
def ticks(t):
    obj(t,'seconds nanos epoch scale');s=t['seconds'];n=t['nanos']
    need(type(s) is str and re.fullmatch(r'0|-?[1-9][0-9]*',s) is not None,'E_CANONICAL_INTEGER')
    v=int(s);need(-(1<<63)<=v<(1<<63),'E_OVERFLOW')
    need(type(n) is int and 0<=n<10**9,'E_RANGE')
    need(t['epoch']=='genesis-epoch' and t['scale']=='coordinate','E_TIME')
    return v*10**9+n
def interval(x):
    obj(x,'from until');a=ticks(x['from']);b=ticks(x['until']);need(a<=b,'E_TIME');return a,b
def frame(x):
    obj(x,'id origin_m orientation dynamic');ident(x['id']);vector(x['origin_m']);need(x['orientation']=='right-handed-inertial' and x['dynamic'] is False,'E_FRAME')
def budget(x):
    obj(x,'max_sources max_samples max_work')
    for k,limit in [('max_sources',64),('max_samples',256),('max_work',100000)]:need(type(x[k]) is int and 1<=x[k]<=limit,'E_BUDGET')
def context(x):
    obj(x,'subject mode explicit excluded override_policy required time frame budget');ident(x['subject']);ident(x['frame']);ticks(x['time']);budget(x['budget']);need(x['mode'] in ['explicit','automatic','hybrid'],'E_CONTEXT')
    for key in ['explicit','excluded','required']:
        for value in array(x[key]):ident(value)
def request_shape(q):
    # Negative trials retain semantic errors, but never unknown/missing fields.
    obj(q,'request_id base_revision model_id model_version operation context')
    c=q['context'];obj(c,'subject mode explicit excluded override_policy required time frame budget');obj(c['time'],'seconds nanos epoch scale');obj(c['budget'],'max_sources max_samples max_work')
    for k in ['explicit','excluded','required']:array(c[k])
def context_shape(c):request_shape(dict(request_id='shape',base_revision='r1',model_id='fixture-model',model_version='1',operation='describe',context=c))
def world(w):
    obj(w,'universe_id world_id timeline_id revision time frame entities relationships model');frame(w['frame']);t=ticks(w['time']);ids=set();states=set();mass=0.
    for k in ['universe_id','world_id','timeline_id','revision']:ident(w[k])
    need(1<=len(array(w['entities']))<=64,'E_BUDGET')
    for e in w['entities']:
        obj(e,'id kind state_id mass_kg kinematics geometry materials representation validity provenance')
        for k in ['id','kind','state_id']:ident(e[k])
        need(e['id'] not in ids and e['state_id'] not in states,'E_DUPLICATE');ids.add(e['id']);states.add(e['state_id'])
        a,b=interval(e['validity']);need(a<=t<=b,'E_EXPIRED')
        if e['mass_kg'] is not None:need(number(e['mass_kg'])>0,'E_RANGE');mass=number(mass+e['mass_kg'])
        if e['kinematics'] is not None:
            k=e['kinematics'];obj(k,'position_m velocity_m_s frame time');vector(k['position_m']);vector(k['velocity_m_s']);need(k['frame']==w['frame']['id'],'E_FRAME');need(ticks(k['time'])==t,'E_TIME')
        if e['geometry'] is not None:obj(e['geometry'],'shape radius_m');need(e['geometry']['shape']=='sphere' and number(e['geometry']['radius_m'])>0,'E_RANGE')
        for m in array(e['materials']):
            obj(m,'species mass_kg basis phase unknown_remainder');ident(m['species']);need(m['basis']=='mass' and m['phase'] in ['solid','liquid','gas','unknown'],'E_UNIT')
            if m['mass_kg'] is not None:need(number(m['mass_kg'])>=0,'E_RANGE')
            else:need(m['unknown_remainder'] is True,'E_UNKNOWN')
        r=e['representation'];typ=r.get('type');keys={'lumped':'type','layered':'type layer_ids','spatial_field':'type unit values coverage','population':'type count hypothetical','network':'type node_ids'};need(typ in keys,'E_SCHEMA');obj(r,keys[typ])
        if typ in ['layered','network']:
            for n in array(r['layer_ids' if typ=='layered' else 'node_ids']):ident(n)
        if typ=='spatial_field':need(r['unit']=='K','E_UNIT');[need(number(v)>=0,'E_RANGE') for v in array(r['values'])]
        if typ=='population':need(r['hypothetical'] is True,'E_UNSUPPORTED')
    for r in array(w['relationships']):obj(r,'from to relation');need(r['from'] in ids and r['to'] in ids,'E_MISSING');need(r['relation'] in ['component_of','orbits','depends_on'] and r['from']!=r['to'],'E_RELATION')
    m=w['model'];obj(m,'id version assumptions regime fidelity units frame error_budget provenance available');ident(m['id']);array(m['assumptions']);need(m['version']=='1' and m['units']=='SI' and m['frame']==w['frame']['id'] and m['available'] is False,'E_MODEL');need(number(m['error_budget'])>=0,'E_RANGE')
    return dict(entities=len(ids),sum_of_declared_mass_entries_kg=mass,revision=w['revision'])
@dataclass(frozen=True)
class Decoded:
    fixture_id:str
    kind:str
    semantics:tuple
    def summary(self):return dict(self.semantics)
def decode(value):
    obj(value,'schema_version fixture_id evidence provenance payload');need(type(value['schema_version']) is int and value['schema_version']==1,'E_VERSION');ident(value['fixture_id']);need(value['evidence'] in ['synthetic-fixture','analytical-reference','boundary-fixture'],'E_EVIDENCE')
    p=value['payload'];obj(p,'kind data');k=p['kind'];d=p['data'];s={}
    if k=='world':s=world(d)
    elif k=='time':
        obj(d,'base plus_ns plus_ms expected_ns expected_ms invalid_seconds');base=ticks(d['base']);ns=ticks(d['plus_ns'])-base;ms=ticks(d['plus_ms'])-base
        need(str(ns)==d['expected_ns'] and str(ms)==d['expected_ms'],'E_TIME');s=dict(delta_ns=str(ns),delta_ms=str(ms),base_ticks=str(base));array(d['invalid_seconds'])
    elif k=='frames':
        obj(d,'frames point_m from to expected_m camera_m expected_relative_m');[frame(f) for f in array(d['frames'])];point=vector(d['point_m']);camera=vector(d['camera_m']);vector(d['expected_m']);vector(d['expected_relative_m']);s=dict(relative_m=[p-c for p,c in zip(point,camera)])
    elif k=='trajectory':
        obj(d,'trajectories acceleration');counts=[]
        for t in array(d['trajectories']):
            obj(t,'id frame base_revision validity mu_m3_s2 semi_major_m eccentricity samples');a,b=interval(t['validity']);previous=None
            for sample in array(t['samples']):
                obj(sample,'time position_m velocity_m_s');n=ticks(sample['time']);need(a<=n<=b and (previous is None or n>previous),'E_TIME');previous=n;vector(sample['position_m']);vector(sample['velocity_m_s'])
            need(len(t['samples'])>=2,'E_MISSING');counts.append(len(t['samples']))
        obj(d['acceleration'],'mass_kg distance_m g_m3_kg_s2 expected_m_s2 abs_tolerance rel_tolerance');[number(v) for v in d['acceleration'].values()];s=dict(sample_counts=counts)
    elif k=='context':
        obj(d,'world fields cases');world(d['world'])
        for f in array(d['fields']):
            obj(f,'id source_id acceleration_m_s2 frame validity coverage');ident(f['id']);interval(f['validity'])
            if f['acceleration_m_s2'] is not None:vector(f['acceleration_m_s2'])
        for c in array(d['cases']):obj(c,'id request expected_sources expected_error');array(c['expected_sources']);ident(c['id']);context_shape(c['request'])
        s=dict(cases=len(d['cases']))
    elif k=='trials':
        obj(d,'cases');shapes={'quantity':'type id value unit semantic expected_error','compare':'type id actual reference unit reference_unit abs rel expected_match expected_error','timestamp':'type id value expected_error','request':'type id value expected_error'}
        for c in array(d['cases']):
            need(c.get('type') in shapes,'E_SCHEMA');obj(c,shapes[c['type']]);ident(c['id'])
            if c['type']=='timestamp':obj(c['value'],'seconds nanos epoch scale')
            if c['type']=='request':request_shape(c['value'])
        s=dict(cases=len(d['cases']))
    elif k=='transfer':
        obj(d,'base_revision proposals');ident(d['base_revision'])
        for t in array(d['proposals']):obj(t,'id from to species unit before after amount expected_error');ident(t['id']);array(t['before']);array(t['after']);[number(x) for x in t['before']+t['after']+[t['amount']]]
        s=dict(cases=len(d['proposals']))
    else:raise Invalid('E_SCHEMA: payload kind')
    return Decoded(value['fixture_id'],k,tuple(s.items()))
def load(path):
    raw=Path(path).read_bytes();need(len(raw)<=1048576,'E_BUDGET')
    def pairs(items):
        out={}
        for k,v in items:need(k not in out,'E_DUPLICATE: JSON key');out[k]=v
        return out
    value=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(Invalid('E_FINITE')))
    return decode(value)
if __name__=='__main__':
    import sys
    try:
        d=load(sys.argv[1]);print(json.dumps(dict(status='VALID',fixture_id=d.fixture_id,semantics=d.summary()),allow_nan=False))
    except (Invalid,ValueError,KeyError,TypeError) as e:print(json.dumps(dict(status='REJECTED',error=str(e))));sys.exit(1)
