import io,json,unittest,urllib.error
from unittest.mock import patch
from runtime import ProbeError
from visual_readiness import wait_identity
class ReadinessTests(unittest.TestCase):
    expected={'instance':'fixture','source':'source','config':'config','component':'fixture'}
    def response(self,value):
        r=io.BytesIO(json.dumps(value).encode());r.status=200;return r
    def test_transient_forwarding_waits_for_exact_identity(self):
        with patch('visual_readiness.urllib.request.build_opener') as factory,patch('visual_readiness.time.sleep'):
            factory.return_value.open.side_effect=[urllib.error.URLError('not yet'),self.response(self.expected)]
            self.assertEqual(wait_identity('http://127.0.0.1:12345/identity',self.expected)['attempts'],2)
    def test_wrong_identity_never_readies(self):
        with patch('visual_readiness.urllib.request.build_opener') as factory:
            factory.return_value.open.side_effect=lambda *a,**k:self.response({'wrong':True})
            with self.assertRaisesRegex(ProbeError,'identity mismatch'):wait_identity('http://127.0.0.1:12345/identity',self.expected,timeout=.01)
    def test_foreign_and_credential_urls_reject_before_connection(self):
        with patch('visual_readiness.urllib.request.build_opener') as factory:
            for url in ['http://example.com:12345/identity','https://127.0.0.1:12345/identity','http://user@127.0.0.1:12345/identity','http://127.0.0.1:80/identity']:
                with self.assertRaises(ProbeError):wait_identity(url,self.expected)
            factory.assert_not_called()
