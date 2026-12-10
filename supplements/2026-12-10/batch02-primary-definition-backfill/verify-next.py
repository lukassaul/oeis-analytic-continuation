from pathlib import Path
import json,time,hashlib
R=Path(__file__).parent;t=time.perf_counter();tests=json.load(open(R/'array-diagnostics.json'))['tests']
def terms(a):return [int(x) for l in (R/'sources'/f'{a}.seq').read_text().splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x]
def test(a,got,expect,scope):
 assert got==expect,(a,got,expect)
 tests.append(dict(oeis=a,actual=got,expected=expect,scope=scope))
test('A002835',terms('A002835')[:29],[1,1,4,9,22,46,102,206,427,841,1658,3173,6038,11251,20807,37907,68493,122338,216819,380637,663417,1147033,1969961,3359677,5694592,9592063,16065593,26756430,44328414],'Published c-prime column; no independent enumeration')
test('A007712',terms('A007712')[1:],[2,4,14,72,316,1730,9728,64330,444890,3645441,28758111,265434293,2522822881,25717118338],'Bersani Table6 exact-one column at physical deck size3..16; n2 exceptional cycle retained separately')
test('A007791',terms('A007791')[:8],[1,1,1,16,0,1,1,256],'A399450 explicit table column5 moduli1..8; accession offset0')
for root in [1109111,110091011,111091111]:test('A007573',[str(root*root)==str(root*root)[::-1]],[True],'Source example root square-palindrome membership, not list completeness')
test('A007375',[terms('A007375')[14]],[7],'Prime-power ordinal15=27, primary plane list seven translation planes, not all projective planes')
(R/'diagnostics-next.json').write_text(json.dumps(dict(tests=tests,verification_seconds=time.perf_counter()-t,scope='Exact small source consistency and indexing comparisons only'),indent=2)+'\n')
print(sum(len(z['actual']) for z in tests),'diagnostics')
