"""Dry-run by default. Explicitly approved temporary local CA/cert generation only.

Installs no trust and changes no firewall. Transfer ONLY the public .cer to devices.
"""
import argparse
import ipaddress
import json
from pathlib import Path
import subprocess
from run import ROOT


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ip',required=True);p.add_argument('--create',action='store_true');a=p.parse_args()
    ip=ipaddress.ip_address(a.ip)
    if ip.version!=4 or ip.is_unspecified or ip.is_loopback or not ip.is_private:raise SystemExit('Use this PC\'s explicit private LAN IPv4 address')
    target=ROOT/'.local/ios-certificates'
    print('Plan: 3-day private test CA + SAN HTTPS leaf for the supplied PC address. Existing Git OpenSSL; 0 downloads, <100 KB. No automatic trust/firewall changes.')
    if not a.create:return
    if target.exists():raise SystemExit('Target already exists; preserve/review existing certificates rather than overwrite')
    openssl=Path(r'C:\Program Files\Git\usr\bin\openssl.exe')
    if not openssl.is_file():raise SystemExit('Existing Git OpenSSL not found; no software installed')
    target.mkdir(parents=True)
    ext=target/'server.ext';ext.write_text(f'basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\nsubjectAltName=IP:{ip},IP:127.0.0.1,DNS:localhost\n')
    commands=[['req','-x509','-newkey','rsa:3072','-noenc','-sha256','-days','3','-subj','/CN=Genesis 01D temporary test CA','-addext','basicConstraints=critical,CA:TRUE','-addext','keyUsage=critical,keyCertSign,cRLSign','-keyout','ca.key','-out','ca.pem'],
              ['req','-newkey','rsa:3072','-noenc','-sha256','-subj','/CN=Genesis 01D local test server','-keyout','server.key','-out','server.csr'],
              ['x509','-req','-in','server.csr','-CA','ca.pem','-CAkey','ca.key','-CAcreateserial','-days','3','-sha256','-extfile','server.ext','-out','server.pem'],
              ['x509','-in','ca.pem','-outform','DER','-out','Genesis-01D-Temporary-CA.cer']]
    for args in commands:subprocess.run([str(openssl),*args],cwd=target,check=True,capture_output=True)
    subprocess.run([str(openssl),'verify','-CAfile','ca.pem','server.pem'],cwd=target,check=True)
    (target/'usage.json').write_text(json.dumps({'expires_after_days':3,'temporary_experiment':True,'trust_installed_by_script':False,'public_device_file':'Genesis-01D-Temporary-CA.cer','private_keys_must_remain_local':['ca.key','server.key']},indent=2))
    print('Created local certificate files. Transfer ONLY Genesis-01D-Temporary-CA.cer. Device trust still requires explicit manual approval/steps; no listener started.')


if __name__=='__main__':main()
