from pathlib import Path
import json,hashlib,sys,shutil
R=Path(__file__).parent;D=R/sys.argv[1];pre='supplements/2026-11-19/'+D.name+'/'
for f in ['shared-proofs.md','build.py','fetch.py','show_entries.py','notes.json','inputs.json','retrieval-times.json','package.py','header.py','write_notes.py','add_extra.py','extra_handlers.py','fetch-extra.py','retrieval-times-extra.json','fourth_handlers.py','add_fourth.py','fetch-fourth.py','retrieval-times-fourth.json','fifth_handlers.py','add_fifth.py','fetch-fifth.py','retrieval-times-fifth.json']:shutil.copyfile(R/f,D/f)
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
files=sorted(p for p in D.rglob('*') if p.is_file() and p.name!='manifest.json')
manifest={str(p.relative_to(D)):dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),git_blob_sha=blob(p.read_bytes())) for p in files}
(D/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');files.append(D/'manifest.json')
e=[dict(path=pre+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in files]
e.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
b=dict(tree_elements=e,expected_blobs={i['path']:blob(i['content'].encode()) for i in e});out=R.parent/'bundle19.json';out.write_text(json.dumps(b,ensure_ascii=False));print(out.stat().st_size)
