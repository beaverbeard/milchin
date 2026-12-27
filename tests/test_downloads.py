import hashlib,io,json,subprocess,unittest,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'docs/downloads';S=ROOT/'.claude/skills/milchin'
class Downloads(unittest.TestCase):
 def test_shipped_sources_and_pins(self):
  m=json.loads((D/'source-manifest.json').read_text());skill=next(x for x in m['skills'] if x['slug']=='milchin')
  self.assertEqual(skill['version'],json.loads((ROOT/'.claude-plugin/plugin.json').read_text())['version'])
  self.assertEqual(skill['sha256'],hashlib.sha256((D/'milchin.zip').read_bytes()).hexdigest())
  with zipfile.ZipFile(D/'milchin.zip') as z:
   expected={'milchin/'+p.relative_to(S).as_posix() for p in S.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.pyc')}|{'milchin/LICENSE'}
   self.assertEqual(set(z.namelist()),expected)
   for name in z.namelist():
    p=ROOT/'LICENSE' if name=='milchin/LICENSE' else S/name.split('/',1)[1]
    self.assertEqual(z.read(name),p.read_bytes())
   for row in m['files']:
    if row['skill']=='milchin':
     data=z.read(row['package_path']);self.assertEqual(row['sha256'],hashlib.sha256(data).hexdigest())
     self.assertEqual(data,subprocess.check_output(['git','show',row['public_commit']+':'+row['source']],cwd=ROOT))
 def test_collection_and_all_checksums(self):
  m=json.loads((D/'source-manifest.json').read_text())
  with zipfile.ZipFile(D/'editorial-skill-sources.zip') as z:
   self.assertIsNone(z.testzip());self.assertEqual(z.read('source-manifest.json'),(D/'source-manifest.json').read_bytes())
   for skill in m['skills']:
    data=z.read(skill['archive']);self.assertEqual(data,(D/skill['archive']).read_bytes());self.assertEqual(hashlib.sha256(data).hexdigest(),skill['sha256'])
 def test_archive_code_selftest(self):
  import tempfile
  with tempfile.TemporaryDirectory() as tmp:
   with zipfile.ZipFile(D/'milchin.zip') as z:z.extractall(tmp)
   r=subprocess.run(['python3',str(Path(tmp)/'milchin/milchin.py'),'--selftest'],text=True,capture_output=True)
   self.assertEqual(r.returncode,0,r.stdout+r.stderr);self.assertIn('105 PASS, 0 FAIL',r.stdout)
if __name__=='__main__':unittest.main()
