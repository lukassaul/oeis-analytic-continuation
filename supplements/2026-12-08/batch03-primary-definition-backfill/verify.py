from pathlib import Path
import json,math,re,time
R=Path(__file__).parent;t=time.perf_counter();tests=[]
def terms(n):
 s=(R/'sources'/f'A{n:06}.seq').read_text();return [int(x) for l in s.splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()]
def check(n,vals,skip=0,kind='primary table comparison'):
 a=terms(n)[skip:skip+len(vals)];assert a==vals,(n,a,vals);tests.append(dict(oeis=f'A{n:06}',actual=a,expected=vals,skip=skip,kind=kind))
for n,vals in {2876:[1,2,4,8,16,36,85,239],2877:[1,1,2,3,6,13,35,116],6182:[1,1,1,2,2,4,9,22,85],6188:[7,15,29,57,109,213],7156:[3,11,197,129615,430904428717],7078:[1,3,5,7,9,12,15,19,23,26,29,32,35,38,41,45,49,53,57,62],2833:[0,1,2,8,44,490,14074,1349228],7303:[1,2,4,7,10,12,18,40,44,45]}.items():check(n,vals)
check(3217,[3,5,9,17,35,79,209],2);check(3218,[1,2,3,5,9,18,42]);check(6688,[0,2,4,76,109875],1)
walk={2976:[0,1,0,2,0,5,9,21,42,76,174,396,888,2023,4345,9921,22566],6142:[0,0,0,0,0,1,0,1,7,17,30,49,124,321,761,1721,3815],6143:[0,0,0,1,0,0,2,7,12,14,36,95,226,501,1056,2377,5448],6144:[0,1,0,0,0,4,5,6,11,31,72,157,312,700,1472,3446,7855]}
for n,a in walk.items():check(n,a)
assert all(walk[2976][k]==walk[6142][k]+2*walk[6143][k]+walk[6144][k] for k in range(17))
for n,vals in {7214:[1,0,3,2,12,24,80,222,687,2096],7215:[1,0,4,8,39,152,672,3016,13989,66664],7216:[1,0,4,0,16,24,122,348,1266,4464],7217:[1,0,0,-2,15,-36,104,-312,1050,-3312],7218:[1,0,0,0,-2,0,28,-64,39,224],7239:[3,6,12,24,54,138,378,1080,3186,9642,29784,93552,297966,960294,3126408,10268688,33989388,113277582,379833906,1280618784],7270:[1,0,0,0,0,0,-3,0,0,0,-18,-18,42,0,-135,-270,477,648,-1980,-2988]}.items():check(n,vals)
vals=[1]
for n in range(2,11):
 x=math.factorial(n);digits=[]
 while x:digits.append(x%n);x//=n
 assert max(digits)<10;vals.append(sum(x*10**i for i,x in enumerate(digits)))
check(6993,vals,kind='exact finite digit encoding')
from sympy.ntheory.modular import solve_congruence
a=[1,2]
while len(a)<20:
 n=len(a)+1;v,m=solve_congruence(*[(v,n-k) for k,v in enumerate(a,1)]);a.append(int(v))
check(2987,a,kind='exact small changing-modulus CRT diagnostic')
s=terms(7156);v=[sum((-1)**(n-k)*math.comb(n,k)*s[k] for k in range(n+1)) for n in range(5)];check(7159,v,kind='exact small binomial inverse')
# No independent graph/walk/partition enumeration; publication comparisons and supplied-program checks only.
(R/'diagnostics.json').write_text(json.dumps(dict(tests=tests,total=sum(len(x['actual']) for x in tests),wall_seconds=time.perf_counter()-t,independent_enumeration=False,samples_are_not_proof=True),indent=2)+'\n');print({'checks':sum(len(x['actual']) for x in tests),'seconds':time.perf_counter()-t})
