"""Bounded Windows loopback readiness; never retries a scientific calculation."""
import json,time,urllib.error,urllib.parse,urllib.request
from runtime import ProbeError
def wait_identity(url,expected,timeout=5):
    value=urllib.parse.urlsplit(url)
    if value.scheme!='http' or value.hostname!='127.0.0.1' or value.username or value.password or not value.port or not 1024<=value.port<=65535 or value.query or value.fragment:raise ProbeError('Visual identity URL must be owned IPv4 loopback')
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}));deadline=time.monotonic()+timeout;attempts=0;last='not reached'
    while time.monotonic()<deadline:
        attempts+=1
        try:
            with opener.open(url,timeout=min(.5,max(.001,deadline-time.monotonic()))) as response:
                actual=json.loads(response.read(65537))
                if response.status==200 and actual==expected:return {'status':'READY','attempts':attempts,'identity_verified':True}
                last='identity mismatch'
        except (OSError,ValueError,urllib.error.URLError) as e:last=type(e).__name__
        time.sleep(min(.1,max(0,deadline-time.monotonic())))
    raise ProbeError('Windows loopback readiness deadline: '+last)
