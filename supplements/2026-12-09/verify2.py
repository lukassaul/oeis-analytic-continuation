from pathlib import Path
import json,math,time
R=Path(__file__).parent;t=time.perf_counter()
def terms(a):return [int(x)for l in (R/'sources'/f'{a}.seq').read_text().splitlines()if l[1]in'STU'for x in l[11:].split(',')if x.strip()]
tests=[]
def add(a,p):
 v=terms(a)[:len(p)];assert p==v;tests.append(dict(oeis=a,actual=v,expected=p))
add('A002560',[1,1,4,2,7,5,15,6,37,13,36,32,37,34,73,58,183,150,262,186,1009,420,707,703,760,1180,4639])
ell=[3]
for n in range(10):ell.append(1+sum((-1)**j*math.comb(ell[n-j],j+2)for j in range(n+1)if ell[n-j]>=j+2))
add('A006719',ell)
add('A003119',[1,4,12,36,108,324,948,2772,8076,23508,67980,196548,566820,1633956,4697412,13501492,38742652,111146820,318390684,911904996,2608952940,7463042916,21328259716])
# Membership only, not minimality or independent admissible-length enumeration.
ms=[int(x)for l in (R/'primary/A001032.seq').read_text().splitlines()if l[1]in'STU'for x in l[11:].split(',')if x.strip()]
v=[]
for m,a in zip(ms[:12],terms('A007475')[:12]):
 s=m*a*a+m*(m-1)*a+m*(m-1)*(2*m-1)//6;assert math.isqrt(s)**2==s;v.append(s)
tests.append(dict(oeis='A007475',actual=v,scope='12 square-membership substitutions, not minimality'))
add('A007888',[1,1,3,2,3,4,1,-6,45,-86,173,-100,2641,-48311,717766])
add('A008997',[0,0,0,0,1,1,1,1,2,2,2,3,3,4])
json.dump(dict(tests=tests,exact_small_comparisons=sum(len(z['actual'])for z in tests),seconds=time.perf_counter()-t),open(R/'diagnostics2.json','w'),indent=2);print(sum(len(z['actual'])for z in tests))
