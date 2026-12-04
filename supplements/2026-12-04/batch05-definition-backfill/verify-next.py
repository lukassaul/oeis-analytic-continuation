from pathlib import Path
import json,itertools,math,time
import sympy as s
R=Path(__file__).parent;t=time.perf_counter();out=json.load(open(R/'diagnostics.json'))
def vals(n,folder='sources'):
 raw=(R/folder/f'A{n:06}.seq').read_text().splitlines();start=int(next(l[11:] for l in raw if l.startswith('%O ')).split(',')[0]);v=[int(k) for l in raw if l[1] in 'STU' for k in l[11:].split(',') if k.strip()];return dict(zip(range(start,start+len(v)),v))
def ck(n,start,v,scope):
 expected=[vals(n)[i] for i in range(start,start+len(v))];assert all(a==b for a,b in zip(v,expected)),(n,expected,v);out['tests'].append(dict(oeis=f'A{n:06}',indices=list(range(start,start+len(v))),actual=list(map(str,v)),expected=expected,match=True,scope=scope))
for n,a,b in [(7326,294,293),(7327,335,334),(7328,391,390),(7329,417,416),(7330,428,427)]:
 lo=min(vals(n));av=vals(a,'support');bv=vals(b,'support');ck(n,lo,[av[i]-bv[i] for i in range(lo,lo+8)],'Published auxiliary coefficient difference; not independent partition enumeration')
def f(n):
 b=max(d for d in range(1,n) if n%d==0);return n-1+(6*n+2)*(n-b)+2*sum(n//d for d in range(b,n))
ps=[2,3,5,7,11,13,17,19];ck(7546,1,[sum(f(i) for i in range(2,p+1)) for p in ps],'Source floor/divisor time formula, not machine proof')
a=1;v=[a]
for _ in range(11):a=int(''.join(k+str(len(list(g))) for k,g in itertools.groupby(str(a))));v.append(a)
ck(7651,1,v,'Pinned digit-before-frequency rule')
ck(7474,1,[0,1,2,7,36,300,3218,42335],'Krasko-Omelchenko primary Table1 rotation column; no new graph enumeration')
x=s.Symbol('x');F=s.exp(s.sin(x)*s.log(1-x)).series(x,0,8).removeO();ck(7119,0,[s.expand(F).coeff(x,n)*math.factorial(n) for n in range(8)],'Candidate EGF normalization, not index-continuation proof')
L=9
def mul(a,b):return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(L)]
M=[0]*L
for _ in range(L):
 inv=[1]+[0]*(L-1)
 for k in range(1,L):inv[k]=sum(M[j]*inv[k-j] for j in range(1,k+1))
 inv3=mul(mul(inv,inv),inv);M=[0]+[inv[k-1]+(inv3[k-2] if k>=2 else 0) for k in range(1,L)]
ck(7859,1,[M[n]-math.comb(2*n-2,n-1)//n for n in range(1,9)],'Candidate nonempty-matching GF; not proof of intended enumeration')
out['additional_verification_seconds']=time.perf_counter()-t;out['exact_comparisons_retained']=sum(len(z['actual']) for z in out['tests']);(R/'diagnostics.json').write_text(json.dumps(out,indent=2)+'\n');print(out['exact_comparisons_retained'])
