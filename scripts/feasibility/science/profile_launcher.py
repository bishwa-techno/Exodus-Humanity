"""Named profile shortcuts; lifecycle behavior remains in the common bridge."""
import subprocess,sys
from pathlib import Path

def main():
    profile=sys.argv[1]
    if profile not in ('wsl','container','kubernetes'):raise SystemExit('Unsupported shortcut profile')
    args=sys.argv[2:]
    if any(value=='--profile' or value.startswith('--profile=') for value in args):
        print('This launcher fixes its environment. Use science-wsl.bat, science-docker.bat or science-kubernetes.bat to select another environment.')
        return 2
    if not args or args[0].startswith('-'):args=['run',*args]
    return subprocess.call([sys.executable,str(Path(__file__).with_name('bridge.py')),*args,'--profile',profile])

if __name__=='__main__':raise SystemExit(main())
