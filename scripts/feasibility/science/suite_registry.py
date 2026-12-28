"""Validated dispatch metadata; manifests cannot import code or execute shell text."""
from runtime import ProbeError,Unavailable

def select_suites(manifest,selection,profile,handlers):
    suites=manifest['suites'];deferred=[];applicable=[]
    if selection!='all' and selection not in suites:raise Unavailable('Unknown suite: '+selection)
    for name,entry in suites.items():
        if not entry.get('available'):
            deferred.append({'suite':name,'status':'NOT AVAILABLE','reason':entry.get('reason')})
            if name==selection:raise Unavailable(entry.get('reason','Suite unavailable'))
            continue
        if profile not in entry.get('profiles',[]):
            deferred.append({'suite':name,'status':'NOT APPLICABLE','profile':profile})
            if name==selection:raise Unavailable('Suite not applicable to '+profile)
            continue
        if not isinstance(entry.get('builds'),list) or any(b not in manifest['builds'] for b in entry['builds']):raise ProbeError('Invalid build prerequisites: '+name)
        if not isinstance(entry.get('include_all'),bool) or not isinstance(entry.get('required'),bool):raise ProbeError('Missing suite inclusion policy: '+name)
        if entry['required'] and not entry['include_all']:raise ProbeError('Mandatory suite excluded from all: '+name)
        handler=handlers.get(entry.get('handler'))
        if not callable(handler):raise ProbeError('Available suite has no registered handler: '+name)
        if selection==name or selection=='all' and entry['include_all']:applicable.append((name,entry,handler))
    applicable.sort(key=lambda item:(item[1].get('order',100),item[0]))
    if not applicable:raise ProbeError('No executable suites for selected profile')
    return applicable,deferred

def outcome(checks,required=True):
    if not checks:return 'BLOCKED'
    if any(c['status'] in ('FAIL','ERROR','UNEXPECTED_SUCCESS') for c in checks):return 'FAIL'
    if any(c['status']=='BLOCKED' or c.get('required',required) and c['status']!='PASS' or c['status']=='SKIP' and not c.get('required',required) and not c.get('justification') for c in checks):return 'BLOCKED'
    return 'PASS'
