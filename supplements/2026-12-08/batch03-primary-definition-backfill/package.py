from pathlib import Path
import json,hashlib,sys,shutil
R=Path(__file__).parent;D=R/sys.argv[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
(D/'sources-programs').mkdir(exist_ok=True)
if any(e['oeis'] in ['A002976','A006142','A006143','A006144'] for e in json.load(open(D/'ledger.json'))['entries']):shutil.copyfile(R/'primary/saw.txt',D/'sources-programs/a002976.cpp.txt')
for f in ['package.py','primary-retrieval.json','primary-retrieval2.json','primary-retrieval3.json']:
 shutil.copyfile(R/f,D/f)
save(D/'all-checksums.json',{str(p.relative_to(D)):sha(p) for p in D.rglob('*') if p.is_file() and p.name!='all-checksums.json'})
elems=[dict(path='supplements/2026-12-08/'+D.name+'/'+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in D.rglob('*') if p.is_file()]
elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(s):
 b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
save(R/'bundle.json',dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content']) for e in elems}))
print({'files':len(elems),'bytes':sum(len(e['content']) for e in elems)})
