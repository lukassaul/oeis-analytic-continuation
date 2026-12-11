from pathlib import Path
import itertools,json,time,math
import sympy as s
R=Path(__file__).parent;t=time.perf_counter();rows=[];b=[]
for j in range(6):
 v=[0]*8;v[j]=-1;v[j+1]=1;rows.append(v);b.append(0)
for sign in [-1,1]:v=[0]*8;v[6]=-1;v[7]=sign;rows.append(v);b.append(0)
rows += [[-1,1,1,1,1,1,1,-1],[1,0,0,0,0,0,0,0],[5,1,1,1,1,1,1,1]];b += [0,1,6]
verts=set()
for ix in itertools.combinations(range(len(rows)),8):
 A=s.Matrix([rows[j] for j in ix]);bb=s.Matrix([b[j] for j in ix])
 if A.det()==0:continue
 v=A.inv()*bb
 if all(sum(s.Rational(a)*x for a,x in zip(row,v))<=lim for row,lim in zip(rows,b)):verts.add(tuple(v))
M=4*math.lcm(*(int(x.q) for v in verts for x in v));tests=[]
for n in range(6):
 count=0
 for parity in [0,1]:
  for asc in itertools.combinations_with_replacement(range(parity,2*n+1,2),7):
   u=tuple(reversed(asc))
   for last in range(-u[6],u[6]+1,2):
    v=u+(last,)
    if sum(v)%4 or u[0]+last<sum(u[1:]):continue
    if 5*u[0]+sum(v[1:])>12*n:continue
    count+=1
 tests.append(count)
balls=tests;tests=[balls[0]]+[balls[j]-balls[j-1] for j in range(1,len(balls))];assert tests==[1,1,3,5,10,15],tests
out=dict(ball_counts=balls,M=M,vertices=[[str(x) for x in v] for v in sorted(verts)],rows=rows,bounds=b,actual=tests,scope='Six small exact contact-chamber indexing diagnostics, not proof; period computation is exact rational vertex enumeration, not lattice enumeration.',seconds=time.perf_counter()-t)
(R/'e8-diagnostics.json').write_text(json.dumps(out,indent=2)+'\n');print(dict(M=M,vertices=len(verts),prefix=tests,seconds=out['seconds']))
