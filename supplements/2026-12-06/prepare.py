from pathlib import Path
import json,hashlib,time,shutil
R=Path(__file__).parent;t=time.perf_counter();p=json.load(open(R/'initial-resume.json'));tree=json.load(open(R/'current-tree.json'))['tree'];lookup={}
for z in tree:
 if z['path'].endswith('.seq'):lookup.setdefault(Path(z['path']).stem,[]).append(z)
(R/'sources').mkdir(exist_ok=True);rows=[]
for a in p['pending_definition_gaps_inherited_and_new']+p['historical_gap_backfill_pending']:
 z=lookup[a][0];local=None
 for q in Path('.').glob('run-*/**/sources/'+a+'.seq'):
  b=q.read_bytes();h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  if h==z['sha']:local=q;break
 if local:shutil.copyfile(local,R/'sources'/local.name)
 rows.append(dict(oeis=a,source=z,materialized=local is not None))
assert all(x['materialized'] for x in rows)
(R/'source-manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
prior=json.load(open(R/'prior-attempts.json'));excluded={z['oeis'] for z in prior['pending65']};ids=[z['oeis'] for z in rows if z['oeis'] not in excluded];(R/'selected.json').write_text(json.dumps(ids)+'\n')
(R/'cache-validation.json').write_text(json.dumps(dict(files=len(rows),wall_seconds=time.perf_counter()-t,scope='Every reused source matched freshly fetched committed blob hash.'))+'\n')
print({'sources':len(rows),'selected':len(ids)})
