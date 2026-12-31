"""Publish structural JSON Schema from the reviewed Rust v1 contract declarations.

This is tooling for the wire schema, NOT independent scientific reference data.
Semantic frame/time/context/balance constraints remain Rust validation rules.
"""
import json,re
from pathlib import Path
ROOT=Path(__file__).parent
def generate():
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
    defs['ScientificTime']=obj({'seconds':{'type':'string','pattern':'^(0|-?[1-9][0-9]*)$','maxLength':20},'nanos':{'type':'integer','minimum':0,'maximum':999999999},'epoch':{'const':'genesis-epoch'},'scale':{'const':'coordinate'}})
    defs['ContextMode']={'enum':['explicit','automatic','hybrid']}
    defs['Payload']={'oneOf':[obj({'kind':{'const':tag},'data':ref(name)}) for tag,name in [('world','World'),('frames','FrameFixture'),('time','TimeFixture'),('trajectory','Trajectories'),('context','ContextFixture'),('trials','Trials'),('transfer','TransferFixture')]]}
    defs['Representation']={'oneOf':[variant(tag,fields) for tag,fields in [('lumped',{}),('layered',{'layer_ids':'List<String>'}),('spatial_field',{'unit':'String','values':'List<f64>','coverage':'String'}),('population',{'count':'Option<u64>','hypothetical':'bool'}),('network',{'node_ids':'List<String>'})]]}
    defs['Trial']={'oneOf':[variant(tag,fields) for tag,fields in [
        ('quantity',dict(id='String',value='f64',unit='String',semantic='String',expected_error='Option<String>')),
        ('compare',dict(id='String',actual='f64',reference='f64',unit='String',reference_unit='String',abs='f64',rel='f64',expected_match='bool',expected_error='Option<String>')),
        ('timestamp',dict(id='String',value='ScientificTime',expected_error='Option<String>')),
        ('request',dict(id='String',value='CalculationRequest',expected_error='Option<String>'))]]}
    defs['Fixture']['properties']['schema_version']={'const':1};defs['Catalog']['properties']['schema_version']={'const':1}
    defs['Fixture']['properties']['fixture_id']={'type':'string','pattern':'^[a-z0-9_.-]{1,64}$'}
    return {'$schema':'https://json-schema.org/draft/2020-12/schema','$id':'urn:genesis:r0:foundation:v1','title':'Genesis R0 structural fixture contracts v1','description':'Strict structural schema; 1 MiB transport limit and semantic constraints enforced separately. Negative trials intentionally contain invalid semantic input. No scientific model execution.','allOf':[ref('Fixture')],'$defs':defs}
if __name__=='__main__':
    out=ROOT/'schemas';out.mkdir(exist_ok=True);(out/'foundation-v1.schema.json').write_text(json.dumps(generate(),indent=2)+'\n',encoding='utf-8',newline='\n')
