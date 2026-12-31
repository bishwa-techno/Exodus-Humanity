"""Independent bounded interpreter for the generated local structural schema subset.

No Rust calls and no scientific admissibility decisions. JSON Schema annotations
are local; finite parsing, duplicate keys and canonical integers are supplemental.
"""
import json,math,re
from pathlib import Path
MAX_BYTES=1048576
class StructureError(ValueError):pass
def fail(path,reason):raise StructureError(path+': '+reason)
def integer(x):return type(x) is int
def strict_json(raw):
    if len(raw)>MAX_BYTES:fail('$','E_BUDGET bytes')
    def pairs(items):
        result={}
        for k,v in items:
            if k in result:fail('$','E_DUPLICATE JSON key')
            result[k]=v
        return result
    try:
        value=json.loads(raw.decode('utf-8','strict'),object_pairs_hook=pairs,parse_constant=lambda _:fail('$','E_FINITE'))
        def scan(x,depth=0):
            if depth>64:fail('$','E_BUDGET depth')
            if isinstance(x,str):x.encode('utf-8','strict')
            elif type(x) is float and not math.isfinite(x):fail('$','E_FINITE')
            elif isinstance(x,dict):
                for k,v in x.items():scan(k,depth+1);scan(v,depth+1)
            elif isinstance(x,list):
                if len(x)>256:fail('$','E_BUDGET array')
                for v in x:scan(v,depth+1)
        scan(value);return value
    except (UnicodeError,ValueError,RecursionError,OverflowError) as e:raise StructureError(str(e)) from e
def validate(value,schema):
    def walk(x,s,path='$'):
        known={'$ref','$defs','$schema','$id','title','description','type','properties','required','additionalProperties','allOf','anyOf','oneOf','const','enum','items','minItems','maxItems','minLength','maxLength','pattern','minimum','maximum','format'}
        if set(s)-known:fail(path,'unsupported schema keyword')
        if 'format' in s and s['format']!='canonical-i64':fail(path,'unsupported schema format')
        if '$ref' in s:
            ref=s['$ref']
            if not ref.startswith('#/$defs/') or '/' in ref[8:]:fail(path,'nonlocal schema ref')
            return walk(x,schema['$defs'][ref[8:]],path)
        for rule in ['allOf','anyOf','oneOf']:
            if rule in s:
                passed=0
                for branch in s[rule]:
                    try:walk(x,branch,path);passed+=1
                    except StructureError:pass
                if (rule=='allOf' and passed!=len(s[rule])) or (rule=='anyOf' and passed==0) or (rule=='oneOf' and passed!=1):fail(path,rule+' mismatch')
        typ=s.get('type')
        matches={'object':type(x) is dict,'array':type(x) is list,'string':type(x) is str,'integer':integer(x),'number':type(x) in (int,float) and math.isfinite(x),'boolean':type(x) is bool,'null':x is None}
        if typ and not matches.get(typ,False):fail(path,'type '+typ)
        if 'const' in s and (type(x) is not type(s['const']) or x!=s['const']):fail(path,'const')
        if 'enum' in s and not any(type(x) is type(v) and x==v for v in s['enum']):fail(path,'enum')
        if typ=='object':
            props=s.get('properties',{})
            if not set(s.get('required',[]))<=set(x):fail(path,'missing field')
            if s.get('additionalProperties') is False and set(x)-set(props):fail(path,'unknown field')
            for key,v in x.items():
                if key in props:walk(v,props[key],path+'.'+key)
        if typ=='array':
            if not s.get('minItems',0)<=len(x)<=s.get('maxItems',256):fail(path,'array bound')
            for i,v in enumerate(x):walk(v,s['items'],path+f'[{i}]')
        if typ=='string':
            if not s.get('minLength',0)<=len(x)<=s.get('maxLength',MAX_BYTES):fail(path,'string bound')
            if 'pattern' in s and re.fullmatch(s['pattern'].removeprefix('^').removesuffix('$'),x) is None:fail(path,'pattern')
            if s.get('format')=='canonical-i64':
                if not -(1<<63)<=int(x)<(1<<63):fail(path,'i64 range')
        if typ in ['integer','number']:
            if 'minimum' in s and x<s['minimum']:fail(path,'minimum')
            if 'maximum' in s and x>s['maximum']:fail(path,'maximum')
    walk(value,schema);return value
def decode(raw,schemas=None):
    value=strict_json(raw);version=value.get('schema_version') if type(value) is dict else None
    if type(version) is not int or version not in (1,2):fail('$','unsupported version')
    directory=Path(schemas) if schemas else Path(__file__).parent/'schemas'
    schema=json.loads((directory/f'foundation-v{version}.schema.json').read_text(encoding='utf-8'))
    return validate(value,schema)
