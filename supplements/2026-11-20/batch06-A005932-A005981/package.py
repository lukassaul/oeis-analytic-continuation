from pathlib import Path
import json,hashlib,sys,shutil
R=Path(__file__).parent;D=R/sys.argv[1];pre='supplements/2026-11-20/'+D.name+'/'
for f in ['shared-proofs.md','build.py','fetch.py','show_entries.py','notes.json','inputs.json','retrieval-times.json','package.py','header.py','tail.py','prepare.py','prepare2.py','handlers2.py','prepare3.py','handlers3.py','fetch-extra.py','retrieval-times-extra.json','prepare4.py','handlers4.py','fetch-fourth.py','retrieval-times-fourth.json','prepare5.py','handlers5.py','fetch-fifth.py','retrieval-times-fifth.json','prepare6.py','handlers6.py','fetch-sixth.py','retrieval-times-sixth.json']:
 shutil.copyfile(R/f,D/f)
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
files=sorted(p for p in D.rglob('*') if p.is_file() and p.name!='manifest.json')
manifest={str(p.relative_to(D)):dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),git_blob_sha=blob(p.read_bytes())) for p in files};(D/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');files.append(D/'manifest.json')
e=[dict(path=pre+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in files];e.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()));(R/'bundle.json').write_text(json.dumps(dict(tree_elements=e,expected_blobs={i['path']:blob(i['content'].encode()) for i in e}),ensure_ascii=False));print(len(e))
