from pathlib import Path
import json,hashlib,sys
R=Path(__file__).parent;D=R/sys.argv[1];pre='supplements/2026-12-03/'+D.name+'/'
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
files=sorted(p for p in D.rglob('*') if p.is_file());elements=[dict(path=pre+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in files];elements.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()));(R/'bundle.json').write_text(json.dumps(dict(tree_elements=elements,expected_blobs={e['path']:blob(e['content'].encode()) for e in elements})))


