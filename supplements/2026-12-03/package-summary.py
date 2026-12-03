from pathlib import Path
import hashlib,json
R=Path(__file__).parent
names=['STATUS.md','RUN-SUMMARY.json','finish.py','package-summary.py','verified-checkpoints.json','resume.json','verification.json','record-classifications.json','verify-backfill.py','prepare-backfill.py','backfill.py','backfill-diagnostics.json']
elements=[]
for name in names:
 p=R/name;elements.append(dict(path='supplements/2026-12-03/'+name,mode='100644',type='blob',content=p.read_text()))
elements.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(R/'resume.json').read_text()))
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'summary-bundle.json').write_text(json.dumps(dict(tree_elements=elements,expected_blobs={e['path']:blob(e['content']) for e in elements})))
