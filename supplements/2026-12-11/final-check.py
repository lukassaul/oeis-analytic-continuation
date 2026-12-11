from pathlib import Path
import json,hashlib,time,re
R=Path(__file__).parent;t=time.perf_counter();f=json.load(open(R/'fresh.json'));m={e['oeis']:e for e in json.load(open('run-2026-12-10/source-manifest.json'))['entries']};tree={e['path']:e['sha'] for e in f['tree']};manifest=[]
for p in sorted((R/'sources').glob('*.seq')):
 b=p.read_bytes();git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();a=p.stem;source=m[a]['source_reference'];assert git==tree[source];manifest.append(dict(oeis=a,source_reference=source,git_blob=git,sha256=hashlib.sha256(b).hexdigest()))
(R/'source-manifest.json').write_text(json.dumps(dict(count=len(manifest),final_cache_verification_seconds=time.perf_counter()-t,entries=manifest,scope='138 cached exports validated against initial freshly committed tree, retrieval alone not a screen.'),indent=2)+'\n')
# Check source-table values without claiming completeness or a new screen.
text=(R/'primary/siegalcam.txt').read_text();rows=[]
for line in text.splitlines():
 nums=re.findall(r'\b\d+\b',line)
 if len(nums)==6 and nums[0]=='389':begin=True
 if len(nums)==6 and 'begin' in locals() and begin:
  rows.append([int(nums[0]),int(nums[2]),int(nums[4])])
  if nums[0]=='1933':break
assert len(rows)==20,rows
values=sorted(x for row in rows for x in row);raw=(R/'sources/A006476.seq').read_text();actual=[int(x) for l in raw.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()];assert values==actual
(R/'pending-diagnostics.json').write_text(json.dumps(dict(tests=[dict(oeis='A006476',actual=actual,expected=values,scope='All60 published finite-table N values; infinite-list predicate/completeness unresolved, no screen'),dict(oeis='A008369',actual=json.load(open(R/'chamber-diagnostics.json'))['tests'][0]['actual'],expected=json.load(open(R/'chamber-diagnostics.json'))['tests'][0]['predicted'],scope='13 signed-permutation diagnostics; full D4 triality group ambiguity unresolved, no screen')],exact_comparisons=73,screens=0),indent=2)+'\n')
print(dict(official_sources_verified=len(manifest),pending_diagnostics=73,seconds=time.perf_counter()-t))
