from pathlib import Path
import json,hashlib,sys,shutil
R=Path(__file__).parent;D=R/sys.argv[1]
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
for f in ['decide.py','polygon-diagnostic.py','verify.py','package.py','fetch.py','fetch2.py','fetch3.py','retrieval.json','retrieval2.json','retrieval3.json','primary-scope.json','start-time.json','chambers.py','chamber-diagnostics.json']:
 if (R/f).exists():shutil.copyfile(R/f,D/f)
save(D/'all-checksums.json',{str(p.relative_to(D)):hashlib.sha256(p.read_bytes()).hexdigest() for p in D.rglob('*') if p.is_file() and p.name!='all-checksums.json'})
elems=[dict(path='supplements/2026-12-11/'+D.name+'/'+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in D.rglob('*') if p.is_file()]
elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(s):
 b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
save(R/'bundle.json',dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content']) for e in elems}));print(dict(files=len(elems),bytes=sum(len(e['content']) for e in elems)))
