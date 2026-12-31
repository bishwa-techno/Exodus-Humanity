"""Shared wire/authority regression inputs. Never edits canonical S01–S08."""
import copy,json
from pathlib import Path
ROOT=Path(__file__).parent
def generate():
    files={};cases=[]
    def add(name,value=None,structural=True,scientific='NOT_EVALUATED',code=None,raw=None,origin='R0-R deterministic mutation'):
        file=name+'.json';files[file]=raw if raw is not None else (json.dumps(value,indent=2,ensure_ascii=True,allow_nan=False)+'\n').encode()
        cases.append(dict(id=name,file=file,structural_expected='STRUCTURALLY_VALID' if structural else 'REJECTED_STRUCTURE',scientific_expected=scientific if structural else 'NOT_EVALUATED',rust_code=code,provenance=origin))
    original={p.name:json.loads(p.read_text()) for p in (ROOT/'fixtures').glob('s0*.json')}
    for name,value in sorted(original.items()):add('canonical-'+name.removesuffix('.json'),value,scientific='SCIENTIFICALLY_VALID' if value['payload']['kind']=='world' else 'NOT_EVALUATED',origin='Canonical unchanged v1 fixture')
    solar=original['s01-solar.json'];time=original['s03-time.json'];transfer=original['s08-transfer.json'];context=original['s06-context.json']
    def mutation(name,source,fn,structural=False,scientific='NOT_EVALUATED',code=None):
        v=copy.deepcopy(source);fn(v);add(name,v,structural,scientific,code)
    mutation('fixture-provenance-int',solar,lambda x:x.update(provenance=123))
    mutation('entity-provenance-int',solar,lambda x:x['payload']['data']['entities'][0].update(provenance=123))
    mutation('missing-layer-reference',solar,lambda x:x['payload']['data']['entities'][0].update(representation={'type':'layered','layer_ids':['missing']}),True,'REJECTED_SEMANTICS','E_MISSING')
    mutation('overfull-material-inventory',solar,lambda x:x['payload']['data']['entities'][1].update(materials=[dict(species='water',mass_kg=1e100,basis='mass',phase='liquid',unknown_remainder=False)]),True,'REJECTED_SEMANTICS','E_BALANCE')
    mutation('bool-not-number',solar,lambda x:x['payload']['data']['entities'][0].update(mass_kg=True))
    mutation('number-not-string-id',solar,lambda x:x['payload']['data']['entities'][0].update(id=123))
    mutation('null-not-string',solar,lambda x:x.update(provenance=None))
    mutation('missing-nullable',solar,lambda x:x['payload']['data']['entities'][0].pop('mass_kg'))
    mutation('unknown-nested',solar,lambda x:x['payload']['data']['entities'][0].update(extra=1))
    mutation('valid-explicit-null',solar,lambda x:x['payload']['data']['entities'][0].update(mass_kg=None,geometry=None,kinematics=None),True,'SCIENTIFICALLY_VALID')
    mutation('wrong-material-bool',solar,lambda x:x['payload']['data']['entities'][0].update(materials=[dict(species='water',mass_kg=None,basis='mass',phase='liquid',unknown_remainder=1)]))
    mutation('wrong-union-tag',solar,lambda x:x['payload']['data']['entities'][0].update(representation={'type':'missing'}))
    mutation('missing-union-member',solar,lambda x:x['payload']['data']['entities'][0].update(representation={'type':'layered'}))
    mutation('invalid-reference-token',solar,lambda x:x['payload']['data']['entities'][0].update(representation={'type':'layered','layer_ids':['Not An ID']}))
    mutation('uint64-max',solar,lambda x:x['payload']['data']['entities'][0].update(representation={'type':'population','count':2**64-1,'hypothetical':True}),True,'SCIENTIFICALLY_VALID')
    for name,count in [('uint64-overflow',2**64),('uint-negative',-1),('uint-bool',True),('uint-fraction',1.5)]:mutation(name,solar,lambda x,count=count:x['payload']['data']['entities'][0].update(representation={'type':'population','count':count,'hypothetical':True}))
    for name,seconds in [('seconds-numeric',1),('seconds-leading-zero','01'),('seconds-plus','+1'),('seconds-negative-zero','-0'),('seconds-i64-overflow','9223372036854775808')]:mutation(name,time,lambda x,seconds=seconds:x['payload']['data']['base'].update(seconds=seconds))
    for name,n in [('nanos-bool',True),('nanos-float-token',1.0),('nanos-negative',-1),('nanos-unnormalized',10**9)]:mutation(name,time,lambda x,n=n:x['payload']['data']['base'].update(nanos=n))
    mutation('unknown-epoch',time,lambda x:x['payload']['data']['base'].update(epoch='other-epoch'),True,'REJECTED_SEMANTICS','E_TIME')
    mutation('unicode-valid-provenance',solar,lambda x:x.update(provenance='Synthetic Earth symbol: \U0001f30d'),True,'SCIENTIFICALLY_VALID')
    mutation('unicode-invalid-id',solar,lambda x:x['payload']['data']['entities'][0].update(id='\U0001f30d'))
    mutation('identifier-too-long',solar,lambda x:x['payload']['data']['entities'][0].update(id='a'*65))
    mutation('invalid-frame-id-type',solar,lambda x:x['payload']['data']['frame'].update(id=False))
    mutation('vector-length',solar,lambda x:x['payload']['data']['entities'][0]['kinematics'].update(position_m=[1.,2.]))
    mutation('vector-invalid-array',solar,lambda x:x['payload']['data']['entities'][0]['kinematics'].update(position_m={'x':1,'y':2,'z':3}))
    mutation('vector-wrong-scalar',solar,lambda x:x['payload']['data']['entities'][0]['kinematics'].update(position_m=[1.,'2',3.]))
    mutation('transfer-length',transfer,lambda x:x['payload']['data']['proposals'][0].update(after=[95.]))
    mutation('trial-wrong-number-type',original['s07-trials.json'],lambda x:x['payload']['data']['cases'][0].update(value='1'))
    mutation('trial-wrong-bool-type',original['s07-trials.json'],lambda x:next(c for c in x['payload']['data']['cases'] if c['type']=='compare').update(expected_match=1))
    mutation('request-nested-missing',context,lambda x:x['payload']['data']['cases'][0]['request']['budget'].pop('max_work'))
    mutation('request-nested-unknown',context,lambda x:x['payload']['data']['cases'][0]['request']['budget'].update(extra=0))
    mutation('context-mode-discriminator',context,lambda x:x['payload']['data']['cases'][0]['request'].update(mode='magical'))
    mutation('duplicate-entity-id',solar,lambda x:x['payload']['data']['entities'].append(copy.deepcopy(x['payload']['data']['entities'][0])),True,'REJECTED_SEMANTICS','E_DUPLICATE')
    mutation('negative-physical-mass',solar,lambda x:x['payload']['data']['entities'][0].update(mass_kg=-1.),True,'REJECTED_SEMANTICS','E_RANGE')
    mutation('unsupported-model',solar,lambda x:x['payload']['data']['model'].update(available=True),True,'REJECTED_SEMANTICS','E_UNSUPPORTED')
    mutation('rotating-frame-semantic',solar,lambda x:x['payload']['data']['frame'].update(dynamic=True),True,'REJECTED_SEMANTICS','E_FRAME')
    mutation('frame-mismatch-semantic',solar,lambda x:x['payload']['data']['entities'][0]['kinematics'].update(frame='other'),True,'REJECTED_SEMANTICS','E_FRAME')
    mutation('entity-array-budget',solar,lambda x:x['payload']['data'].update(entities=x['payload']['data']['entities']*11))
    mutation('schema-version-bool',solar,lambda x:x.update(schema_version=True))
    mutation('schema-version-unsupported',solar,lambda x:x.update(schema_version=99))
    mutation('display-diagnostic-overflow',original['s02-frames.json'],lambda x:x['payload']['data'].update(point_m=[1e308,0.,0.],camera_m=[-1e308,0.,0.]),True,'REJECTED_SEMANTICS','E_FINITE')
    raw=(json.dumps(solar,indent=2)+'\n').encode()
    add('duplicate-json-key',structural=False,raw=raw.replace(b'"schema_version": 1',b'"schema_version": 1,"schema_version": 1',1))
    for name,token in [('nan',b'NaN'),('infinity',b'Infinity'),('numeric-overflow',b'1e400')]:
        changed=raw.replace(b'1e+20',token,1);assert changed!=raw;add(name,structural=False,raw=changed)
    add('numeric-underflow-is-f64-zero',raw=raw.replace(b'1e+20',b'1e-400',1),structural=True,scientific='REJECTED_SEMANTICS',code='E_RANGE')
    add('unpaired-surrogate',structural=False,raw=raw.replace(json.dumps(solar['provenance']).encode(),b'"\\ud800"',1))
    add('invalid-utf8',structural=False,raw=b'{"provenance":"\xff"}')
    add('utf8-bom',structural=False,raw=b'\xef\xbb\xbf'+raw)
    add('excess-depth',structural=False,raw=b'['*70+b'0'+b']'*70)
    add('oversize-bytes',structural=False,raw=b' '*1048577)
    for name in ['subject-id','null-mass-id','duplicate-excluded','duplicate-required','self-field']:
        value=copy.deepcopy(context);d=value['payload']['data'];case=copy.deepcopy(next(c for c in d['cases'] if c['id']=='automatic'));d['cases']=[case];case['expected_error']=None
        if name=='subject-id':d['fields'][0]['id']='planet'
        if name=='null-mass-id':
            anchor=copy.deepcopy(d['world']['entities'][0]);anchor.update(id='anchor',state_id='anchor-state',mass_kg=None);d['world']['entities'].append(anchor);d['fields'][0]['id']='anchor'
        if name=='duplicate-excluded':case['request']['excluded']=['moon','moon']
        if name=='duplicate-required':case['request']['required']=['star','star']
        if name=='self-field':d['fields'][0]['source_id']='planet';case['expected_sources']=['star','star-field','unknown-field']
        add('v1-reject-'+name,value,True,'REJECTED_SEMANTICS','E_COMPARE',origin='Legacy selector audit: invalid input must not satisfy an expected-success fixture')
    extension=json.loads((ROOT/'fixtures/extensions/s09-effect-context-v2.json').read_text())
    add('effect-v2-extension',extension,origin='Explicit v2 fixture: same-effect rejection and distinct-effect inclusion; descriptor-only')
    mutation('v2-wrong-effect-tag',extension,lambda x:x['payload']['data']['cases'][0]['contributors'][0].update(effect='made-up'))
    mutation('v2-wrong-value-shape',extension,lambda x:x['payload']['data']['cases'][0]['contributors'][0].update(value={'type':'vector','components':[1.],'unit':'m/s2'}))
    mutation('v2-null-policy',extension,lambda x:x['payload']['data']['cases'][0]['request'].update(allow_subject_inputs=None))
    mutation('v2-standalone-no-world',extension,lambda x:x['payload']['data'].pop('world'))
    mutation('v2-duplicate-not-accepted',extension,lambda x:x['payload']['data']['cases'][0].update(expected_error=None),True,'REJECTED_SEMANTICS','E_COMPARE')
    final=json.loads((ROOT/'fixtures/extensions/s10-missing-entity-v2.json').read_text())
    add('final-missing-entity-extension',final,origin='S10 final correction, separate from unchanged original 80 inputs');cases[-1]['nested_code']='E_MISSING'
    for case in final['payload']['data']['cases']:
        single=copy.deepcopy(final);single['payload']['data']['cases']=[copy.deepcopy(case)]
        add(case['id']+'-negative',single,origin='Expected rejection: harness PASS is not scientific acceptance');cases[-1]['nested_code']='E_MISSING'
        single=copy.deepcopy(single);single['payload']['data']['cases'][0]['expected_error']=None
        add(case['id']+'-unexpected-success',single,True,'REJECTED_SEMANTICS','E_COMPARE',origin='Fixture mismatch wraps actual E_MISSING, never panic');cases[-1]['nested_code']='E_MISSING'
    return files,dict(schema_version=1,corpus_id='r0r-structural-authority-v1',policy='Structural status common; Rust alone supplies scientific status. Full projection, exact integers/strings and at most four f64 ULP transport difference.',cases=cases)
if __name__=='__main__':
    files,manifest=generate();out=ROOT/'corpus';out.mkdir(exist_ok=True)
    for name,raw in files.items():(out/name).write_bytes(raw)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
