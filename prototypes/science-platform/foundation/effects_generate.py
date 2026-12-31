"""Synthetic v2 accounting descriptors; no force calculation or v1 mutation."""
import copy,json
from pathlib import Path
ROOT=Path(__file__).parent
def generate():
    world=json.loads((ROOT/'fixtures/s06-context.json').read_text())['payload']['data']['world']
    anchor=copy.deepcopy(world['entities'][0]);anchor.update(id='massless-anchor',kind='field-anchor',state_id='massless-anchor-state',mass_kg=None);world['entities'].append(anchor)
    child=copy.deepcopy(world['entities'][2]);child.update(id='submoon',state_id='submoon-state',mass_kg=0.1);world['entities'].append(child);world['relationships'].append({'from':'submoon','to':'moon','relation':'component_of'})
    validity=copy.deepcopy(world['entities'][0]['validity'])
    def contribution(name,entity,effect,role='prescribed_field',scope='entity',unknown=False):
        unit,inventory={'gravitational_acceleration':('m/s2','mass'),'magnetic_flux_density':('T','magnetic-source'),'thermal_irradiance':('W/m2','luminosity'),'unavailable':('m/s2','mass')}[effect]
        value={'type':'unknown','unit':unit} if unknown else ({'type':'scalar','value':2.,'unit':unit} if effect=='thermal_irradiance' else {'type':'vector','components':[0.,-2.,0.] if unit=='m/s2' else [1e-6,0.,0.],'unit':unit})
        return dict(id=name,entity_id=entity,representation_id=name+'-representation',model_id='fixture-effects',model_version='2',effect=effect,role=role,coverage=dict(inventory_id=inventory,region_id='local-fixture',scope=scope),frame='root',validity=copy.deepcopy(validity),value=value)
    gravity=contribution('star-gravity','star','gravitational_acceleration','aggregate','subtree')
    alias=contribution('star-gravity-copy','star','gravitational_acceleration','prescribed_field','subtree')
    magnetic=contribution('star-magnetic','star','magnetic_flux_density')
    moon=contribution('moon-gravity','moon','gravitational_acceleration','resolved_entity')
    moonmag=contribution('moon-magnetic','moon','magnetic_flux_density')
    submoon=contribution('submoon-gravity','submoon','gravitational_acceleration','resolved_entity')
    submag=contribution('submoon-magnetic','submoon','magnetic_flux_density')
    unknown=contribution('unknown-thermal','massless-anchor','thermal_irradiance',unknown=True)
    all_sources=[gravity,alias,magnetic,moon,moonmag,unknown]
    def request(ids=None,mode='explicit'):
        return dict(world_id=world['world_id'],timeline_id=world['timeline_id'],base_revision=world['revision'],subject='planet',operation='inspect-effects',mode=mode,explicit=ids or [],excluded=[],required=[],allow_subject_inputs=False,time=copy.deepcopy(world['time']),frame='root',budget=dict(max_sources=64,max_samples=256,max_work=10000))
    cases=[]
    def add(name,items,ids=None,want=None,error=None,mode='explicit',qchange=None,cchange=None):
        c=copy.deepcopy(items);q=request(ids,mode)
        if qchange:qchange(q)
        if cchange:cchange(c)
        cases.append(dict(id=name,contributors=c,request=q,expected_sources=sorted(want or []),expected_error=error))
    add('same-effect-duplicate',[gravity,alias],[gravity['id'],alias['id']],error='E_DOUBLE_COUNT')
    add('distinct-effects',[gravity,magnetic],[gravity['id'],magnetic['id']],want=[gravity['id'],magnetic['id']])
    add('different-bodies-effects',[gravity,moonmag],[gravity['id'],moonmag['id']],want=[gravity['id'],moonmag['id']])
    add('transitive-same-effect-overlap',[gravity,submoon],[gravity['id'],submoon['id']],error='E_DOUBLE_COUNT')
    add('transitive-unrelated-effect',[gravity,submag],[gravity['id'],submag['id']],want=[gravity['id'],submag['id']])
    add('parent-child-unrelated-effect',[gravity,moonmag],[gravity['id'],moonmag['id']],want=[gravity['id'],moonmag['id']])
    entity_only=copy.deepcopy(gravity);entity_only['role']='resolved_entity';entity_only['coverage']['scope']='entity'
    add('declared-nonaggregate-coverage',[entity_only,moon],[entity_only['id'],moon['id']],want=[entity_only['id'],moon['id']])
    for collision in ['planet','star','massless-anchor']:
        add('collision-'+collision,[gravity],[collision],error='E_ID_COLLISION',cchange=lambda c,collision=collision:c[0].update(id=collision))
    add('duplicate-contribution-key',[gravity,gravity],[gravity['id']],error='E_DUPLICATE')
    add('known-required',[gravity],[gravity['id']],want=[gravity['id']],qchange=lambda q:q.update(required=[gravity['id']]))
    add('unknown-required',[unknown],[unknown['id']],error='E_UNKNOWN',qchange=lambda q:q.update(required=[unknown['id']]))
    add('unknown-is-not-zero',[unknown],[unknown['id']],want=[unknown['id']])
    zero=copy.deepcopy(gravity);zero['value']['components']=[0.,0.,0.]
    add('known-zero',[zero],[zero['id']],want=[zero['id']],qchange=lambda q:q.update(required=[zero['id']]))
    add('automatic',all_sources,mode='automatic',want=['star-gravity','star-magnetic','moon-magnetic','unknown-thermal'])
    add('hybrid',all_sources,[alias['id']],mode='hybrid',want=['star-gravity-copy','star-magnetic','moon-magnetic','unknown-thermal'])
    add('ambiguous-inclusion-exclusion',[gravity],[gravity['id']],error='E_CONTEXT',qchange=lambda q:q.update(excluded=[gravity['id']]))
    add('duplicate-exclusions',[gravity],error='E_DUPLICATE',qchange=lambda q:q.update(excluded=[gravity['id'],gravity['id']]))
    add('duplicate-required',[gravity],[gravity['id']],error='E_DUPLICATE',qchange=lambda q:q.update(required=[gravity['id'],gravity['id']]))
    add('duplicate-inclusion',[gravity],[gravity['id'],gravity['id']],error='E_DUPLICATE')
    add('missing-required',[gravity],error='E_MISSING',qchange=lambda q:q.update(required=['missing']))
    add('required-source-budget',[gravity,magnetic],[gravity['id'],magnetic['id']],error='E_BUDGET',qchange=lambda q:q['budget'].update(max_sources=1))
    add('invalid-request-frame',[gravity],[gravity['id']],error='E_FRAME',qchange=lambda q:q.update(frame='other'))
    add('invalid-request-time',[gravity],[gravity['id']],error='E_TIME',qchange=lambda q:q['time'].update(nanos=1))
    add('invalid-contributor-frame',[gravity],[gravity['id']],error='E_FRAME',cchange=lambda c:c[0].update(frame='other'))
    add('expired-contributor',[gravity],[gravity['id']],error='E_EXPIRED',cchange=lambda c:c[0]['validity'].update(**{'from':dict(world['time'],seconds='-2'),'until':dict(world['time'],seconds='-1')}))
    unavailable=contribution('unavailable-source','star','unavailable')
    add('unavailable-effect',[unavailable],[unavailable['id']],error='E_EFFECT')
    add('wrong-quantity-unit',[gravity],[gravity['id']],error='E_UNIT',cchange=lambda c:c[0]['value'].update(unit='T'))
    add('missing-physical-entity',[gravity],[gravity['id']],error='E_MISSING',cchange=lambda c:c[0].update(entity_id='missing'))
    add('unavailable-coverage',[gravity],[gravity['id']],error='E_COVERAGE',cchange=lambda c:c[0]['coverage'].update(region_id='unavailable-region'))
    add('scope-world-mismatch',[gravity],[gravity['id']],error='E_CONTEXT',qchange=lambda q:q.update(world_id='other-world'))
    selfg=contribution('self-gravity','planet','gravitational_acceleration')
    add('external-gravity-excludes-self',[selfg],[selfg['id']],error='E_SELF_SOURCE')
    selfm=contribution('subject-magnetic','planet','magnetic_flux_density','subject_input')
    add('declared-subject-input',[selfm],[selfm['id']],want=[selfm['id']],qchange=lambda q:q.update(allow_subject_inputs=True))
    add('undeclared-subject-policy',[selfm],[selfm['id']],error='E_ROLE')
    badrole=copy.deepcopy(selfm);badrole['role']='prescribed_field'
    add('wrong-subject-role',[badrole],[badrole['id']],error='E_ROLE',qchange=lambda q:q.update(allow_subject_inputs=True))
    add('wrong-background-role',[magnetic],[magnetic['id']],error='E_ROLE',cchange=lambda c:c[0].update(role='subject_input'))
    add('unknown-model-version',[gravity],[gravity['id']],error='E_MODEL',cchange=lambda c:c[0].update(model_version='99'))
    add('no-scientific-operation',[gravity],[gravity['id']],error='E_UNSUPPORTED',qchange=lambda q:q.update(operation='calculate-gravity'))
    add('incompatible-inventory',[gravity],[gravity['id']],error='E_COVERAGE',cchange=lambda c:c[0]['coverage'].update(inventory_id='magnetic-source'))
    add('ambiguous-representation-id',[gravity,magnetic],[gravity['id'],magnetic['id']],error='E_DUPLICATE',cchange=lambda c:c[1].update(representation_id=c[0]['representation_id']))
    return dict(schema_version=2,fixture_id='s09-effect-context-v2',evidence='synthetic-fixture',provenance='effects_generate.py v2; synthetic descriptor accounting, no force engine',payload=dict(kind='effect_context',data=dict(world=world,cases=cases)))
if __name__=='__main__':
    directory=ROOT/'fixtures/extensions';directory.mkdir(parents=True,exist_ok=True);(directory/'s09-effect-context-v2.json').write_text(json.dumps(generate(),indent=2)+'\n',encoding='utf-8',newline='\n')
