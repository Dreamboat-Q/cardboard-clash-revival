"""Portable script-only build. No installation or private key in this bundle."""
from pathlib import Path
import argparse, hashlib, json, zipfile, subprocess, os, shutil
base=Path(__file__).resolve().parent

def sha(data): return hashlib.sha256(data).hexdigest()

def require(ok,message):
    if not ok: raise SystemExit(message)

cli=argparse.ArgumentParser()
cli.add_argument('--build',action='store_true')
cli.add_argument('--tools',type=Path,help='Android SDK build-tools version directory')
cli.add_argument('--ks',type=Path,help='Your own signing keystore')
cli.add_argument('--alias')
args=cli.parse_args()
info=json.loads((base/'release.json').read_text('utf8'))
apk=base/info['apk']
require(sha(apk.read_bytes())==info['apk_sha256'],'Base APK differs')
src=base/'stable'
script=b''.join((src/name).read_bytes().replace(b'\r\n',b'\n').replace(b'\n',b'\r\n') for name in info['order'])
with zipfile.ZipFile(apk) as z:
    original=z.read('assets/Package/p')
    require(sha(original)==info['runtime_sha256'],'Embedded runtime mismatch')
    require(original==(base/'release/runtime.py').read_bytes(),'Reference runtime differs')
    print('Runtime SHA256',sha(script))
    if not args.build:
        require(script==original,'Source changed. Use --build for intentional edits.')
        print('OK: stable source matches the installed APK byte for byte.')
    else:
        out=base/'out'
        out.mkdir(exist_ok=True)
        unsigned=out/'unsigned.apk'
        with zipfile.ZipFile(unsigned,'w') as target:
            for e in z.infolist():
                if not e.filename.startswith('META-INF/'):
                    target.writestr(e,script if e.filename=='assets/Package/p' else z.read(e))
        print('Unsigned',unsigned)
        if args.tools:
            suffix='.exe' if os.name=='nt' else ''
            java=str(Path(os.environ['JAVA_HOME'])/'bin'/('java'+suffix)) if os.environ.get('JAVA_HOME') else 'java'
            aligned=out/'aligned.apk'
            subprocess.run([str(args.tools/('zipalign'+suffix)),'-f','-p','4',str(unsigned),str(aligned)],check=True)
            if args.ks:
                require(args.alias,'--alias required')
                signer=[java,'-jar',str(args.tools/'lib/apksigner.jar')]
                signed=out/'offline.apk'
                subprocess.run(signer+['sign','--ks',str(args.ks),'--ks-key-alias',args.alias,'--out',str(signed),str(aligned)],check=True)
                subprocess.run(signer+['verify','--verbose',str(signed)],check=True)
                with zipfile.ZipFile(signed) as check:
                    require(check.read('assets/Package/p')==script and check.testzip() is None,'APK integrity error')
                print('Signed and verified',signed)
        elif args.ks: raise SystemExit('--tools required for signing')
