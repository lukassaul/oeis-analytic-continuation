from pathlib import Path
import json,hashlib,shutil,time
R=Path(__file__).parent;t=time.perf_counter();p=json.load(open(R/'initial-resume.json'));tree=json.load(open(R/'current-tree.json'))['tree'];lookup={z['path']:z for z in tree};(R/'sources').mkdir(exist_ok=True);(R/'java').mkdir(exist_ok=True);rows=[]
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert hashlib.sha256((R/'latest-ledger.json').read_bytes()).hexdigest()==p['ledger_sha256']
for a in p['pending_definition_gaps_inherited_and_new']+p['historical_gap_backfill_pending']:
 z=next(z for z in tree if z['path'].endswith('/sources/'+a+'.seq'));src=next(q for q in Path('.').glob('run-*/**/sources/'+a+'.seq') if blob(q.read_bytes())==z['sha']);shutil.copyfile(src,R/'sources'/src.name);rows.append(dict(oeis=a,source=z))
jm=json.load(open(R/'java-prior-manifest.json'));jc=[]
for a,z in jm.items():
 src=next(q for q in Path('.').glob('run-*/**/java/'+a+'.java') if hashlib.sha256(q.read_bytes()).hexdigest()==z['sha256']);assert blob(src.read_bytes())==lookup[z['saved_path']]['sha'];shutil.copyfile(src,R/'java'/src.name);jc.append(dict(name=a,path=z['saved_path'],sha256=z['sha256'],git_blob_sha=lookup[z['saved_path']]['sha']))
(R/'source-manifest.json').write_text(json.dumps(rows,indent=2)+'\n');(R/'cache-validation.json').write_text(json.dumps(dict(official_source_files=len(rows),java_files=len(jc),wall_seconds=time.perf_counter()-t,scope='Every cache file checked against fresh committed Git blob; Java SHA256 also checked.'),indent=2)+'\n');(R/'java-cache-manifest.json').write_text(json.dumps(jc,indent=2)+'\n')
for f in ['build.py','package.py']:
 s=(R/f).read_text().replace('2026-12-06','2026-12-07').replace('December 6','December 7');(R/f).write_text(s)
(R/'diagnostics.json').write_text('{"tests":[]}\n')
print({'sources':len(rows),'java':len(jc)})
for a in p['pending_definition_gaps_inherited_and_new']:
 raw=(R/'sources'/f'{a}.seq').read_text();print(next(l for l in raw.splitlines() if l.startswith('%N ')))
