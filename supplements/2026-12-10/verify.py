from pathlib import Path
import json,time,runpy
R=Path(__file__).parent;t=time.perf_counter();tests=[]
def terms(a):return [int(x) for l in (R/'sources'/f'{a}.seq').read_text().splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x]
def test(a,actual,expected,scope):
 assert actual==expected,(a,actual,expected)
 tests.append(dict(oeis=a,actual=actual,expected=expected,scope=scope))
test('A002823',terms('A002823'),[1,1,3,4,9,14,27,48,93,163,315,576,1085],'MSS TableIII exact finite comparison; not enumeration')
test('A004078',terms('A004078'),[1,0,1,0,736,466144],'Kapralov k1 table exact finite comparison')
vals={3671:'0.0000000000529177210544',3672:'0.0005485799090441',3673:'0.0072973525643',3675:'1.00866491606',3677:'1.0072764665789',6833:'1838.68366200',6834:'1.00137841946'}
for n,value in vals.items():
 a=f'A{n:06}';v=terms(a);digits=(value.split('.')[1] if n in [3671,3672,3673] else value.replace('.',''));test(a,v,[int(x) for x in digits[:len(v)]],'Finite exported digit prefix vs 2022 central estimate only; uncertainty retained, not true-digit certification')
v=terms('A007192')
for k in range(1,5):test('A007192',[v[2**k-1]],[k*2**(k-1)],'Sparse-size power-of-two identity diagnostic; not full-index proof')
p=runpy.run_path(str(R/'polygon-diagnostic.py'));test('A007221',terms('A007221'),p['corrected'][8:22],'Conditional sign-corrected GF; finite coefficient indexing only')
test('A007221',[p['literal'][2]],[-48],'Literal published Eq7-8 sign mismatch; visual page7 confirmed')
(R/'diagnostics.json').write_text(json.dumps(dict(tests=tests,verification_seconds=time.perf_counter()-t,samples_are_not_proof=True),indent=2)+'\n');print(sum(len(z['actual']) for z in tests),'comparisons')
