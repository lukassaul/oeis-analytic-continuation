from pathlib import Path
import hashlib,json
r=Path(__file__).parent;pre='supplements/2026-11-15/batch01-A005192-A005211'
def gh(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def files():return sorted(p for p in r.rglob('*') if p.is_file() and p.name not in ('manifest.json','canonical-resume.json') and '__pycache__' not in p.parts)
(r/'manifest.json').write_text(json.dumps({str(p.relative_to(r)):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'git_blob_sha':gh(p.read_bytes())} for p in files()},indent=2)+'\n')
b=[dict(path=pre+'/'+str(p.relative_to(r)),mode='100644',type='blob',content=p.read_text(),expected_blob_sha=gh(p.read_bytes())) for p in files()+[r/'manifest.json']]
p=r/'canonical-resume.json';b.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=p.read_text(),expected_blob_sha=gh(p.read_bytes())))
o=r.parent/'publish-bundle15.json';o.write_text(json.dumps(b,ensure_ascii=False));print(json.dumps(dict(files=len(b),characters=len(o.read_text()))))
