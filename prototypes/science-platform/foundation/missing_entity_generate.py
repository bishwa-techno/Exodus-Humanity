"""S10 final-correction extension: missing references, no change to S09 history."""
import copy,json
from pathlib import Path
ROOT=Path(__file__).parent
def generate(base=ROOT):
 original=json.loads((base/'fixtures/extensions/s09-effect-context-v2.json').read_text());data=original['payload']['data'];by={c['id']:c for c in data['cases']};cases=[]
 def add(name,basis,key,mode=None,excluded=False,unselected=False,reverse=False,rename=None):
  c=copy.deepcopy(by[basis]);c['id']='final-'+name;c['expected_sources']=[];c['expected_error']='E_MISSING'
  bad=next(x for x in c['contributors'] if x['id']==key);bad['entity_id']='absent-entity'
  if mode:c['request']['mode']=mode
  if excluded:c['request']['excluded']=[key]
  if unselected:c['request']['explicit']=[x for x in c['request']['explicit'] if x!=key]
  if rename:
   old=bad['id'];bad['id']=rename;bad['representation_id']=rename+'-representation'
   for field in ['explicit','excluded','required']:c['request'][field]=[rename if x==old else x for x in c['request'][field]]
  if reverse:c['contributors'].reverse();c['request']['explicit'].reverse()
  cases.append(c)
 add('a-explicit-single','known-required','star-gravity')
 add('b-explicit-later-pair','same-effect-duplicate','star-gravity-copy')
 add('c-automatic-candidate','automatic','moon-gravity')
 add('d-hybrid-automatic-candidate','hybrid','star-magnetic')
 add('e-explicit-reversed','same-effect-duplicate','star-gravity-copy',reverse=True)
 add('e-explicit-earlier-key','same-effect-duplicate','star-gravity-copy',rename='aaa-invalid')
 add('e-automatic-reversed','automatic','moon-gravity',reverse=True)
 add('e-hybrid-reversed-late-key','hybrid','star-magnetic',reverse=True,rename='zzz-invalid')
 add('f-excluded-automatic','automatic','moon-gravity',excluded=True)
 add('f-excluded-hybrid','hybrid','moon-gravity',excluded=True)
 add('f-unselected-explicit','distinct-effects','star-magnetic',unselected=True)
 add('f-excluded-explicit','distinct-effects','star-magnetic',unselected=True,excluded=True)
 return dict(schema_version=2,fixture_id='s10-missing-entity-v2',evidence='synthetic-fixture',provenance='missing_entity_generate.py v2 final correction; all supplied entity references must exist, including excluded/unselected; no force engine',payload=dict(kind='effect_context',data=dict(world=copy.deepcopy(data['world']),cases=cases)))
if __name__=='__main__':
 p=ROOT/'fixtures/extensions/s10-missing-entity-v2.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(generate(),indent=2)+'\n',encoding='utf-8',newline='\n')
