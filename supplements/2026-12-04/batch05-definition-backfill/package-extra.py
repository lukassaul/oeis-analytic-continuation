from pathlib import Path
import json,sys,shutil,subprocess,hashlib
R=Path(__file__).parent;batch='batch05-definition-backfill';subprocess.run([sys.executable,str(R/'prepare-next.py')],check=True);subprocess.run([sys.executable,str(R/'build.py'),'decisions-next.json',batch],check=True);D=R/batch;(D/'support').mkdir(exist_ok=True)
for p in (R/'support').glob('*'):shutil.copyfile(p,D/'support'/p.name)
for fn in ['prepare-next.py','verify-next.py','fetch-support.py','support-retrieval.json','package-extra.py']:shutil.copyfile(R/fn,D/fn)
(D/'support-checksums.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (D/'support').glob('*')},indent=2)+'\n')
(D/'primary-chord-scope.json').write_text(json.dumps(dict(url='https://arxiv.org/pdf/1601.05073',version='v1',scope='Introduction and Table1 only; no exact complex-index publication/novelty audit.',definition='Loopless diagrams under rotations, distinct from simple diagrams or rotation-plus-reflection orbits.',diagnostic='Table1 rotation column first8 values checked against actual indices1..8; actual a0=1 retained separately.'),indent=2)+'\n')
elements=[dict(path='supplements/2026-12-04/'+batch+'/'+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in D.rglob('*') if p.is_file()];elements.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'bundle.json').write_text(json.dumps(dict(tree_elements=elements,expected_blobs={e['path']:blob(e['content']) for e in elements})))
