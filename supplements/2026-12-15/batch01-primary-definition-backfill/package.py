from pathlib import Path
import json,hashlib
R=Path(__file__).parent;D=R/'batch01-primary-definition-backfill';P=json.load(open(D/'resume.json'));Q=json.load(open(R/'old-queue.json'));ids=['A003322','A008403'];Q['entries']=[e for e in Q['entries'] if e['oeis'] not in ids];assert {e['oeis'] for e in Q['entries']}==set(P['pending_definition_gaps_inherited_and_new']+P['historical_gap_backfill_pending']);Q.update(run_date='2026-12-15',actual_new_screens=2,scope='Two newly screened definitions removed; all other histories retained.')
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
save(D/'pending-definition-attempts.json',Q);P['pending_definition_attempts']='supplements/2026-12-15/batch01-primary-definition-backfill/pending-definition-attempts.json';save(D/'resume.json',P)
for n in ['package.py']: (D/n).write_text((R/n).read_text())
save(D/'source-checksums.json',{str(p.relative_to(D)):hashlib.sha256(p.read_bytes()).hexdigest() for p in D.rglob('*') if p.is_file() and p.name!='source-checksums.json'})
es=[dict(path='supplements/2026-12-15/batch01-primary-definition-backfill/'+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in D.rglob('*') if p.is_file()];es.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()));save(R/'bundle.json',dict(tree_elements=es,expected_blobs={e['path']:hashlib.sha1(b'blob '+str(len(e['content'].encode())).encode()+b'\0'+e['content'].encode()).hexdigest() for e in es}));print(dict(files=len(es),pending=len(Q['entries'])))
