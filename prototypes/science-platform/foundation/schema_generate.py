"""Publish structural JSON Schema from the reviewed Rust v1 contract declarations.

This is tooling for the wire schema, NOT independent scientific reference data.
Semantic frame/time/context/balance constraints remain Rust validation rules.
"""
import json,re
from pathlib import Path
ROOT=Path(__file__).parent
def generate(version=1):
    defs={}
    def ref(name):return {'$ref':'#/$defs/'+name}
    def typ(t):
        t=t.strip()
        if t.startswith('Option<'):return {'anyOf':[typ(t[7:-1]),{'type':'null'}]}
        if t.startswith('List<'):return {'type':'array','maxItems':256,'items':typ(t[5:-1])}
        if t.startswith('Box<'):return typ(t[4:-1])
        if t=='String':return {'type':'string','maxLength':1048576}
        if t=='f64':return {'type':'number'}
        if t in ['u32','u64']:return {'type':'integer','minimum':0,'maximum':2**(32 if t=='u32' else 64)-1}
        if t=='bool':return {'type':'boolean'}
        if t.startswith('['):
            inner,n=t[1:-1].split(';');return {'type':'array','items':typ(inner),'minItems':int(n),'maxItems':int(n)}
        return ref(t)
    def obj(fields):return {'type':'object','additionalProperties':False,'required':list(fields),'properties':fields}
    def variant(tag,fields):return obj({'type':{'const':tag},**{k:typ(v) for k,v in fields.items()}})
    text=(ROOT/'src/contracts.rs').read_text()
    for name,body in re.findall(r'contract!\((\w+)\s*\{(.*?)\}\);',text,re.S):
        fields={}
        for declaration in body.split(','):
            if declaration.strip():k,t=declaration.strip().split(':',1);fields[k]=typ(t)
        defs[name]=obj(fields)
    identifier={'type':'string','pattern':'^[a-z0-9_.-]{1,64}$','maxLength':64}
    defs['ScientificTime']=obj({'seconds':{'type':'string','pattern':'^(0|-?[1-9][0-9]*)$','maxLength':20,'format':'canonical-i64'},'nanos':{'type':'integer','minimum':0,'maximum':999999999},'epoch':dict(identifier),'scale':dict(identifier)})
    defs['TimeWire']=ref('ScientificTime')
    defs['ContextMode']={'enum':['explicit','automatic','hybrid']}
    defs['Payload']={'oneOf':[obj({'kind':{'const':tag},'data':ref(name)}) for tag,name in [('world','World'),('frames','FrameFixture'),('time','TimeFixture'),('trajectory','Trajectories'),('context','ContextFixture'),('trials','Trials'),('transfer','TransferFixture')]]}
    defs['Representation']={'oneOf':[variant(tag,fields) for tag,fields in [('lumped',{}),('layered',{'layer_ids':'List<String>'}),('spatial_field',{'unit':'String','values':'List<f64>','coverage':'String'}),('population',{'count':'Option<u64>','hypothetical':'bool'}),('network',{'node_ids':'List<String>'})]]}
    defs['Trial']={'oneOf':[variant(tag,fields) for tag,fields in [
        ('quantity',dict(id='String',value='f64',unit='String',semantic='String',expected_error='Option<String>')),
        ('compare',dict(id='String',actual='f64',reference='f64',unit='String',reference_unit='String',abs='f64',rel='f64',expected_match='bool',expected_error='Option<String>')),
        ('timestamp',dict(id='String',value='ScientificTime',expected_error='Option<String>')),
        ('request',dict(id='String',value='CalculationRequest',expected_error='Option<String>'))]]}
    defs['Fixture']['properties']['schema_version']={'type':'integer','const':1};defs['Catalog']['properties']['schema_version']={'type':'integer','const':1}
    defs['Fixture']['properties']['fixture_id']={'type':'string','pattern':'^[a-z0-9_.-]{1,64}$'}
    if version==2:
        text=(ROOT/'src/effects.rs').read_text()
        for name,body in re.findall(r'dto!\((\w+)\s*\{(.*?)\}\);',text,re.S):
            fields={}
            for declaration in body.split(','):
                if declaration.strip():k,t=declaration.strip().split(':',1);fields[k]=typ(t)
            defs[name]=obj(fields)
        for name,values in [('Effect',['gravitational_acceleration','magnetic_flux_density','thermal_irradiance','unavailable']),('Role',['resolved_entity','prescribed_field','aggregate','subject_input']),('Scope',['entity','subtree','independent'])]:defs[name]={'enum':values}
        defs['FieldValue']={'oneOf':[variant('vector',dict(components='[f64;3]',unit='String')),variant('scalar',dict(value='f64',unit='String')),variant('unknown',dict(unit='String'))]}
        defs['EffectFixture']['properties']['schema_version']={'type':'integer','const':2};defs['EffectPayload']['properties']['kind']={'type':'string','const':'effect_context'}
    def nested_definitions(node):
        yield node
        for value in node.values():
            if isinstance(value,dict):yield from nested_definitions(value)
            elif isinstance(value,list):
                for item in value:
                    if isinstance(item,dict):yield from nested_definitions(item)
    for definition in list(nested_definitions(defs)):
        for key,field in definition.get('properties',{}).items():
            if field.get('type')=='string' and (key=='id' or key.endswith('_id') or key in ['frame','subject','from','to','revision','base_revision']):field.update(identifier)
            if field.get('type')=='string' and key in ['species','kind'] and 'const' not in field:field.update(identifier)
            if field.get('type')=='array' and key in ['layer_ids','node_ids','entity_ids','model_ids','state_refs','explicit','excluded','required','expected_sources']:field['items']=dict(identifier)
    defs['World']['properties']['entities']['maxItems']=64
    if version==2:defs['EffectCase']['properties']['contributors']['maxItems']=64
    return {'$schema':'https://json-schema.org/draft/2020-12/schema','$id':f'urn:genesis:r0:foundation:v{version}','title':f'Genesis structural fixture contracts v{version}','description':'Local structural subset plus strict Unicode/duplicate-key/finite/lexical-integer rules; 1 MiB and depth 64. Scientific admissibility belongs only to Rust. V1 type/schema bug fixes preserve canonical S01-S08; v2 is an explicit effect-accounting extension.','allOf':[ref('Fixture' if version==1 else 'EffectFixture')],'$defs':defs}
if __name__=='__main__':
    out=ROOT/'schemas';out.mkdir(exist_ok=True)
    for version in (1,2):(out/f'foundation-v{version}.schema.json').write_text(json.dumps(generate(version),indent=2)+'\n',encoding='utf-8',newline='\n')
