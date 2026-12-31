"""Independent analytical/synthetic fixture generation. Never imports implementation.

Ellipse: x=a(cos(E)-e), y=a*sqrt(1-e²)*sin(E), t=(E-e*sin(E))/sqrt(mu/a³).
Velocity follows differentiation with dt/dE=(1-e*cos(E))/n. No ODE solver.
SI, fixed inertial axes; chosen mu is synthetic. G=6.67430e-11 is a stated
reference assumption, not a calibration or a downloaded ephemeris.
"""
import json, math
from pathlib import Path
ROOT = Path(__file__).parent / 'fixtures'
def time(seconds=0, nanos=0):
    return dict(seconds=str(seconds),nanos=nanos,epoch='genesis-epoch',scale='coordinate')
def validity(): return dict(from_=time(),until=time(100000))
def valid(): return {'from':time(),'until':time(100000)}
def model(): return dict(id='fixture-model',version='1',assumptions=['synthetic static SI descriptor; no solver'],regime='bounded fixtures only',fidelity='descriptor',units='SI',frame='root',error_budget=1e-12,provenance='R0 prompt analytical definitions',available=False)
def entity(name,kind='body',mass=100.,position=None,representation=None,materials=None):
    return dict(id=name,kind=kind,state_id=name+'-state-r1',mass_kg=mass,kinematics=None if position is None else dict(position_m=position,velocity_m_s=[0.,1.,0.],frame='root',time=time()),geometry=dict(shape='sphere',radius_m=1.),materials=materials or [],representation=representation or dict(type='lumped'),validity=valid(),provenance='synthetic fixture, not a prediction')
def world(entities,relationships=None):
    return dict(universe_id='synthetic-universe',world_id='fixture-world',timeline_id='single-timeline',revision='r1',time=time(),frame=dict(id='root',origin_m=[0.,0.,0.],orientation='right-handed-inertial',dynamic=False),entities=entities,relationships=relationships or [],model=model())
def context(subject='planet',mode='explicit',explicit=None,excluded=None,policy=None,required=None):
    return dict(subject=subject,mode=mode,explicit=explicit or [],excluded=excluded or [],override_policy=policy,required=required or [],time=time(),frame='root',budget=dict(max_sources=64,max_samples=256,max_work=10000))
def generate():
    data=[]
    def add(n,kind,payload,evidence='synthetic-fixture'):
        data.append((f'{n}.json',dict(schema_version=1,fixture_id=n,evidence=evidence,provenance='reference_generate.py v1; independent Python stdlib; R0 DEC-05',payload=dict(kind=kind,data=payload))))
    bodies=[entity('star',mass=1e20,position=[0.,0.,0.]),entity('planet-a',mass=1e10,position=[1e7,0.,0.]),entity('planet-b',mass=2e10,position=[0.,2e7,0.]),entity('planet-c',mass=3e10,position=[-3e7,0.,0.]),entity('moon',mass=1e5,position=[1e7+1e5,0.,0.]),entity('asteroid',mass=1e2,position=[2e7,1e7,0.])]
    rels=[dict(from_=x,to='star',relation='orbits') for x in ['planet-a','planet-b','planet-c','asteroid']]+[dict(from_='moon',to='planet-a',relation='orbits')]
    rels=[{'from':r['from_'],'to':r['to'],'relation':r['relation']} for r in rels]
    add('s01-solar','world',world(bodies,rels))
    frames=[dict(id='root',origin_m=[0.,0.,0.],orientation='right-handed-inertial',dynamic=False),dict(id='local',origin_m=[1e12,0.,0.],orientation='right-handed-inertial',dynamic=False)]
    add('s02-frames','frames',dict(frames=frames,point_m=[1e12+.25,4.,-3.],**{'from':'root','to':'local'},expected_m=[.25,4.,-3.],camera_m=[1e12,0.,0.],expected_relative_m=[.25,4.,-3.]),'boundary-fixture')
    age=31557600000000000
    add('s03-time','time',dict(base=time(age),plus_ns=time(age,1),plus_ms=time(age,1000000),expected_ns='1',expected_ms='1000000',invalid_seconds=['+1','01','-0','9223372036854775808']),'boundary-fixture')
    regions=['land-'+str(i) for i in range(1,7)]
    planet=entity('planet',mass=10000.,representation=dict(type='layered',layer_ids=['atmosphere','ocean']+regions))
    components=[entity('atmosphere',kind='atmosphere',mass=10.,materials=[dict(species='nitrogen',mass_kg=8.,basis='mass',phase='gas',unknown_remainder=True)]),entity('ocean',kind='ocean',mass=100.,representation=dict(type='layered',layer_ids=['ocean-1','ocean-2'])),entity('ocean-1',kind='zone',mass=40.),entity('ocean-2',kind='zone',mass=60.)]+[entity(x,kind='geological-region',mass=100.,materials=[dict(species='silicate',mass_kg=None,basis='mass',phase='solid',unknown_remainder=True)]) for x in regions]+[entity('surface-field',kind='field',mass=None,representation=dict(type='spatial_field',unit='K',values=[270.,280.,290.,300.,310.,320.],coverage='six synthetic regions')),entity('hypothetical-ecology',kind='hypothetical-descriptor',mass=None,representation=dict(type='population',count=None,hypothetical=True)),entity('material-network',kind='network',mass=None,representation=dict(type='network',node_ids=['ocean','atmosphere']))]
    relations=[{'from':x,'to':'planet','relation':'component_of'} for x in ['atmosphere','ocean']+regions]+[{'from':x,'to':'ocean','relation':'component_of'} for x in ['ocean-1','ocean-2']]
    add('s04-composite','world',world([planet]+components,relations))
    trajectories=[]
    for name,e in [('circle',0.),('ellipse',.3)]:
        a=1000.;mu=1000000.;n=math.sqrt(mu/a**3);samples=[]
        for i in range(17):
            E=2*math.pi*i/16;t=(E-e*math.sin(E))/n;ns=round(t*1e9);secs,nanos=divmod(ns,10**9);rate=n/(1-e*math.cos(E))
            samples.append(dict(time=time(secs,nanos),position_m=[a*(math.cos(E)-e),a*math.sqrt(1-e*e)*math.sin(E),0.],velocity_m_s=[-a*math.sin(E)*rate,a*math.sqrt(1-e*e)*math.cos(E)*rate,0.]))
        trajectories.append(dict(id=name,frame='root',base_revision='r1',validity={'from':samples[0]['time'],'until':samples[-1]['time']},mu_m3_s2=mu,semi_major_m=a,eccentricity=e,samples=samples))
    add('s05-trajectories','trajectory',dict(trajectories=trajectories,acceleration=dict(mass_kg=1e10,distance_m=1000.,g_m3_kg_s2=6.67430e-11,expected_m_s2=6.67430e-7,abs_tolerance=1e-18,rel_tolerance=1e-12)),'analytical-reference')
    w=world([entity('planet'),entity('star',mass=1000.),entity('moon',mass=1.)],[{'from':'moon','to':'star','relation':'component_of'}])
    fields=[dict(id='star-field',source_id='star',acceleration_m_s2=[0.,-2.,0.],frame='root',validity=valid(),coverage='uniform synthetic local region'),dict(id='unknown-field',source_id='planet',acceleration_m_s2=None,frame='root',validity=valid(),coverage='unknown')]
    cases=[]
    def case(name,q,sources=None,error=None):cases.append(dict(id=name,request=q,expected_sources=sources or [],expected_error=error))
    case('explicit',context(explicit=['star']),['star'])
    case('automatic',context(mode='automatic'),['star','unknown-field'])
    case('hybrid',context(mode='hybrid',explicit=['star-field'],policy='prefer_explicit'),['star-field','unknown-field'])
    case('duplicate',context(explicit=['star','star']),error='E_DUPLICATE')
    case('double-count',context(explicit=['star','star-field']),error='E_DOUBLE_COUNT')
    case('aggregate-child',context(explicit=['star','moon']),error='E_DOUBLE_COUNT')
    case('missing-source',context(explicit=['missing']),error='E_MISSING')
    case('unknown-required',context(explicit=['unknown-field'],required=['unknown-field']),error='E_UNKNOWN')
    case('ambiguous-hybrid',context(mode='hybrid',explicit=['star']),error='E_CONTEXT')
    case('excluded',context(mode='automatic',excluded=['star','star-field']),['moon','unknown-field'])
    add('s06-context','context',dict(world=w,fields=fields,cases=cases))
    req=dict(request_id='request-1',base_revision='r1',model_id='fixture-model',model_version='1',operation='describe',context=context())
    bad_model={**req,'model_id':'unknown-model'};bad_budget=json.loads(json.dumps(req));bad_budget['context']['budget']['max_work']=0
    trials=[dict(type='quantity',id='kilogram-not-force',value=1.,unit='kg',semantic='force',expected_error='E_SEMANTIC'),dict(type='quantity',id='unknown-unit',value=1.,unit='parsec',semantic='length',expected_error='E_UNIT'),dict(type='quantity',id='negative-mass',value=-1.,unit='kg',semantic='mass',expected_error='E_RANGE'),dict(type='compare',id='deliberate-mismatch',actual=2.,reference=1.,unit='m',reference_unit='m',abs=1e-12,rel=1e-12,expected_match=False,expected_error=None),dict(type='compare',id='near-zero',actual=1e-13,reference=0.,unit='m',reference_unit='m',abs=1e-12,rel=1e-12,expected_match=True,expected_error=None),dict(type='compare',id='unit-mismatch',actual=1.,reference=1.,unit='kg',reference_unit='N',abs=0.,rel=0.,expected_match=False,expected_error='E_UNIT'),dict(type='compare',id='invalid-tolerance',actual=1.,reference=1.,unit='m',reference_unit='m',abs=-1.,rel=0.,expected_match=False,expected_error='E_RANGE'),dict(type='timestamp',id='bad-epoch',value={**time(),'epoch':'other'},expected_error='E_TIME'),dict(type='request',id='unavailable-model',value=bad_model,expected_error='E_MODEL'),dict(type='request',id='bad-budget',value=bad_budget,expected_error='E_BUDGET'),dict(type='request',id='valid-contract-unavailable-science',value=req,expected_error=None)]
    add('s07-trials','trials',dict(cases=trials),'boundary-fixture')
    proposals=[dict(id='balanced',**{'from':'ocean','to':'atmosphere'},species='water',unit='kg',before=[100.,10.],after=[95.,15.],amount=5.,expected_error=None),dict(id='imbalanced',**{'from':'ocean','to':'atmosphere'},species='water',unit='kg',before=[100.,10.],after=[95.,16.],amount=5.,expected_error='E_BALANCE')]
    add('s08-transfer','transfer',dict(base_revision='r1',proposals=proposals))
    return [('catalog.json',dict(schema_version=1,catalog_id='genesis-r0-v1',files=[n for n,_ in data]))]+data
if __name__=='__main__':
    ROOT.mkdir(exist_ok=True)
    for name,value in generate():(ROOT/name).write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
