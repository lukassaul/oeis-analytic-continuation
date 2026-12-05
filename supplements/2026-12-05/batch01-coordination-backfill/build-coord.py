from pathlib import Path
import json,sys,subprocess,shutil,hashlib
R=Path(__file__).parent;rows=json.load(open(R/'coord-evidence.json'))['entries'];lo,hi=int(sys.argv[1]),int(sys.argv[2]);selected=rows[lo:hi];dec={};diag=json.load(open(R/'diagnostics.json'));old={x['oeis'] for x in diag['tests']}
for x in selected:
 a=x['oeis'];q=x['polynomial_quotient'];affected=[k for k,c in enumerate(q) if c];assert q!=[0] and x['match'] and x['full_identity_in_java']
 dec[str(int(a[1:]))]=dict(mathematical_class='crystallographic coordination sequence / rational GF with required finite prefix',note=f"Pinned jOEIS class independently supplies full numerator and period lengths; helper source fixes denominator product(1-x^p). Code/site matched official identity {x['identity']}; actual offset{x['actual_offset']}, a0=1. Exact division gives quotient {q}; affected indices {affected}. Proper-part origin would be {1-q[0]}, not a substitute for full sequence; even when origin matches, other listed transient indices remain. All source-prefix diagnostics match, but are not graph enumeration or proof of all-index graph-to-GF identity. Repeated-pole rational continuation is only a candidate tail; no full Fi.",next_test='Verify graph/site-to-GF identity from periodic net structure and recover a structural normalization for every finite quotient coefficient. Do not discard q, add q(z), or use arbitrary finite interpolation.',candidate='R(z; r,Q) as defined in coord-shared-proof.md; N=q*Q+r with full integer arrays in coord-evidence.json. Full-index continuation and proof/normalization deferred.')
 if a=='A008224':dec[str(int(a[1:]))]['note']+=' Pinned comment only observes a sum-of-two-squares relation for n3..12; not used as an all-index formula.'
 if a not in old:diag['tests'].append(dict(oeis=a,indices=list(range(len(x['exact_diagnostic_coefficients']))),actual=list(map(str,x['exact_diagnostic_coefficients'])),expected=x['first_terms'],match=x['match'],scope='Published GF coefficient/indexing diagnostic, not independent graph enumeration'))
(R/'decisions-coord.json').write_text(json.dumps(dec,indent=2)+'\n');(R/'diagnostics.json').write_text(json.dumps(diag,indent=2)+'\n');batch=sys.argv[3] if len(sys.argv)>3 else f'batch{2+lo//37:02}-coordination-backfill';subprocess.run([sys.executable,str(R/'build.py'),'decisions-coord.json',batch],check=True)
D=R/batch;(D/'java').mkdir(exist_ok=True)
for a in [x['oeis'] for x in selected]+['CoordinationSequence','GeneratingFunctionSequence']:shutil.copyfile(R/'java'/f'{a}.java',D/'java'/f'{a}.java')
for fn in ['build-coord.py','inspect-coord.py','fetch-coord.py','coord-selected.json','java-retrieval.json','coord-shared-proof.md']:shutil.copyfile(R/fn,D/fn)
(D/'coord-evidence.json').write_text(json.dumps(dict(entries=selected,qualification='All-index graph identity and required-prefix normalization deferred.'),indent=2)+'\n')
j=json.load(open(R/'java-retrieval.json'));lookup={z['name']:z for z in j['files']};ledger=json.load(open(D/'ledger.json'))
for e in ledger['entries']:
 e['research_record']['implementation_provenance']=lookup[e['oeis']];e['research_record']['implementation_commit']=j['commit'];e['research_record']['candidate_analytic_domain_and_branches']='Proper-tail R(z) entire, with fixed principal logarithms of nonzero reciprocal poles. Full-index normalization not established.';e['research_record']['conditional_proof_reference']='coord-shared-proof.md'
(D/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n');resume=json.load(open(D/'resume.json'));resume['ledger_sha256']=hashlib.sha256((D/'ledger.json').read_bytes()).hexdigest();(D/'resume.json').write_text(json.dumps(resume,indent=2)+'\n')
(D/'java-checksums.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (D/'java').glob('*')},indent=2)+'\n')
elements=[dict(path='supplements/2026-12-05/'+batch+'/'+str(p.relative_to(D)),mode='100644',type='blob',content=p.read_text()) for p in D.rglob('*') if p.is_file()];elements.append(dict(path='supplements/resume.json',mode='100644',type='blob',content=(D/'resume.json').read_text()))
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
(R/'bundle.json').write_text(json.dumps(dict(tree_elements=elements,expected_blobs={e['path']:blob(e['content']) for e in elements})))
