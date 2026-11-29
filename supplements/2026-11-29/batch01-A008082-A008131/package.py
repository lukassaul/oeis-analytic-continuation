from pathlib import Path
import json,hashlib,sys
R=Path(__file__).parent;D=R/sys.argv[1];pre='supplements/2026-11-29/'+D.name+'/'
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
f=sorted(p for p in D.rglob('*') if p.is_file() and p.name!='manifest.json');m={str(p.relative_to(D)):dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),git_blob_sha=blob(p.read_bytes())) for p in f};(D/'manifest.json').write_text(json.dumps(m,indent=2)+'\n');f.append(D/'manifest.json');e=[dict(path=pre+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in f];e.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()));(R/'bundle.json').write_text(json.dumps(dict(tree_elements=e,expected_blobs={v['path']:blob(v['content'].encode()) for v in e}),ensure_ascii=False));print(len(e))


