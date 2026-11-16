"""Validate and package this immutable batch for an expected-head GitHub commit.

Run fetch.py (only if raw files are absent), review.py, then this script.
Generated HTML is deliberately omitted under the existing repository policy.
Publication is a separate connector operation; this script never pushes.
"""
from pathlib import Path
import json,hashlib

R=Path(__file__).parent
prefix='supplements/2026-11-16/batch01-A005212-A005231/'
def h(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def j(p):return json.loads((R/p).read_text())
ledger=j('oeis-supplement-2026-11-16.json');resume=j('resume.json')
assert [e['oeis'] for e in ledger['entries']]==[f'A{n:06}' for n in range(5212,5232)]
assert sum(e['continuation']=='YES' for e in ledger['entries'])==2
assert all(e['research_record']['investigation_status']!='pending' for e in ledger['entries'])
assert resume['ledger_sha256']==h((R/'oeis-supplement-2026-11-16.json').read_bytes())
assert resume['next_untouched_supplemental_cursor']=='A005232'
assert (R/'canonical-resume.json').read_bytes()==(R/'resume.json').read_bytes()
assert j('run-inputs.json')['repository_visibility']=='private'
for p,v in j('source-checksums.json').items():assert h((R/p).read_bytes())==v,p
assert len(j('source-checksums.json'))==21
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in ('canonical-resume.json','manifest.json') and '__pycache__' not in p.parts)
manifest={str(p.relative_to(R)):dict(sha256=h(p.read_bytes()),git_blob_sha=blob(p.read_bytes()),bytes=len(p.read_bytes())) for p in files}
(R/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
files.append(R/'manifest.json')
elements=[dict(path=prefix+str(p.relative_to(R)),mode='100644',type='blob',content=p.read_text()) for p in files]
elements.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(R/'resume.json').read_text()))
expected={e['path']:blob(e['content'].encode()) for e in elements}
bundle=dict(tree_elements=elements,expected_blobs=expected,head=j('run-inputs.json')['starting_head'])
out=R.parent/'publish-bundle16.json';out.write_text(json.dumps(bundle,ensure_ascii=False))
print(json.dumps(dict(files=len(files),changed_blobs=len(elements),bundle_bytes=out.stat().st_size,ledger_sha256=resume['ledger_sha256'])))
