from pathlib import Path
import json,hashlib,sys
R=Path(__file__).parent;D=R/sys.argv[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
ledger=json.loads((D/'ledger.json').read_text())
if (D/'primary-scope.json').exists():
 for e in ledger['entries']:
  n=int(e['oeis'][1:]);k='atkin' if n in [3296,3297] else 'lunnon' if 6754<=n<=6757 else 'percolation' if n in list(range(6727,6735))+list(range(6736,6743))+[6809] else None
  if k:
   e['research_record']['definition_recovery_primary_evidence']={'shared_record':'primary-scope.json','section':k,'sha256':sha((D/'primary-scope.json').read_bytes()),'scope':'Definition/index normalization only; full coefficient-index literature audit remains unassessed.'}
save(D/'ledger.json',ledger);resume=json.loads((D/'resume.json').read_text());resume['ledger_sha256']=sha((D/'ledger.json').read_bytes());save(D/'resume.json',resume)
manifest={str(f.relative_to(D)):sha(f.read_bytes()) for f in D.rglob('*') if f.is_file() and f.name!='all-checksums.json'};save(D/'all-checksums.json',manifest)
elems=[dict(path='supplements/2026-12-07/'+D.name+'/'+str(f.relative_to(D)),mode='100644',type='blob',content=f.read_text()) for f in D.rglob('*') if f.is_file()];elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(s):
 b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
save(R/'bundle.json',dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content']) for e in elems}))
print({'files':len(elems),'ledger_sha256':resume['ledger_sha256']})
