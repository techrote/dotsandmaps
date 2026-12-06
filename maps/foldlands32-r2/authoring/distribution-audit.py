"""Verify the launch files and immutable bytes, not a claim of Windows execution."""
from pathlib import Path
import json,zipfile,hashlib,re,posixpath
R=Path(__file__).resolve().parent; out=R/'release'
manifest=json.loads((R/'ship/manifest.json').read_text())
checks=json.loads((out/'save-checksums.json').read_text())
labels=[s['label'] for s in manifest['sectors']]
def hash(b):return hashlib.sha256(b).hexdigest()
zip_path=out/'foldlands-r2-comfort-windows.zip'
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None
 names=z.namelist();assert len(set(names))==len(names)
 assert not any(n.startswith(('/', '\\')) or posixpath.normpath(n)!=n or n.startswith('../') for n in names)
 saves=[n for n in names if n.startswith('setup-')]
 assert len(saves)==16 and all(n.startswith('setup-fl2-') for n in saves)
 assert z.read('SECTOR-LIST.txt').decode().splitlines()==labels
 launcher=z.read('launch-portrait.gd').decode()
 install=z.read('Install All and Open 01.bat').decode()
 assert 'fc /b' in install and 'copy /b /-y' in install
 assert 'bool(doc.presentation.enabled)' in launcher
 assert 'wb.strata.presenter.effective_visible(layer)' in launcher
 for i,k in enumerate(labels):
  n='setup-'+k+'.json'
  b=z.read(n)
  assert hash(b)==checks[k]['sha256'] and launcher.count(checks[k]['sha256'])==1
  assert install.count(n)==2 # preflight checksum and copy block
  bat=z.read(f'Open {i+1:02d} - {manifest["sectors"][i]["title"]}.bat').decode()
  assert f'set "LABEL={k}"' in bat and 'fc /b' in bat and 'copy /b /-y' in bat
receipt={'ship_zip_sha256':hash(zip_path.read_bytes()),'exact_saves':16,'static_bat_checks':['sixteen separate new label names','archive paths safe','preflight compare before all copies','refuse differing same-label save','launcher requires exact SHA256 and Play-only default'],'scope':'static Windows script/ZIP verification; packaged loader exercised separately on Linux'}
(out/'evidence'/'distribution-audit.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt)
