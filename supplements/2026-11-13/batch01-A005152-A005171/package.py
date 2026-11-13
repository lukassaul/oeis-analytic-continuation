"""Build the manifest and connector payload. Does not write to GitHub.
Run after review.py. The manifest omits its own hash to avoid circularity.
"""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
prefix='supplements/2026-11-13/batch01-A005152-A005171'
def sha(b):return hashlib.sha256(b).hexdigest()
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def files():
    return sorted(p for p in root.rglob('*') if p.is_file() and p.name not in ('canonical-resume.json','manifest.json') and '__pycache__' not in p.parts)
manifest={'run_date':'2026-11-13','batch':prefix,'source_pin':'22f61a38082e35fa4d80f1b8c92d0874238bd522',
 'files':{str(p.relative_to(root)):{'bytes':len(p.read_bytes()),'sha256':sha(p.read_bytes()),'git_blob_sha':gitsha(p.read_bytes())} for p in files()},
 'self_hash_policy':'manifest.json not included in its own hash map; external Git tree verifies it.',
 'canonical_pointer':{'path':'supplements/resume.json','sha256':sha((root/'canonical-resume.json').read_bytes())}}
(root/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
bundle=[]
for p in files()+[root/'manifest.json']:
    b=p.read_bytes();bundle.append({'path':prefix+'/'+str(p.relative_to(root)),'mode':'100644','type':'blob','content':b.decode(),'expected_blob_sha':gitsha(b)})
b=(root/'canonical-resume.json').read_bytes()
bundle.append({'path':'supplements/resume.json','mode':'100644','type':'blob','content':b.decode(),'expected_blob_sha':gitsha(b)})
out=root.parent/'publish-bundle13.json'
out.write_text(json.dumps(bundle,ensure_ascii=False))
print(json.dumps({'batch_files':len(bundle)-1,'all_changed_files':len(bundle),'payload_characters':len(out.read_text()),'payload_sha256':sha(out.read_bytes())}))
