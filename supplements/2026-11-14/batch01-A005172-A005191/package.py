from pathlib import Path
import hashlib,json
r=Path(__file__).parent;prefix='supplements/2026-11-14/batch01-A005172-A005191'
def h(b):return hashlib.sha256(b).hexdigest()
def gh(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def files():return sorted(p for p in r.rglob('*') if p.is_file() and p.name not in ('manifest.json','canonical-resume.json') and '__pycache__' not in p.parts)
(r/'manifest.json').write_text(json.dumps({str(p.relative_to(r)):{'sha256':h(p.read_bytes()),'git_blob_sha':gh(p.read_bytes())} for p in files()},indent=2)+'\n')
b=[dict(path=prefix+'/'+str(p.relative_to(r)),mode='100644',type='blob',content=p.read_text(),expected_blob_sha=gh(p.read_bytes())) for p in files()+[r/'manifest.json']]
p=r/'canonical-resume.json';b.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=p.read_text(),expected_blob_sha=gh(p.read_bytes())))
o=r.parent/'publish-bundle14.json';o.write_text(json.dumps(b,ensure_ascii=False));print(json.dumps(dict(files=len(b),characters=len(o.read_text()))))
