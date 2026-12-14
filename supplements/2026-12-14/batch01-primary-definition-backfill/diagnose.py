from pathlib import Path
import json,time
R=Path(__file__).parent;t=time.perf_counter()
def terms(a):return [int(x) for l in (R/'sources'/f'{a}.seq').read_text().splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()]
primary=[1,2,3,6,11,21,40,77,149,289,563,1099,2152,4222,8299,16339,32217,63612,125753,248870,493015,977576,1940042,3853117,7658211,15231219,30312012,60360046,120260317]
actual=terms('A006861');assert actual==primary
flip=terms('A007006')[:2];assert flip==[0,1]
tests=[dict(oeis='A006861',actual=actual,expected=primary,scope='29 comparisons with primary Table1; published-table agreement, not independent enumeration'),dict(oeis='A007006',actual=flip,expected=[0,1],scope='Two immediate smallest-set consequences of the recovered definition; not a general proof or enumeration')]
(R/'diagnostics.json').write_text(json.dumps(dict(tests=tests,wall_seconds=time.perf_counter()-t),indent=2)+'\n');print(dict(exact_small_comparisons=31))
