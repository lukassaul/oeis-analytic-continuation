from pathlib import Path
import json,sys,subprocess,shutil,hashlib
R=Path(__file__).parent;fn,batch=sys.argv[1:];subprocess.run(['python',str(R/'build.py'),fn,batch],check=True);D=R/batch;(D/'java').mkdir(exist_ok=True);dec=json.load(open(R/fn));ledger=json.load(open(D/'ledger.json'));pin='99286179ae5dddb69cc2c6418f770e66da092bd3';checks={}
for e in ledger['entries']:
 a=e['oeis'];f=R/'java'/f'{a}.java'
 if f.exists():
  shutil.copyfile(f,D/'java'/f.name);checks[f.name]=hashlib.sha256(f.read_bytes()).hexdigest();e['research_record']['implementation_provenance']=dict(commit=pin,url=f'https://raw.githubusercontent.com/archmageirvine/joeis/{pin}/src/irvine/oeis/a{a[1:4]}/{a}.java',sha256=checks[f.name])
 e['research_record']['audit_scope']+=' Pinned class inspected; primary publication contents and dependency equivalence proofs unassessed unless explicitly stated.'
(D/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n');(D/'java-checksums.json').write_text(json.dumps(checks,indent=2)+'\n');p=json.load(open(D/'resume.json'));p['ledger_sha256']=hashlib.sha256((D/'ledger.json').read_bytes()).hexdigest();(D/'resume.json').write_text(json.dumps(p,indent=2)+'\n')
for f in [fn,'package.py','prepare.py','fetch.py','initial-resume.json']:
 shutil.copyfile(R/f,D/f)
elems=[dict(path='supplements/2026-12-07/'+batch+'/'+str(f.relative_to(D)),mode='100644',type='blob',content=f.read_text()) for f in D.rglob('*') if f.is_file()];elems.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(s):b=s.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'bundle.json').write_text(json.dumps(dict(tree_elements=elems,expected_blobs={e['path']:blob(e['content']) for e in elems})))
