from pathlib import Path
import sympy as S,json,math
from fractions import Fraction as Q
R=Path(__file__).parent;tests=[];mismatch=[]
def terms(n):return [int(x) for l in (R/'sources'/f'A{n:06}.seq').read_text().splitlines() if l[:2] in ['%S','%T','%U'] for x in l[11:].split(',') if x.strip()]
def test(n,off,vals,scope):
 exp=terms(n)[:len(vals)];ok=vals==exp
 tests.append(dict(oeis=f'A{n:06}',indices=list(range(off,off+len(vals))),actual=list(map(str,vals)),expected=exp,match=ok,scope=scope))
 if not ok:mismatch.append(dict(oeis=f'A{n:06}',values=vals,expected=exp))
b=[Q(0),Q(1)];st=[[1]]
for n in range(1,13):st.append([(st[-1][k-1] if k else 0)+(k*st[-1][k] if k<len(st[-1]) else 0) for k in range(n+1)])
for n in range(2,13):b.append(-sum((b[k]*st[n][k] for k in range(1,n)),Q(0))/2)
test(3633,1,[int(b[n]*2**(n-1)) for n in range(1,13)],'Exact signed Stirling recurrence confirms scaling; printed EGF constant2 still conflicts with linear2x')
x=S.symbols('x');f=S.series((S.sin(x)/x)**S.Rational(1,3),x,0,18).removeO()
for n,part in [(8993,0),(8994,1)]:test(n,0,[int(S.fraction(f.coeff(x,2*k))[part]) for k in range(9)],'Exact rational normalized-sinc coefficient numerator/denominator diagnostic, not complex-index proof')
g=S.series(x/(S.sin(x)+S.tan(x)),x,0,16).removeO();test(8961,0,[int(S.fraction(g.coeff(x,2*k))[0]) for k in range(8)],'Exact source program x-prefactor numerator diagnostic; no all-index equivalence to2x claimed')
# Row-flattened tangent recurrence checks only, not new enumeration.
from functools import cache
@cache
def T(n,k):
 if n==k:return 1
 if k<0 or k>n:return 0
 return T(n-1,k-1)+k*(k+1)*T(n-1,k+1)
v=[T(n,k) for n in range(1,9) for k in range(1,n+1) if T(n,k)!=0];test(8308,1,v[:16],'Exact parent tangent recurrence and zero-suppression indexing')
# Formal rooted-tree EGF logarithm uses fixed known small rooted-tree counts.
f=S.log(1+x+x*x/S.Integer(2)+2*x**3/S.Integer(6)+4*x**4/S.Integer(24)+9*x**5/S.Integer(120));f=S.series(f,x,0,6).removeO();test(6900,0,[int(f.coeff(x,k)*math.factorial(k)) for k in range(1,6)],'EGF-log normalization/one-step shift diagnostic, not an all-index combinatorial theorem')
(R/'additional-diagnostics.json').write_text(json.dumps(dict(tests=tests,exact_small_comparisons=sum(len(z['indices']) for z in tests),mismatches=mismatch,scope='Finite exact source-indexing diagnostics only; no independent enumeration, new screens or proof audits.'),indent=2)+'\n');print({'comparisons':sum(len(z['indices']) for z in tests),'mismatches':mismatch})
