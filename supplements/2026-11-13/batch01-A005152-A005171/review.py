"""Reproduce the bounded Nov13 review. Python3, sympy, mpmath; no network required.
Finite checks supplement the structural proofs in proofs.md; they are not proofs of continuation.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial, comb
from functools import cache
from collections import Counter
import hashlib, json, sys
import sympy as sp
import mpmath as mp

ROOT=Path(__file__).resolve().parent
DATE='2026-11-13'
RUN='batch01-A005152-A005171'
REMOTE=f'supplements/{DATE}/{RUN}'
PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def dump(name,obj):
    (ROOT/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def sha(data): return hashlib.sha256(data).hexdigest()
def parse(n):
    name=f'A{n:06}'; raw=(ROOT/'sources'/f'{name}.seq').read_bytes(); text=raw.decode()
    lines=text.splitlines()
    terms=[int(s) for l in lines if l.startswith(('%S','%T','%U')) for s in l.split(' ',2)[2].split(',') if s]
    field=lambda key:'\n'.join(l.split(' ',2)[2] for l in lines if l.startswith('%'+key+' '))
    return dict(oeis=name,identity=field('N'),offset=field('O'),first=int(field('O').split(',')[0]),terms=terms,
                refs=field('D')+'\n'+field('H'),source_formulas=field('F'),sha256=sha(raw))
S={n:parse(n) for n in range(5152,5172)}
checks={}; extra_checks={}
def check(n,vals,start=None,detail=''):
    off=S[n]['first'] if start is None else start
    vals=list(vals); exp=S[n]['terms'][off-S[n]['first']:off-S[n]['first']+len(vals)]
    assert vals==exp,(n,vals,exp)
    checks[n]={'type':'exact','exported_terms_checked':len(vals),'range':[off,off+len(vals)-1],
               'all_checked_passed':True,'detail':detail,'limits':'Finite checks do not prove continuation or independently reprove published counting theorems.'}

# Exact integer/rational checks and prefix accounting.
check(5152,(2*n-6 for n in range(11,1+len(S[5152]['terms']))),11,'Known polynomial tail only. First10 extremal values not independently certified.')
def practical(m):
    reach=0
    for d in sp.divisors(m):
        if d>reach+1:return False
        reach+=d
    return True
check(5153,(m for m in range(1,S[5153]['terms'][-1]+1) if practical(m)),detail='Sorted divisors cover every subset sum from0 through their total iff next divisor<=reach+1. Exhaustive prefix, including omissions.')
a=[1,2]
while len(a)<len(S[5154]['terms']):a.append(3*a[-1]**2-2*a[-2]**4)
check(5154,a,detail='Exact defining nonlinear recurrence; ratio reduction proved algebraically in proofs.md.')

# Rational formal power series operations, sufficient precision for the exported EGF.
def mul(a,b,N):return [sum((a[j]*b[k-j] for j in range(k+1)),Q(0)) for k in range(N+1)]
def inv(a,N):
    b=[1/a[0]]+[Q(0)]*N
    for k in range(1,N+1):b[k]=-sum(a[j]*b[k-j] for j in range(1,k+1))/a[0]
    return b
def exp_series(a,N):
    assert a[0]==0
    b=[Q(1)]+[Q(0)]*N
    for k in range(1,N+1):b[k]=sum(j*a[j]*b[k-j] for j in range(1,k+1))/k
    return b
def sqrt_series(a,N):
    assert a[0]==1
    b=[Q(1)]+[Q(0)]*N
    for k in range(1,N+1):b[k]=(a[k]-sum(b[j]*b[k-j] for j in range(1,k)))/2
    return b
N=len(S[5155]['terms'])-1
w=[Q(0)]+[-Q(k**(k-1),factorial(k)) for k in range(1,N+2)]
u=[Q(1)]+[-w[k] for k in range(1,N+1)]
v=[Q(1)]+w[1:N+1]
sq=sqrt_series(mul(u,inv(v,N),N),N)
part=[sq[k]-w[k+1] for k in range(N+1)]
w2=mul(w,w,N); fac=exp_series([-x/2 for x in w2],N)
coef=mul(part,fac,N)
check(5155,(coef[k]*factorial(k)/2 for k in range(N+1)),detail='Exact formal EGF series. Separately, all simple labelled graphs on0..5 vertices reproduce first6 ordered degree-vector counts.')
g=[]
for n in range(6):
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]; ds=set()
    for mask in range(1<<len(edges)):
        deg=[0]*n
        for k,(i,j) in enumerate(edges):
            if mask>>k&1:deg[i]+=1;deg[j]+=1
        ds.add(tuple(deg))
    g.append(len(ds))
assert g==S[5155]['terms'][:6]
extra_checks['A005155_graph_prefix']=g

def vs(n):
    t=Q(1,2**n)
    for k in range(1,n+1):t*=Q(factorial(6*k-2)*factorial(2*k-1),factorial(4*k-1)*factorial(4*k-2))
    return t
check(5156,(vs(n) for n in range(len(S[5156]['terms']))),detail='Exact factorial product, including empty product at0.')
def tspp(n):
    t=Q(1)
    for i in range(1,n+1):
        for j in range(i,n+1):
            for k in range(j,n+1):t*=Q(i+j+k-1,i+j+k-2)
    return t
check(5157,(tspp(n) for n in range(len(S[5157]['terms']))),detail='Exact triple product including0; consecutive ratio also checked exactly for all exported n>=1.')
for n in range(1,len(S[5157]['terms'])):
    ratio=Q(1)
    for i in range(1,n+1):ratio*=Q(i+2*n-1,2*i+n-2)
    assert ratio==Q(S[5157]['terms'][n],S[5157]['terms'][n-1])
def B(m):return Q(factorial(3*m)*factorial(m),factorial(2*m)**2)
def ht(n):
    m=n//2; p=Q(1)
    for k in range(1,m+1):p*=B(k)
    return Q(4,3)**m*p*p/(B(m) if n%2==0 else 1)
check(5158,(ht(n) for n in range(1,len(S[5158]['terms'])+1)),detail='Exact proved even/odd factorial products; checked actual offset1.')
check(5159,(3**n*comb(2*n,n)//(n+1) for n in range(len(S[5159]['terms']))),detail='Exact scaled Catalan formula including0; beta/moment selection proof in proofs.md.')
def asm(n):
    t=Q(1)
    for k in range(n):t*=Q(factorial(3*k+1),factorial(n+k))
    return t
def qt(n):
    m=n//4
    if n%4==0:return ht(2*m)*asm(m)**2
    if n%4==1:return ht(2*m+1)*asm(m)**2
    if n%4==2:return 0
    return ht(2*m+1)*asm(m+1)**2
check(5160,(qt(n) for n in range(1,len(S[5160]['terms'])+1)),detail='Integer residue-class product checks only; full complex-index/branch audit deferred. Includes corrected a(12)=6860, not6460.')
def cy(n):
    t=Q(1)
    for k in range(n):t*=Q((3*k+1)*factorial(6*k)*factorial(2*k),factorial(4*k)*factorial(4*k+1))
    return t
check(5161,(vs(n//2)*cy((n+1)//2) for n in range(len(S[5161]['terms']))),detail='Known integer products checked exactly, including0. Barnes continuation and intrinsic selection not audited here.')
odd=[]
for m in range((len(S[5162]['terms'])+1)//2):
    t=Q(1)
    for j in range(m+1):t*=Q(factorial(3*j),factorial(m+j))
    assert t==S[5162]['terms'][2*m];odd.append(int(t))
checks[5162]={'type':'exact','exported_terms_checked':len(odd),'indices':list(range(1,len(S[5162]['terms'])+1,2)),
              'all_checked_passed':True,'detail':'Odd-size product only; even-size counts not independently recomputed. No full-index continuation counted.'}
for n in (5163,5164,5170):
    checks[n]={'type':'not_independently_verified','exported_terms_checked':0,'all_checked_passed':None,
                'detail':'Definition, qualifications, full export and reference trail examined; enumeration/erroneous legacy data not independently certified.'}
a=[0]
for n in range(1,len(S[5165]['terms'])):a.append(factorial(n)-a[-1])
check(5165,a,detail='Exact defining recurrence including a0=0. Integral construction proved structurally, not by these checks.')
for n,p in [(5166,3),(5167,4)]:
    a=[Q(1)]
    for k in range(1,len(S[n]['terms'])):a.append((1+sum(x**p for x in a))/k)
    check(n,a,detail='Exact rational recurrence; OEIS-reported first nonintegrality at89/97 not independently computed.')
N=len(S[5168]['terms'])
ex=[Q(0),Q(1)]+[Q((-1)**k,k*(k-1)) for k in range(2,N+1)]
coeff=exp_series(ex,N)
check(5168,(coeff[k]*factorial(k-1) for k in range(1,N+1)),detail='Exact expansion of (1+x)^(1+x); divide kth derivative by k. No fractional-derivative continuation assumed.')
@cache
def fountain(n,k):
    if n==0:return 1
    return sum(fountain(n-j,j+1) for j in range(1,min(n,k)+1))
check(5169,(fountain(n,1) for n in range(len(S[5169]['terms']))),detail='Exact bounded-composition recurrence; continued-fraction GF is a different variable.')
check(5171,(int(not sp.isprime(n)) for n in range(1,len(S[5171]['terms'])+1)),detail='Exact primality, including nonprime1.')

# Reproducible numerical evaluations; algebraic proofs are separate.
mp.mp.dps=65
def q(a,b,z):
    a=mp.mpf(a);b=mp.mpf(b)
    out=mp.power(2*mp.pi,(1-a)*z/2)*mp.power(a,a*z*(z+1)/2+(b-mp.mpf('.5'))*z)
    for r in range(int(a)):out*=mp.barnesg(z+1+(b+r)/a)/mp.barnesg(1+(b+r)/a)
    return out
def f156(z):return mp.power(2,-z)*q(6,-1,z)*q(2,0,z)/(q(4,0,z)*q(4,-1,z))
def r157(z):return mp.gamma(3*z)*mp.gamma(z/2)/(mp.power(2,z)*mp.gamma(2*z)*mp.gamma(3*z/2))
def e157(m):
    return mp.power(2,-2*m*m-m)*q(6,-3,m)*q(1,-mp.mpf('.5'),m)*q(6,0,m)*q(1,0,m)/(q(4,-2,m)*q(3,-mp.mpf('1.5'),m)*q(4,0,m)*q(3,0,m))
def f157(z):
    if z==0:return mp.mpf(1) # removable-point proof in proofs.md
    return (1+mp.cos(mp.pi*z))*e157(z/2)/2+(1-mp.cos(mp.pi*z))*e157((z-1)/2)*r157(z)/2
def p158(m):return q(3,1,m)*q(1,1,m)/q(2,1,m)**2
def b158(m):return mp.gamma(3*m+1)*mp.gamma(m+1)/mp.gamma(2*m+1)**2
def f158(z):
    e=lambda m:mp.power(mp.mpf(4)/3,m)*p158(m)**2/b158(m)
    o=lambda m:mp.power(mp.mpf(4)/3,m)*p158(m)**2
    return (1+mp.cos(mp.pi*z))*e(z/2)/2+(1-mp.cos(mp.pi*z))*o((z-1)/2)/2
def f159(z):return mp.power(12,z)*mp.gamma(z+mp.mpf('.5'))/(mp.sqrt(mp.pi)*mp.gamma(z+2))
def h165(z):return mp.e*mp.gamma(z+2)*mp.gammainc(-z-1,1,mp.inf)
c165=1-mp.e*mp.e1(1)
def f165(z):return h165(z)-c165*mp.exp(mp.j*mp.pi*z)
FUN={5156:f156,5157:f157,5158:f158,5159:f159,5165:f165}
NUM={}
for n,f in FUN.items():
    x=f(mp.j)
    NUM[n]={'exact_expression':f'F(i) with F as in explicit_continuation_formula and proofs.md for A{n:06}',
            'real':mp.nstr(x.real,40),'imaginary':mp.nstr(x.imag,40),'display_digits':40,'working_precision_digits':65,
            'numerical_error_certified':False,'proof':'structural; numerical display is approximate and is not proof'}
    for k in range(S[n]['first'],min(S[n]['first']+7,S[n]['first']+len(S[n]['terms']))):
        assert abs(f(mp.mpf(k))-S[n]['terms'][k-S[n]['first']])<mp.mpf('1e-40')*max(1,abs(S[n]['terms'][k-S[n]['first']]))
extra_checks['F_i_precision_digits']=40
extra_checks['A005165_integral_F_i_error']=mp.nstr(abs(mp.quad(lambda t:mp.exp(-t)*mp.power(t,1+mp.j)/(1+t),[0,1,mp.inf])-h165(mp.j)),5)
extra_checks['A005159_integral_F_i_error']=mp.nstr(abs(mp.quad(lambda t:mp.power(t,mp.j)*mp.sqrt((12-t)/t)/(6*mp.pi),[0,1,12])-f159(mp.j)),5)

REF={
'ku':{'title':'Kuperberg, Symmetry classes of alternating-sign matrices under one roof','url':'https://www.math.ucdavis.edu/static/research/infovault/greg/Ann_Math-156-02.pdf','publication':'Ann. Math.156(2002),835-866','scope':'Theorem2 and introduction read: VSASM, even HTASM, 4n QTASM enumeration. Not a source asserting these exact Barnes continuations.'},
'st':{'title':'Stembridge, The enumeration of totally symmetric plane partitions','url':'https://doi.org/10.1006/aima.1995.1023','publication':'Adv. Math.111(1995),227-243','scope':'Primary publisher abstract read; exact triple-product displayed in Andrews-Paule-Schneider introduction Eq.(1), https://www3.risc.jku.at/publications/download/risc_1260/TSPPDetails.pdf . Enumeration is known, continuation uses routine algebra.'},
'rs':{'title':'Razumov–Stroganov, Enumerations of half-turn symmetric alternating-sign matrices of odd order','url':'https://arxiv.org/pdf/math-ph/0504022','publication':'Theor. Math. Phys.148(2006),1174-1198','scope':'Section5.2 pp.25-26: known even product, ratio to odd enumeration derived. OEIS conjecture label not treated as current proof status.'},
'ba':{'title':'DLMF gamma multiplication and Barnes G','url':'https://dlmf.nist.gov/5.17','publication':'DLMF5.17.1; gamma multiplication5.5.6','scope':'Barnes recurrence/normalization read; routine Q identity independently derived in proofs.md.'},
'be':{'title':'DLMF beta integral','url':'https://dlmf.nist.gov/5.12','publication':'DLMF5.12.1','scope':'Euler beta identity, used to derive the scaled Catalan Mellin formula; compact-moment selection proof supplied in proofs.md.'},
'pe':{'title':'Petojevic, The Function vM_m(s;a,z) and Some Well-Known Sequences','url':'https://cs.uwaterloo.ca/journals/JIS/VOL5/Petojevic/petojevic5.pdf','publication':'JIS5(2002); PDF labels02.1.6, OEIS labels02.1.7','scope':'Section4 Definition3 explicitly defines alternating-factorial index continuation. Read integral and functional equation; branch log(-1)=i*pi fixed here. Title/URL resolve article-number discrepancy.'},
'po':{'title':'Pournin, The diameter of associahedra','url':'https://arxiv.org/abs/1207.6296','publication':'Adv. Math.259(2014),13-42','scope':'Primary abstract and metadata: dimension d>=10 diameter2d-4. OEIS n=d+1 gives tail2n-6, not whole-sequence polynomial.'},
'ka':{'title':'Karlin–Oveis Gharan–Weber, A Simply Exponential Upper Bound on the Maximum Number of Stable Matchings','url':'https://arxiv.org/abs/1711.01032','publication':'STOC2018,920-925','scope':'Primary abstract read; extremal stable-matching count, not exact A005154 index continuation.'},
'ok':{'title':'Okada, Enumeration of Symmetry Classes of Alternating Sign Matrices and Characters of Classical Groups','url':'https://arxiv.org/pdf/math/0408234','publication':'J. Algebraic Combin.23(2006),43-69','scope':'Introduction and Theorem1.2 read; known VHSASM enumeration by character dimensions. Full product-to-Barnes audit deferred.'},
'da':{'title':'Behrend–Fischer–Konvalinka, Diagonally and antidiagonally symmetric alternating sign matrices of odd order','url':'https://arxiv.org/abs/1512.06030','publication':'Adv. Math.315(2017),324-365','scope':'Primary abstract explicitly gives the odd-size product. Even-size subsequence not supplied by that product.'},
'di':{'title':'Behrend–Fischer–Koutschan, Diagonally symmetric alternating sign matrices','url':'https://arxiv.org/abs/2309.08446v3','publication':'Adv. Math.504(2026),111235','scope':'Primary abstract and metadata read: exact fixed-size Pfaffian formulas. Updates obsolete OEIS2008 no-formula comment. No complex matrix-size prescription established.'},
'ha':{'title':'Hagendorf–Lienardy, The open XXZ chain at Delta=-1/2 and the boundary qKZ equations','url':'https://arxiv.org/abs/2008.03220v2','publication':'J. Stat. Mech.(2021),013104','scope':'Primary abstract: relation to totally-symmetric ASM enumeration conjectured. Finite-size determinant/contour formula is not verified index continuation.'},
}
QUERIES=['Kuperberg symmetry classes alternating sign matrices vertically symmetric product 2002 Stembridge totally symmetric plane partitions theorem',
 'Petojevic alternating factorial function 2002 integral gamma','Razumov Stroganov half turn symmetric alternating sign matrices odd order enumeration proof',
 'Stembridge enumeration totally symmetric plane partitions product theorem 1995','site.cs.uwaterloo.ca Petojevic petojevic5 alternating factorial',
 'site.arxiv.org "fountains" "coins" Odlyzko Wilf','"Goebel" "non-integer" "89" "97"','"A005154" "Shor"']
FAIL=[{'url':'https://oeis.org/A005154/a005154.pdf','failure':'web fetch403; no claim to have read Shor/Thomas proof'},
      {'url':'https://www2.math.upenn.edu/~wilf/website/Coins%20in%20a%20fountain.pdf','failure':'web fetch403; indexed first-page excerpt only, not full-paper audit'},
      {'resource':'Library master/recovery/schema and four version guards','failure':'No approved live read route. Text IDs not materialized; originals unchanged.'}]

# Each entry receives an individual mathematical assessment, not a retrieval default.
D={
5152:dict(cls='Extremal rotation distance; eventual polynomial with exceptional prefix',identity='a(n)=2n-6 for n>=11; first10 values are0,1,2,4,5,7,9,11,12,15.',
 evidence='Published exact tail is not the full sequence. Its rational GF has a polynomial transient part. Nonzero initial discrepancy excludes finite exponential polynomials only; no arbitrary finite-prefix patch accepted.',refs=['po'],obstruction='finite_exponential_polynomials',
 transform='A(x)=x*(x^11-2*x^10+2*x^9-x^8+x^5-x^4+x^3+x)/(x-1)^2.',next='Require a structural treatment of the finite transient in an explicitly selected class; do not extend only the polynomial tail.'),
5153:dict(cls='Ordered arithmetic set; practical numbers',identity='Enumerate m>=1 for which sorted divisors d_j satisfy d_(j+1)<=1+sum_(k<=j)d_k; m=1 included.',
 evidence='The divisor coverage criterion is exact, with a finite subset-sum induction, but enumerating the nth member is not a complex-index formula. Asymptotic inversion n log n does not give exact continuation.',
 next='An index continuation would need a selected analytic mechanism for the inverse counting function, not just a smooth asymptotic.'),
5154:dict(cls='Nonlinear quartic recurrence; stable-matching lower bound',identity='a0=1,a1=2; a_n=3 a_(n-1)^2-2 a_(n-2)^4. For n>=2, r_n=a_n/a_(n-1)^2=3-2/r_(n-1)^2, r1=2.',
 evidence='Ratio dynamics gives an exact rational-map foothold. Fractional iteration and an analytic solution for log a have not been constructed through i or shown to match a0. The sequence is a lower bound, not the exact extremal stable matching count.',refs=['ka'],
 next='Test Koenigs conjugacy at1+sqrt3, analytic inverse branch along the orbit from2, then solve log a(z)-2log a(z-1)=log r(z) with a justified selection condition. Shor/Thomas analysis inaccessible; literature gap remains.'),
5155:dict(cls='Ordered graphical degree-vector counts; Lambert W exponential GF',identity='a(n) counts distinct labelled degree vectors of simple graphs on n vertices, not degree multisets up to permutation.',
 transform='EGF=(sqrt((1-W(-x))/(1+W(-x)))-W(-x)/x)*exp(-W(-x)^2/2)/2; principal W germ, removable x0, positive sqrt at0.',
 evidence='Graph enumeration and formal EGF independently agree. Continuing x in Lambert W continues the EGF variable, not the coefficient index; no coefficient-index contour selection theorem proved.',next='First audit the known graphical-zonotope formula before any coefficient-index contour proposal.'),
5156:dict(cls='VSASM factorial product; meromorphic Barnes quotient',identity='a(n)=2^-n product(k=1..n,(6k-2)!(2k-1)!/((4k-1)!(4k-2)!)).',
 formula='F(z)=2^-z Q(6,-1;z)Q(2,0;z)/(Q(4,0;z)Q(4,-1;z)); Q explicitly defined in proofs.md.',
 domain='Meromorphic C; holomorphic Re z>-3/4, includes0 and i. Positive real base logs; standard entire Barnes G; no variable-power branch.',
 evidence='Known VSASM product plus exact Q recurrence proves all n>=0, including a0=1. Kuperberg enumeration is established; no new theorem claimed.',refs=['ku','ba'],
 next='Intrinsic growth/functional-equation selection for this known Barnes construction remains unresolved; not a standalone-paper rationale.'),
5157:dict(cls='Totally symmetric plane partitions; parity Barnes products',identity='a(n)=product(1<=i<=j<=k<=n,(i+j+k-1)/(i+j+k-2)), empty product1.',
 formula='F(z)=(1+cos(pi*z))*E(z/2)/2+(1-cos(pi*z))*E((z-1)/2)*R(z)/2. E(m)=2^(-2m^2-m)Q(6,-3;m)Q(1,-1/2;m)Q(6,0;m)Q(1,0;m)/(Q(4,-2;m)Q(3,-3/2;m)Q(4,0;m)Q(3,0;m)); R(z)=Gamma(3z)Gamma(z/2)/(2^z Gamma(2z)Gamma(3z/2)); Q in proofs.md.',
 domain='Meromorphic C excluding remaining explicit quotient poles, removable singularities filled. Holomorphic Re z>0 and neighborhoods of0 and i. At0 inactive sector is removable by two simple G zeros over two simple G zeros and R(0)=2. Fixed real logs.',
 evidence='Stembridge triple product telescopes to R(n), pairing R(2j-1)R(2j) gives E. Finite Fourier projectors recover every actual n, including0 after the explicit inactive-sector pole audit. No intrinsic uniqueness.',refs=['st','ba'],next='Selection among parity/Barnes continuations is unresolved. Routine catalogue contribution.'),
5158:dict(cls='Half-turn ASM counts; known even/odd factorial products and Barnes combination',identity='For m>=0, a(2m)=(4/3)^m P(m)^2/B(m), a(2m+1)=(4/3)^m P(m)^2; actual offset1.',
 formula='B(m)=Gamma(3m+1)Gamma(m+1)/Gamma(2m+1)^2; P(m)=Q(3,1;m)Q(1,1;m)/Q(2,1;m)^2; E(m)=(4/3)^m P(m)^2/B(m), O(m)=(4/3)^m P(m)^2; F(z)=(1+cos(pi*z))*E(z/2)/2+(1-cos(pi*z))*O((z-1)/2)/2; Q in proofs.md.',
 domain='Meromorphic C excluding explicit remaining gamma/Barnes quotient poles. All actual n>=1 and i regular; real log(4/3), standard G. Offset0 not asserted as an OEIS term.',
 evidence='Kuperberg even enumeration and Razumov–Stroganov Sec5.2 odd-to-even ratio prove the products. OEIS conjecture labels are outdated. Q recurrence and parity projectors prove all n>=1, including a1=1.',refs=['ku','rs','ba'],next='Intrinsic selection remains unresolved; this is a standard known-family construction.'),
5159:dict(cls='Scaled Catalan gamma quotient; positive compact-support Mellin transform',identity='a(n)=3^n binomial(2n,n)/(n+1), n>=0.',
 formula='F(z)=12^z Gamma(z+1/2)/(sqrt(pi)Gamma(z+2))=integral_0^12 t^z sqrt((12-t)/t)/(6*pi) dt.',
 domain='Holomorphic Re z>-1/2; meromorphic gamma extension. t^z uses real log t on(0,12),12^z=exp(z log12). Includes actual0 and i.',
 evidence='Euler beta integral proves the formula and every integer value. Uniform polynomial approximation proves uniqueness of the positive measure on[0,12], including mass at0 through moment0. Selection only in specified Mellin class.',refs=['be'],dist=True,
 next='Routine known scaled-Catalan entry; no new research lead.'),
5160:dict(cls='Quarter-turn ASM counts by size modulo4',identity='Known integer products: a(4m)=HT(2m)ASM(m)^2; a(4m+1)=HT(2m+1)ASM(m)^2; a(4m+3)=HT(2m+1)ASM(m+1)^2; a(4m+2)=0.',
 evidence='All exported values agree exactly with residue products; a12=6860 corrects old6460. Known primary symmetry enumerations prevent novelty claims. Full four-residue complex-index Barnes expression and all inactive-sector pole checks not completed in this bounded screen.',refs=['ku'],
 next='Routine audit backlog: read odd-quarter-turn proof math-ph/0507003 in full, then four-residue Barnes construction and exceptional-sector regularity. No continuation counted until audited.'),
5161:dict(cls='Vertically/horizontally symmetric ASM counts; known parity product',identity='a(2m)=V(m)C(m), a(2m+1)=V(m)C(m+1), V=A005156; C(m)=product(k=0..m-1,(3k+1)(6k)!(2k)!/((4k)!(4k+1)!)).',
 evidence='Exact integer products checked including a0=1. Okada Theorem1.2 proves character formulas for this enumeration. Product-to-Barnes conversion and full complex-index/selection audit remain a routine backlog, not a nonexistence claim.',refs=['ok'],
 next='Routine audit: derive C(z) with Gauss/Barnes, check parity sectors at z0, and identify admissible uniqueness class; no novel-paper claim.'),
5162:dict(cls='Doubly diagonally symmetric ASM counts; known odd-size product',identity='a(2m+1)=product(j=0..m,(3j)!/(m+j)!), m>=0. Even subsequence separate.',
 evidence='Primary 2017 theorem proves the odd product, checked exactly. It does not continue the full size sequence because even sizes are present in actual offset1. No even-size coefficient-index mechanism established.',refs=['da'],next='Obtain structural even-size formula before any full-index continuation claim.'),
5163:dict(cls='Diagonally symmetric ASM counts; known fixed-size Pfaffian',identity='Counts size-n diagonal-symmetric ASMs; known 2026 Pfaffian enumeration with binomial entries.',
 evidence='Primary Behrend–Fischer–Koutschan abstract supersedes the old2008 no-formula comment. Pfaffian order changes with integer n and is not a complex-index formula. No selected Fredholm/complex-rank extension or F(i) established.',refs=['di'],
 next='Read fixed-size Pfaffian and asymptotic theorems fully before testing whether a single trace-class operator gives an admissible determinant prescription. No score: no operator or falsifiable uniqueness theorem yet.'),
5164:dict(cls='Totally symmetric ASM counts; conjectural contour-enumeration connection',identity='Counts size2n+1 ASMs invariant under full square symmetry, n>=0.',
 evidence='Hagendorf–Lienardy primary abstract explicitly labels enumeration connection conjectural. Continuing boundary parameter x or contour variables does not continue n, which also controls model size/integral count. No full-index proof.',refs=['ha'],next='First establish or locate proof of enumeration conjecture; varying number of contour variables is not an analytic continuation recipe.'),
5165:dict(cls='Alternating factorials; documented integral/incomplete-gamma continuation',identity='a0=0, a(n)=n!-a(n-1), n>=1.',
 formula='H(z)=integral_0^infinity exp(-t)t^(z+1)/(1+t)dt=e Gamma(z+2)Gamma(-z-1,1); c=1-e E1(1); F(z)=H(z)-c exp(i*pi*z).',
 domain='Holomorphic Re z>-2, meromorphic extension via gamma/incomplete gamma. Real log t; explicit upper choice log(-1)=i*pi. At i, F(i)=e Gamma(i+2)Gamma(-i-1,1)-(1-e E1(1))*exp(-pi).',
 evidence='Petojevic Section4 Definition3 already defines this integral index continuation. Integral recurrence plus F0=0 proves all n>=0. Homogeneous exp(i*pi*z) coefficient fixed by actual0, branch remains a choice; no uniqueness.',refs=['pe'],exact_pub=True,
 next='Known routine construction, no standalone research recommendation.'),
5166:dict(cls='Cubic Goebel rational recurrence, not integral for all indices',identity='a0=1, n*a(n)=1+sum(k=0..n-1,a(k)^3).',
 evidence='Exact rational prefix checked. Source reports first noninteger at n89; this run does not independently prove that index. Summation length is discrete and no analytic recurrence/selection construction established.',next='Audit primary modular integrality results before extending the underlying rational sequence; do not assume the OEIS integer prefix stays integral.'),
5167:dict(cls='Quartic Goebel rational recurrence, not integral for all indices',identity='a0=1, n*a(n)=1+sum(k=0..n-1,a(k)^4).',
 evidence='Exact rational prefix checked. Source reports first noninteger at n97, not independently proved here. No complex-index solution/admissible selection verified.',next='Same rational-recursion and modular-evidence audit as cubic Goebel; no general impossibility or novelty claim.'),
5168:dict(cls='Derivative-index coefficients of x^x; exact formal exponential/Stirling structure',identity='a(n)=(n-1)! [x^n](1+x)^(1+x), n>=1; exp exponent x+sum(k>=2,(-1)^k x^k/(k(k-1))).',
 evidence='Exact rational series proves finite derivative values. Analytic continuation of the base variable x or an arbitrary fractional derivative convention is not a verified selected continuation of derivative order n.',next='A proposed fractional derivative needs a specified contour, domain and integer recovery theorem including n1; none selected in this run.'),
5169:dict(cls='Coin fountains; restricted compositions and Rogers–Ramanujan GF',identity='b(0,k)=1; b(n,k)=sum(j=1..min(n,k),b(n-j,j+1)); a(n)=b(n,1).',
 transform='GF=1/(1-x/(1-x^2/(1-x^3/...)))=P(x)/Q(x), P=sum_m>=0 (-1)^m x^(m(m+1))/(x;x)_m, Q=sum_m>=0 (-1)^m x^(m*m)/(x;x)_m, |x|<1 where denominator nonzero.',
 evidence='Column-composition bijection proves the finite recurrence. All exported terms checked exactly. Known continued-fraction GF is not coefficient-index continuation; asymptotic dominant pole is only a tail approximation. Full primary paper fetch403, indexed first-page excerpt only.',
 next='A residue-sum proposal would require control of every pole and contour remainder and growth-selected branch; no such exact expansion proved or score assigned.'),
5170:dict(cls='Obsolete erroneous OEIS record',identity='A005170 is explicitly dead: erroneous version of A226999.',
 evidence='Preserve actual offset1 and erroneous exported list as provenance. No all-index identity is justified for this retired record. Do not silently replace its terms or fit a formula.',failed=True,
 next='Resolve corrected sequence A226999 separately within its authorized accession frame only; no cross-frame screening advancement.'),
5171:dict(cls='Arithmetic nonprime indicator; bounded aperiodic binary sequence',identity='a(n)=1-isprime(n), n>=1, includes a1=1.',
 evidence='Exact primality checks support the definition. Finite-exponential-polynomial samples would obey a recurrence and, because binary, be eventually periodic. Infinite primes and a composite in each prime progression contradict this. Restricted obstruction only.',obstruction='finite_exponential_polynomials',
 next='No full structural index continuation found; do not confuse prime-zeta/Dirichlet variable continuations with index continuation.'),
}

entries=[]
for n,d in D.items():
    s=S[n];yes=n in FUN;refs=[REF[k] for k in d.get('refs',[])];dist=d.get('dist',False)
    # Literature YES means a full-index continuation itself was actually located, not just integer enumeration.
    lit=bool(d.get('exact_pub'))
    scope={'queries':QUERIES,'entry_material':'Full pinned official definition, comments, formulas, actual offset and reference trail examined.',
           'primary_sources_read':refs,'literature_depth':'Bounded family/formula/author trails and indicated theorem sections or abstracts; not specialist novelty clearance. Search scope shared at run level, no claim every query names every accession.'}
    rr=dict(oeis_identifier=s['oeis'],sequence_identity=s['identity'],mathematical_class=d['cls'],explicit_continuation_formula=d.get('formula'),
      analytic_domain_and_branches=d.get('domain'),F_i=NUM.get(n),actual_offset=s['offset'],
      exceptional_term_handling=f"Actual offset{s['first']}; first exported term a({s['first']})={s['terms'][0]}. "+('See proofs.md for empty-product/initial-term and inactive-sector regularity checks.' if yes else 'No pre-offset term or arbitrary finite-prefix interpolation introduced.'),
      integer_identity=d['identity'],transform_identity=d.get('transform'),derivation_proof_status='structurally_proved_full_actual_index' if yes else 'no_full_index_continuation_established',
      derivation=d['evidence'],proof_references=refs,proof_note='proofs.md',integer_verification=checks[n],
      uniqueness_status='proved_in_explicit_positive_compact_measure_Mellin_class' if dist else 'unresolved',
      admissible_function_class='Mellin transforms of finite positive measures on[0,12], holomorphic Re z>-1/2, using real log t; includes moment0.' if dist else ('Explicit standard meromorphic construction; no intrinsic selection claimed.' if yes else None),
      restricted_class_obstruction={'class':'finite sums P_j(z)exp(alpha_j z), finitely many complex alpha_j and polynomials P_j','status':'proved_in_class_only','proof':'proofs.md','not_general_nonexistence':True} if d.get('obstruction') else None,
      literature_status='known' if lit else 'unresolved',
      exact_publication_evidence={'status':'documented_full_index_continuation' if lit else ('integer_identity_and_standard_tools_known_exact_continuation_publication_not_located' if yes else 'no_full_index_publication_verified'),
        'references':refs,'scope':'Integer enumeration, EGF/GF variable, spin-chain boundary parameter, and asymptotic results are separate from coefficient-index continuation. NO means no publication verified within this bounded scope, never novelty.'},
      provisional_research_interest_score=1 if yes else None,score_rationale='Routine known-family construction; no substantive theorem-development proposal.' if yes else 'Unscored. Absence of formula/search hit or finite-data difficulty does not raise interest.',
      investigation_status='complete' if yes else ('failed' if d.get('failed') else 'provisional'),continuation_outcome='continuation_found' if yes else 'no_continuation_found',
      rigorous_continuation=yes,distinguished_continuation=dist,next_test=d['next'],novelty='PROVISIONAL; no novelty claimed',journal_viability='No manuscript candidate; no submission recommendation.',
      retrieval_provenance={'url':f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/A005/{s["oeis"]}.seq','main_entry':f'https://oeis.org/{s["oeis"]}',
        'commit':PIN,'retrieved':DATE,'sha256':s['sha256'],'retained_raw':f'sources/{s["oeis"]}.seq'},search_scope=scope,method_version=2,scoring_policy_version=2)
    entries.append(dict(oeis=s['oeis'],review_status='SCREENED',continuation='YES' if yes else 'NO',F_i=NUM.get(n),literature='YES' if lit else 'NO',
      literature_flag_scope='Verified full-index publication only. Standard tools or integer enumeration separately recorded; NO not nonexistence or novelty.',formula=d.get('formula'),branch_domain=d.get('domain'),
      evidence=d['evidence'],novelty_triage='routine_known_family' if yes else 'unresolved',journal_viability='not a manuscript candidate',research_record=rr))

assert len(entries)==20 and len(checks)==20
counts={'screened':20,'found':len(FUN),'rigorous':len(FUN),'complete_audited':len(FUN),'distinguished':1,'no_continuation_found':20-len(FUN),
 'provisional_investigations':14,'failed_investigations':1,'screened_without_complete_audit':15,'positive_proof_audits_pending':0,
 'positive_intrinsic_uniqueness_unresolved':4,'restricted_class_obstructions':2,'new_ranked_research_leads':0,'manuscript_candidates':0,
 'exact_exported_term_checks':sum(x['exported_terms_checked'] for x in checks.values()),'source_exports_retrieved':20,'source_retrieval_failures':0}
ledger={'schema_version':2,'methodology_version':2,'scoring_policy_version':2,'run_date':DATE,'run_id':RUN,'mode':'supplemental_not_reconciled_with_master',
 'run_inputs':'run-inputs.json','entries':entries,'new_batch_counts':counts,'next_untouched_accession':'A005172','earliest_inherited_pending':'A002560',
 'inherited_gap_count':{'count':106,'provenance':'prior saved resume; unresolved inherited gaps, not recomputed'},
 'master_cumulative_totals':None,'master_reconciled':False,'historical_counts_policy':'Do not aggregate October/November prose into current master totals; Nov7 recovery and Nov8/9 full-record reconciliation pending.',
 'run_history':[{'date':DATE,'from':'A005152','through':'A005171','new_screened':20,'method':2,'scoring':2,'agent_runtime':'current Work Mode run; mathematical evidence versioned by this commit'}],
 'candidate_queue_update':{'added':[],'removed':[],'policy':'Preserve latest ranked queue; A000521/A000658 leading inherited unresolved questions, no current re-ranking without full audits.'},
 'access_failures':FAIL,'scope_limit':'A000001–A010000 only; no public posting, manuscript submission, messages or schedule changes.'}
dump(f'oeis-supplement-{DATE}.json',ledger)
proportion=lambda a,b:{'numerator':a,'denominator':b,'value':a/b if b else None}
stats={'run_date':DATE,'methodology_version':2,'scoring_policy_version':2,'scope':'NEW20-entry batch only; not cumulative corpus statistics','entry_level_counts':counts,
 'proportions':{'screening_coverage_in_this_batch':proportion(20,20),'complete_audited_among_screened':proportion(5,20),'found_among_screened':proportion(5,20),
 'new_screening_frame_contribution':proportion(20,10000),'new_complete_audit_frame_contribution':proportion(5,10000),
 'rigorous_among_screened':proportion(5,20),'rigorous_among_found':proportion(5,5),'distinguished_among_screened':proportion(1,20),'distinguished_among_found':proportion(1,5)},
 'pending_and_unaudited':{'unexamined_in_this_batch':0,'screened_without_complete_audit':15,'positive_proof_audits_pending':0,'positive_intrinsic_uniqueness_unresolved':4,
 'master_pending':None,'inherited_gaps':106,'unreconciled_Nov7_8_9':True,'remaining_untouched_cursor':'A005172','untouched_suffix_A005172_A010000':4829},
 'complete_definition':'Explicit full-index construction proof audited and uniqueness qualification recorded; complete does not mean uniqueness or novelty proved.',
 'family_statistics':None,'sampling_warning':'Accession frame is nonrandom. No independence confidence intervals; no family counts without clustering evidence.'}
dump('survey-statistics.json',stats)
dump('research-candidates.json',{'run_date':DATE,'methodology_version':2,'scoring_policy_version':2,'new_ranked_leads':[],
 'manuscript_candidates':[],'inherited_queue':'unchanged; latest full-record reconciliation unavailable; do not recreate missing specialist audits',
 'routine_followups':[{'oeis':'A005160','next_test':D[5160]['next']},{'oeis':'A005161','next_test':D[5161]['next']}],
 'unranked_mechanism_questions':[{'oeis':'A005154','score':None,'next_test':D[5154]['next'],'qualification':'No domain/branch/uniqueness proof or specialist novelty audit; not a new ranked lead.'}],
 'selection_questions':['A005156','A005157','A005158','A005165'],
 'literature_update':'A005163 has a known Pfaffian enumeration; old no-formula comment not current. A005158 products proved; A005165 explicitly continued by Petojevic.'})
dump('source-checksums.json',{f'sources/{s["oeis"]}.seq':s['sha256'] for s in S.values()})
dump('verification.json',{'checks':{S[n]['oeis']:v for n,v in checks.items()},'extra':extra_checks,'total_exported_exact_checks':counts['exact_exported_term_checks'],
 'source_exported_terms':sum(len(s['terms']) for s in S.values()),'checks_are_not_continuation_proofs':True,'dependencies':{'python':sys.version.split()[0],'sympy':sp.__version__,'mpmath':mp.__version__}})
dump('literature-scope.json',{'run_date':DATE,'queries':QUERIES,'primary_sources':list(REF.values()),'access_failures':FAIL,
 'depth':'Bounded primary theorem sections for products/integrals; other references abstract/metadata or OEIS-entry level. No specialist novelty clearance or absence-based novelty claim.',
 'not_full_text_review':['Odlyzko–Wilf1988 coins paper: indexed first-page excerpt only; direct403','Shor/Thomas analysis:403','Most cited books not accessed'],
 'submission_policy':'No submission recommended; journal-policy check not triggered.'})
ledger_path=f'{REMOTE}/oeis-supplement-{DATE}.json'
resume={'schema_version':2,'methodology_version':2,'scoring_policy_version':2,'last_run_date':DATE,'run_id':RUN,'latest_ledger_path':ledger_path,
 'latest_resume_path':f'{REMOTE}/resume.json','latest_status_path':f'{REMOTE}/STATUS.md','next_untouched_accession':'A005172',
 'latest_ledger_sha256':sha((ROOT/f'oeis-supplement-{DATE}.json').read_bytes()),'latest_batch_counts':counts,
 'previous_verified_commit':json.loads((ROOT/'run-inputs.json').read_text())['base_commit'],
 'master_reconciled':False,'cumulative_master_totals':None,'unresolved_prior_reconciliation':['Nov7 recovery','Nov8 full supplement','Nov9 full supplement'],
 'earlier_pending_gaps':{'count':106,'earliest':'A002560','provenance':'inherited resume, not independently recomputed'},
 'durability_policy':'Cursor becomes durable only after expected-head GitHub update and ledger/resume/blob verification. Read current main and this pointer dynamically next run.',
 'remaining':'A005172–A010000 untouched suffix, earlier106 gaps, incomplete investigations/proof-selection audits and prior full-record reconciliation. No expansion beyondA010000.'}
resume.update(next_untouched_supplemental_cursor='A005172',earliest_inherited_pending='A002560',earlier_gap_count=106,
              master_unreconciled=True,ledger=f'oeis-supplement-{DATE}.json',ledger_sha256=resume['latest_ledger_sha256'],counts_this_batch=counts)
dump('resume.json',resume)
dump('canonical-resume.json',{'latest_run_id':RUN,'latest_ledger':ledger_path,'latest_resume_metadata':f'{REMOTE}/resume.json',
 'next_untouched_supplemental_cursor':'A005172','ledger_sha256':resume['latest_ledger_sha256'],'unreconciled_master':True,
 'earliest_inherited_pending':'A002560','counts_this_batch':counts})
rows='\n'.join(f'| {e["oeis"]} | {e["continuation"]} | {e["research_record"]["investigation_status"]} | {e["research_record"]["mathematical_class"]} |' for e in entries)
status=f'''# OEIS survey status — {DATE}

Reviewed A005152–A005171: **20 new mathematical screens**, not retrieval-only completions. Next untouched cursor **A005172**, effective after commit verification. Methodology2/scoring2 unchanged.

New batch only: found5/20; rigorous5/20 screened and5/5 found; complete audited5/20; distinguished1/20 screened and1/5 found, solely in the explicit positive compact-support Mellin class. Fifteen screened records lack complete audited analysis (14 provisional,1 erroneous/dead failed investigation). Four positives have unresolved intrinsic uniqueness; no positive proof audit is deferred. Two restricted finite-exponential-polynomial obstructions are not general nonexistence. No new ranked theorem lead or manuscript candidate.

The five routine positive records are A005156, A005157, A005158, A005159 and A005165. See [ledger](oeis-supplement-{DATE}.json), [structural proofs](proofs.md), [statistics](survey-statistics.json), [candidate summary](research-candidates.json) and [exact verification](verification.json). {counts['exact_exported_term_checks']} exported terms checked exactly; remaining extremal/enumeration/erroneous data explicitly qualified. All20 full pinned official exports and checksums retained. Reproduce with `python review.py`.

Literature: primary Kuperberg and Razumov–Stroganov enumeration sections, Stembridge/Andrews–Paule–Schneider product evidence, Petojevic's documented index integral, DLMF identities, and bounded abstract/reference checks. A005158's OEIS conjecture wording is outdated. A005163 has a known2026 Pfaffian enumeration; this is not complex-size continuation. Direct Shor/Thomas and coin-fountain PDFs returned403. No specialist novelty clearance.

Current cumulative master counts are **not asserted**. The original Library master/progress/candidate/statistics identities remain unchanged: no approved read/materialization route or version guards. Nov7 recovery and Nov8/9 full-record reconciliation remain pending. Earlier106 gaps remain, earliest A002560. The untouched suffix A005172–A010000 has4829 accessions; this is not the total pending count. The existing ranked queue remains unchanged. No public release, submission, team messages or schedule change.

| OEIS | Continuation | Investigation | Class |
|---|---|---|---|
{rows}
'''
(ROOT/'STATUS.md').write_text(status)
print(json.dumps(counts))
print(json.dumps({S[n]['oeis']:v for n,v in NUM.items()},indent=2))
