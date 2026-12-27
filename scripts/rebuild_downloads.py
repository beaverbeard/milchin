"""Refresh only Milchin's downloadable sources; preserve the other seven ZIPs."""
from pathlib import Path
import hashlib,io,json,subprocess,zipfile
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'docs/downloads';S=ROOT/'.claude/skills/milchin'
def sha(data):return hashlib.sha256(data).hexdigest()
def pack(files):
 out=io.BytesIO()
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for name,data in sorted(files.items()):
   info=zipfile.ZipInfo(name,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data)
 return out.getvalue()
def main():
 pin=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip()
 manifest=json.loads((D/'source-manifest.json').read_text())
 with zipfile.ZipFile(D/'editorial-skill-sources.zip') as z:collection={n:z.read(n) for n in z.namelist()}
 payload={'milchin/'+p.relative_to(S).as_posix():p.read_bytes() for p in S.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.pyc')}
 payload['milchin/LICENSE']=(ROOT/'LICENSE').read_bytes()
 for row in manifest['files']:
  if row['skill']!='milchin':continue
  data=payload[row['package_path']]
  assert data==subprocess.check_output(['git','-C',str(ROOT),'show',pin+':'+row['source']]),'Commit the skill sources before rebuilding'
  row.update(sha256=sha(data),safe_snapshot_sha256=sha(data),public_commit=pin,public_file_url='https://github.com/beaverbeard/milchin/blob/'+pin+'/'+row['source'])
 archive=pack(payload);(D/'milchin.zip').write_bytes(archive)
 row=next(x for x in manifest['skills'] if x['slug']=='milchin');row.update(sha256=sha(archive),version=json.loads((ROOT/'.claude-plugin/plugin.json').read_text())['version'],public_commit=pin)
 raw=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode();(D/'source-manifest.json').write_bytes(raw)
 collection.update({'milchin.zip':archive,'source-manifest.json':raw});(D/'editorial-skill-sources.zip').write_bytes(pack(collection))
 print('Refreshed Milchin sources at',pin)
if __name__=='__main__':main()
