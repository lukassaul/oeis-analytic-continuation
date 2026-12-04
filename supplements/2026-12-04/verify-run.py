from pathlib import Path
import json,hashlib,time
R=Path(__file__).parent;t=time.perf_counter();p=json.load(open(R/'initial-resume.json'));ids=[];checks=0;sourcefiles=0;javafiles=set()
for D in sorted(R.glob('batch*')):
 if not D.is_dir():continue
 l=json.load(open(D/'ledger.json'));resume=json.load(open(D/'resume.json'));assert hashlib.sha256((D/'ledger.json').read_bytes()).hexdigest()==resume['ledger_sha256']
 for fn,h in json.load(open(D/'source-checksums.json')).items():assert hashlib.sha256((D/'sources'/fn).read_bytes()).hexdigest()==h;sourcefiles+=1
 if (D/'java-checksums.json').exists():
  for fn,h in json.load(open(D/'java-checksums.json')).items():assert hashlib.sha256((D/'java'/fn).read_bytes()).hexdigest()==h;javafiles.add(fn)
 for e in l['entries']:
  rr=e['research_record'];a=e['oeis'];assert a in p['pending_definition_gaps_inherited_and_new'];assert e['review_status']=='SCREENED' and rr['investigation_status']=='provisional' and rr['F_i'] is None and not rr['rigorous_continuation'];ids.append(a)
  raw=(D/'sources'/f'{a}.seq').read_text();assert next(z[11:] for z in raw.splitlines() if z.startswith('%O '))==rr['actual_offset'];checks+=rr['integer_verification']['exact_diagnostic_terms']
 if (D/'coord-evidence.json').exists():
  for x in json.load(open(D/'coord-evidence.json'))['entries']:
   N=x['numerator'];Q=x['denominator'];q=x['polynomial_quotient'];r=x['proper_remainder'];prod=[0]*(len(q)+len(Q)-1)
   for i,a in enumerate(q):
    for j,b in enumerate(Q):prod[i+j]+=a*b
   for i,b in enumerate(r):prod[i]+=b
   while len(prod)>1 and prod[-1]==0:prod.pop()
   NN=N[:]
   while len(NN)>1 and NN[-1]==0:NN.pop()
   assert prod==NN
assert len(ids)==len(set(ids));result=dict(new_screened_records=len(ids),exact_small_diagnostic_comparisons=checks,official_source_checksum_files=sourcefiles,unique_java_files_checked=len(javafiles),all_entries_were_pending=True,disjoint_new_records=True,source_offsets_matched=True,division_identities_verified=True,seconds=time.perf_counter()-t,scope='Checks record consistency, exact GF division and indexing diagnostics. Not independent enumeration, continuation proof, uniqueness or literature audit.');(R/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
