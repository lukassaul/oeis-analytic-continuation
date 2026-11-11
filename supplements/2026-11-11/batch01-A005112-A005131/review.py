import json,math,hashlib,html
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import sympy as sp
import mpmath as mp
R=Path(__file__).parent;mp.mp.dps=70
COMMIT='22f61a38082e35fa4d80f1b8c92d0874238bd522'
# Exact cubic-ratio characteristic identity; all-index Binet proof check.
v,t0=sp.symbols('v t0')
res=sp.resultant(v**3+v**2-1,(t0*v)**3+(t0*v)**2-1,v)
target=(t0-1)**3*(t0**6+3*t0**5+5*t0**4+5*t0**3+5*t0**2+3*t0+1)
assert sp.expand(res-target)==0
refs={
'barnes':{'title':'NIST DLMF 5.17','url':'https://dlmf.nist.gov/5.17','scope':'Recurrence, product and analytic structure read; standard tool, not a sequence-specific novelty source.'},
'asm':{'title':'Kuperberg, Another proof of the alternating sign matrix conjecture','url':'https://arxiv.org/abs/math/9712207','publication':'IMRN 1996(3),139–150','scope':'Primary abstract explicitly states the exact factorial product; full proof not re-audited.'},
'iteration':{'title':'Aschenbrenner–Bergweiler, Julia’s equation and differential transcendence','url':'https://www.mat.univie.ac.at/~maschenbrenner/pdf/itlog-final.pdf','publication':'Illinois J. Math. 59(2) (2015),277–294; arXiv:1307.6381','scope':'Introduction pp.2–4 and Theorems1/2 read. They concern the iterative logarithm in the power-series variable, not coefficient-index continuation.'},
'lengyel':{'title':'Barsky–Bezivin, p-adic Properties of Lengyel’s Numbers','url':'https://cs.uwaterloo.ca/journals/JIS/VOL17/Barsky/barsky5.html','publication':'JIS17 (2014),14.7.3','scope':'Primary abstract read: alternate Stirling recurrence and valuations. No complex-index continuation theorem verified.'},
'stanley':{'title':'Stanley, A Fibonacci lattice','url':'https://fq.math.ca/Scanned/13-3/stanley.pdf','publication':'Fibonacci Quarterly13 (1975),215–232','scope':'Primary PDF accessible after fallback from www hostname timeout; introductory definitions/hook formula read. Exact largest-part-10 GF remains attributed to Deutsch in official OEIS, not independently rederived from Stanley.'}}
queries=['Lengyel numbers analytic continuation recurrence Stirling','iterative logarithm x+x^2 divergent','alternating sign matrices Barnes G function complex n','Stanley Fibonacci lattice protruded partitions generating function','Julia equation differential transcendence arxiv','A005118 Barnes']
spanproof='In the prescribed finite-dimensional space span{z^j exp(alpha_r*z):0<=j<m_r}, with distinct exp(alpha_r) and fixed logarithms alpha_r, consecutive integer values determine coefficients by the nonsingular confluent Vandermonde matrix. Equivalently its sampled sequence has the given recurrence and is fixed by the required consecutive seed values. This is selection ONLY within this space; the recurrence on analytic functions or integer values without these restrictions is not unique.'
# Rational GF continuation shared by two entries. This prescription retains repeated poles.
rational='For proper R(x)=P(x)/Q(x), Q(0)=1, let rho range over its poles, multiplicity m_rho. Put H_rho(x)=(1-x/rho)^m_rho R(x), C_rho,k=(-rho)^(m_rho-k) H_rho^(m_rho-k)(rho)/(m_rho-k)!. Then T_R(z)=sum_rho sum_{k=1..m_rho} C_rho,k binom(z+k-1,k-1) exp(z Log(1/rho)), binom interpreted as its polynomial and Log principal (-pi,pi].'
rproof='Partial fractions give R(x)=sum C_rho,k(1-x/rho)^(-k); the exact Taylor coefficient identity yields T_R(n)=[x^n]R(x) for every n>=0. Fixed exponentials times polynomials are entire. Poles rho are nonzero because Q(0)=1. Repeated poles are explicitly retained.'
def parse(n):
 p=R/'sources'/f'A{n:06}.seq';raw=p.read_text()
 def t(c):return [s.split(' ',2)[2] for s in raw.splitlines() if s.startswith('%'+c+' ')]
 return p,t,[int(v) for v in ','.join(t('S')+t('T')+t('U')).split(',') if v.strip()]
def series(P,Q,N):
 a=[]
 for n in range(N):a.append((P[n] if n<len(P) else 0)-sum(Q[k]*a[n-k] for k in range(1,min(n+1,len(Q)))))
 return a
x=sp.symbols('x');Q=sp.Poly(1,x)
for j in range(1,11):Q*=sp.div(sp.Poly(1-x-x**j+x**(2*j+1),x),sp.Poly(1-x,x))[0]
qc=[int(Q.nth(k)) for k in range(Q.degree()+1)]
# Sieve and terminating class recursion for exact prime-prefix checks.
B=10000;isp=[True]*(B+1);isp[0]=isp[1]=False
for j in range(2,math.isqrt(B)+1):
 if isp[j]:
  for k in range(j*j,B+1,j):isp[k]=False
primes=[j for j in range(B+1) if isp[j]]
def fac(n):return list(sp.factorint(n))
@lru_cache(None)
def h(p,s):return 0 if p<=3 else 1+max([h(q,s) for q in fac(p+s) if q>3],default=0)
def stir(N,second=True):
 rows=[[1]]
 for n in range(1,N+1):
  old=rows[-1];new=[0]*(n+1)
  for k in range(1,n+1):new[k]=(old[k-1] if k-1<len(old) else 0)+(k if second else n-1)*(old[k] if k<len(old) else 0)
  rows.append(new)
 return rows
S=stir(100);C=stir(100,False)
def value(f):
 z=f(mp.j);return {'real':mp.nstr(z.real,38),'imag':mp.nstr(z.imag,38),'precision':'mpmath70 dps rounded38 digits; not a certified error bound'}
def staircase(z):return mp.gamma(z*(z-1)/2+1)*mp.barnesg(mp.mpf('1.5'))*mp.exp((z-1)*mp.log(mp.sqrt(mp.pi))-z*(z-1)/2*mp.log(2))/mp.barnesg(z+mp.mpf('.5'))
def asm(z):return mp.exp(3*z*z/2*mp.log(3)-z*mp.log(2*mp.pi))*mp.barnesg(z+mp.mpf(2)/3)*mp.barnesg(z+mp.mpf(4)/3)*mp.barnesg(z+1)**2/(mp.barnesg(mp.mpf(2)/3)*mp.barnesg(mp.mpf(4)/3)*mp.barnesg(2*z+1))
a,b,c=mp.polyroots([1,1,0,-1]);den=(a-b)*(b-c)*(c-a)
def lucas(z):
 A,Bb,Cc=[mp.exp(z*mp.log(r)) for r in (a,b,c)];return (A-Bb)*(Bb-Cc)*(Cc-A)/den
# Numerical formula validation supplements, and does not replace, exact derivations.
for j in range(11):
 hook=math.factorial(j*(j-1)//2)//math.prod((2*k-1)**(j-k) for k in range(1,j))
 prod=math.prod(math.factorial(3*k+1) for k in range(j))//math.prod(math.factorial(j+k) for k in range(j))
 assert abs(staircase(j)/hook-1)<mp.mpf('1e-60')
 assert abs(asm(j)/prod-1)<mp.mpf('1e-60')
records=[]
for n in range(5112,5132):
 aid=f'A{n:06}';p,t,terms=parse(n);offset=int(t('O')[0].split(',')[0]);yes=n in (5116,5118,5120,5126,5130,5131)
 formula=domain=Fi=None;proof='';integer='';exc='';ev=[];calc=None;checked=[];restriction=None;selection={'status':'unresolved','class':None};score=1 if yes else None;transform=None
 if n==5112:
  cls='Ordered Erdos–Selfridge class4-minus primes';integer='Sorted primes p>3 with h(p)=4, h(2)=h(3)=0, h(p)=1+max({h(q):q>3 prime,q|p-1} union {0}).'
  calc=[p for p in primes if p<=max(terms) and h(p,-1)==4];proof='Each q>3 dividing p-1 is less than p, so the exact discrete recursion terminates. It supplies integer membership, not analytic rank continuation.'
 elif n==5113:
  cls='Least prime at each Erdos–Selfridge plus depth';integer='a(r)=min{p prime:class_plus(p)=r}; primes2,3 occur specially at class1, parents2,3 have internal depth0.'
  first=[2]+[min(p for p in primes if p>3 and h(p,+1)==r) for r in range(2,7)]
  assert first==terms[:6];checked=list(range(1,7));proof='Exact class recursion as above using p+1. Minimality exhaustively checked only for classes1..6; larger published minima were not certified here. Membership/minimum data do not define a complex-depth prescription.'
 elif n==5114:
  cls='Complement of aliquot-sum image; ordered untouchable integers';integer='Sorted t>=2 not in {sigma(m)-m:m>=1}.'
  M=(max(terms)-1)**2;sd=[0]*(M+1)
  for d in range(1,M//2+1):
   for m in range(2*d,M+1,d):sd[m]+=d
  touched=set(sd);calc=[t0 for t0 in range(2,max(terms)+1) if t0 not in touched]
  proof='For composite m, write m=uv with 1<u<=v. Proper divisors include1,v, so sigma(m)-m>=1+sqrt(m); therefore a preimage of t>1 satisfies m<=(t-1)^2. Primes give1, m=1 gives0. The finite exact search through (max_exported-1)^2 thus proves exported membership and ordering, not any index continuation.'
 elif n==5115:
  cls='Extremal endpoint of prime arithmetic progressions';integer='a(n)=min{p+(n-1)d: d>=1 and p,p+d,...,p+(n-1)d all prime}; a(1)=2.'
  small=[2]
  for length in range(2,7):
   ends=[q for q in primes if q<=157 and any(all(isp[q-j*d] for j in range(length)) for d in range(1,(q-2)//(length-1)+1))];small.append(min(ends))
  assert small==terms[:6];checked=list(range(1,7));proof='Exact exhaustive search verifies minimal endpoints for n1..6 only. Later records not recomputed. Existence of long prime APs and quantitative bounds do not provide exact complex-index minima.'
 elif n==5116:
  cls='Bounded-largest-part protruded partitions; rational GF';integer='a(n)=[x^n](1-x)^10/Product_{j=1..10}(1-x-x^j+x^(2j+1)), n>=1.'
  transform='OEIS GF subtracts1; since actual offset is1, the subtracted constant has no effect on listed terms.'
  calc=series([1],qc,len(terms)+1)[1:]
  formula=rational+' Here R(x)=1/Q10(x), Q10=Product_{j=1..10}[(1-x-x^j+x^(2j+1))/(1-x)]. Exact cancellation gives degree110; gcd(Q10,Q10\') degree18, so simple-pole assumptions would be wrong.'
  proof=rproof+' This is an all-index coefficient continuation of the exact rational GF documented by Deutsch in OEIS; enumeration-to-GF proof not independently rederived.'
  Fi={'exact':'T_R(i), with the exact finite algebraic-pole/derivative sum defined in formula','numerical':None,'note':'Exact expression retained; high-degree root evaluation not performed.'};domain='Entire; fixed principal Log(1/rho) for each nonzero algebraic pole; polynomial binomial factors have no gamma-pole ambiguity.';ev=[refs['stanley']]
  selection={'status':'distinguished_in_explicit_class','class':'Prescribed logarithmic partial-fraction span of dimension110','proof':spanproof+' Use110 consecutive values starting at n=1.'}
 elif n==5117:
  cls='Ordered squarefree integers';integer='a(n)=min{m:Q(m)=n}, Q(m)=sum_{d<=sqrt(m)}mu(d) floor(m/d^2).'
  calc=[j for j in range(1,max(terms)+1) if all(j%(d*d) for d in range(2,math.isqrt(j)+1))]
  proof='Inclusion–exclusion of squared prime divisors yields the exact squarefree counting formula and its discrete inverse. No analytic inverse recovering all ranks established.';transform='Sum_n a(n)^(-s)=zeta(s)/zeta(2s), Re(s)>1. This continues a Dirichlet-series variable, not a(n).'
 elif n==5118:
  cls='Staircase hook-length product; standard Gamma/Barnes quotient';integer='a(n)=N!/Product_{j=1..n-1}(2j-1)^(n-j), N=n(n-1)/2, n>=1, and a(0)=1.'
  calc=[math.factorial(j*(j-1)//2)//math.prod((2*k-1)**(j-k) for k in range(1,j)) for j in range(len(terms))]
  formula='Gamma(z(z-1)/2+1)*G(3/2)*exp((z-1)log(Gamma(1/2))-z(z-1)log(2)/2)/G(z+1/2), G=standard Barnes G.'
  proof='Let D_n=Product_{j=1..n-1}(2j-1)^(n-j)=Product_{k=1..n-1}(2k-1)!!. Using (2k-1)!!=2^k Gamma(k+1/2)/Gamma(1/2) and Barnes recurrence gives D_n=2^(n(n-1)/2)G(n+1/2)/(G(3/2)Gamma(1/2)^(n-1)). Hence formula recovers the hook product for every n>=1. At z=0, G(3/2)=Gamma(1/2)G(1/2) gives1 exactly.'
  Fi=dict(exact='Formula evaluated at z=i; Gamma((1-i)/2) is the gamma factor',**value(staircase));domain='Meromorphic on C, holomorphic away from z+1/2 in {0,-1,...} and z(z-1)/2+1 in {0,-1,...}; all n>=0 and i lie in this domain. Real logarithms of positive constants; no variable fractional powers.';ev=[refs['barnes']]
  exc='Offset0; a(0)=a(1)=a(2)=1 all recovered, including exceptional empty shapes.'
 elif n==5119:
  cls='Formal iterative logarithm of a parabolic polynomial';integer='a(1)=1; a(n)=(n-2)! Sum_{j=1..n-1}(-1)^(j+1) binom(n-j+1,j+1)a(n-j)/(n-j-1)!.'
  calc=[1]
  for k in range(2,len(terms)+1):calc.append(int(sum((Fraction((-1)**(j+1)*math.comb(k-j+1,j+1)*math.factorial(k-2)*calc[k-j-1],math.factorial(k-j-1)) for j in range(1,k) if j+1<=k-j+1),Fraction(0))))
  proof='Exact formal recurrence verified; the integer identity is not promoted to analytic index continuation. Writing w(x)=x^2 Sum_{m>=0}(-1)^m a(m+1)x^m/m! identifies the iterative logarithm of x+x^2. Continuous composition time and sectorial summation of w are distinct from continuation of coefficient m.'
  transform='Formal A(x)=(1-x)^2 A(x-x^2)/(1-2x), A(x)=Sum_{m>=0}a(m+1)x^m/m!; no convergence claim.';ev=[refs['iteration']]
  restriction={'status':'known_theorem_consequence','class':'P-recursive coefficient sequences, hence D-finite EGF','proof':'Aschenbrenner–Bergweiler Theorem1 makes w differentially transcendental over entire functions for f=x+x^2, in particular not D-finite over C[x]. If a(n) were P-recursive, shifting, alternating signs, factorial division and multiplication by x^2 would make w D-finite, contradiction. This excludes only this discrete holonomic class. It is NOT general nonexistence of an index continuation. Their introduction also states divergence and sectorial Borel summability; no sectorial Mellin coefficient prescription or Stokes-selection audit is constructed here.','source':refs['iteration']['url'],'general_nonexistence_claim':False}
 elif n==5120:
  cls='Order6 linear divisibility sequence; standard Binet construction';integer='Order6 recurrence with coefficients (-3,-5,-5,-5,-3,-1) and seeds (0,1,-1,1,-1,-1), n>=0.'
  calc=[0,1,-1,1,-1,-1]
  while len(calc)<len(terms):calc.append(sum(v*calc[-j-1] for j,v in enumerate([-3,-5,-5,-5,-3,-1])))
  formula='(exp(z Log(a))-exp(z Log(b)))*(exp(z Log(b))-exp(z Log(c)))*(exp(z Log(c))-exp(z Log(a)))/((a-b)*(b-c)*(c-a)), a,b,c roots t^3+t^2-1=0; principal logarithms.'
  proof='Cubic roots are distinct, nonzero, one positive and two conjugate, with abc=1 and principal log sum0. Expansion gives six exponentials whose integer bases are a/b,a/c,b/a,b/c,c/a,c/b. Their characteristic polynomial is t^6+3t^5+5t^4+5t^3+5t^2+3t+1. The first6 values are exactly the seeds by cubic symmetric identities. Recurrence uniqueness therefore proves all n>=0, not only numeric agreement.'
  Fi=dict(exact='Displayed Binet product with z=i',**value(lucas));domain='Entire; principal root logarithms fixed. Permuting a,b,c changes both alternating numerator and denominator by the same sign. No denominator zero.'
  selection={'status':'distinguished_in_explicit_class','class':'Six-dimensional span of the six exponentials arising from the prescribed cubic-root logarithms','proof':spanproof};transform='x(1+2x+3x^2+2x^3+x^4)/(1+3x+5x^2+5x^3+5x^4+3x^5+x^6).'
 elif n==5121:
  cls='Lengyel numbers; Stirling recurrence on partition-lattice chains';integer='a(1)=1; a(n)=Sum_{k=1..n-1}S(n,k)a(k), n>=2.'
  calc=[1]
  for k in range(2,len(terms)+1):calc.append(sum(S[k][j]*calc[j-1] for j in range(1,k)))
  proof='Exact recurrence gives every integer term. Neither the formal EGF substitution equation nor p-adic interpolation establishes complex-index continuation.';transform='Formal EGF Z(t) satisfies 2Z(t)=Z(exp(t)-1)-t. The documented factorial-squared growth warns against treating Z as an ordinary analytic germ.';ev=[refs['lengyel']]
 elif n in (5122,5123,5124,5125):
  shift={5122:-1,5123:1,5124:3,5125:-3}[n];cls='Affine transform of ordered primes in a residue class mod8';integer=f'Sorted k>={0 if n in (5123,5124) else 1} with 8k{shift:+d} prime.'
  calc=[k for k in range(0,max(terms)+1) if 0<=8*k+shift<=B and isp[8*k+shift]];proof='Exact affine bijection with the ordered prime residue class verifies integer ranks. No analytic inverse-prime-rank construction established.'
 elif n==5126:
  cls='Exponential plus linear polynomial';integer='a(n)=2^n+n+1, n>=0.';calc=[2**k+k+1 for k in range(len(terms))]
  formula='exp(z log2)+z+1';proof='Direct substitution with the real logarithm log2 recovers the defining identity at every n>=0.';domain='Entire; real log2 fixes branch.';Fi=dict(exact='exp(i log2)+i+1',**value(lambda z:mp.exp(z*mp.log(2))+z+1));selection={'status':'distinguished_in_explicit_class','class':'span{1,z,exp(z log2)}','proof':spanproof}
 elif n in (5127,5128):
  cls='Divisibility count of Stirling coefficients';typ='unsigned first kind' if n==5127 else 'second kind';table=C if n==5127 else S
  integer=f'a(0)=1 by convention; a(n)=#{{k in0..n: {typ} Stirling(n,k) not divisible by n}}, n>=1.'
  calc=[1]+[sum(v%k!=0 for v in table[k]) for k in range(1,len(terms))];proof='Integer Stirling recurrences and exact remainder tests reproduce the full exported prefix. Divisibility by a complex index is not a defined analytic mechanism.';exc='Offset0; a(0)=1 is an explicit convention, not division by0. a(1)=0 recovered.'
 elif n==5129:
  cls='Theta-series coefficients; weight3 modular form';integer='a(n) is the nth coefficient of eta(q)^9/eta(q^3)^3 +9 eta(q^3)^9/eta(q)^3.'
  def etaform(second):
   N=len(terms);out=[1]+[0]*(N-1)
   for d in range(1,N):
    e=(-3+9*(d%3==0)) if second else (9-3*(d%3==0));b=[0]*N
    for j in range(N//d+1):
     if j*d>=N:break
     b[j*d]=(-1)**j*math.comb(e,j) if e>=0 and j<=e else math.comb(-e+j-1,j) if e<0 else 0
    out=[sum(out[k-j]*b[j] for j in range(k+1)) for k in range(N)]
   return out
  u,v=etaform(False),etaform(True);calc=[u[k]+(9*v[k-1] if k else 0) for k in range(len(terms))]
  proof='Euler products with integer exponents give exact coefficient arithmetic; q-valuation is0 for the first term and1 for the second. This verifies the supplied GF identity on exported coefficients, not a coefficient-index analytic formula.';transform='The modular form is an analytic function of q in |q|<1 after its cusp powers are included. Modular continuation in tau/q is distinct from continuation of coefficient n.'
 elif n==5130:
  cls='Alternating-sign-matrix product; routine Barnes quotient';integer='a(n)=Product_{k=0..n-1}(3k+1)!/(n+k)!, n>=0.'
  calc=[math.prod(math.factorial(3*k+1) for k in range(j))//math.prod(math.factorial(j+k) for k in range(j)) for j in range(len(terms))]
  formula='exp((3z^2/2)log3-z log(2pi))*G(z+2/3)*G(z+4/3)*G(z+1)^2/(G(2/3)*G(4/3)*G(2z+1)).'
  proof='Triplication gives Gamma(3k+2)=(2pi)^(-1)3^(3k+3/2)Gamma(k+2/3)Gamma(k+1)Gamma(k+4/3). Multiply for k0..n-1, then telescope each gamma product using G(u+1)=Gamma(u)G(u). The denominator product is G(2n+1)/G(n+1). This yields the displayed expression for every n>=1; n0 gives1 directly.'
  Fi=dict(exact='Displayed Barnes quotient at z=i',**value(asm));domain='Meromorphic on C, holomorphic on C minus {-(m+1)/2:m>=0}; all n>=0 and i included. Real logarithms of positive constants. Some excluded singularities may be removable; no variable cube-root branch.';exc='Offset0; empty product a(0)=1 and a(1)=1 recovered.';ev=[refs['barnes'],refs['asm']]
 elif n==5131:
  cls='Period3 linear quasipolynomial; continued-fraction coefficients';integer='a(n)=2(n-1)/3 for n==1 mod3, else1; n>=0.';calc=[2*(k-1)//3 if k%3==1 else 1 for k in range(len(terms))]
  formula='1+2*(2z-5)*(cos(2pi(z-1)/3)+1/2)/9';proof='At integer n the cosine is1 for n1mod3 and -1/2 otherwise. The formula reduces exactly to the given residue rule at every n>=0.';Fi=dict(exact='1+2*(2i-5)*(cos(2pi(i-1)/3)+1/2)/9',**value(lambda z:1+2*(2*z-5)*(mp.cos(2*mp.pi*(z-1)/3)+mp.mpf('.5'))/9));domain='Entire; cosine and polynomial, no branches.';selection={'status':'distinguished_in_explicit_class','class':'span{1,z,exp(2pi i z/3),z exp(2pi i z/3),exp(-2pi i z/3),z exp(-2pi i z/3)}','proof':spanproof};exc='Offset0; a(0)=1 and exceptional continued-fraction zero a(1)=0 recovered. This continues coefficient positions, not the convergent value e.'
 if calc is not None:
  assert calc==terms,(aid,calc[:10],terms[:10]);checked=list(range(offset,offset+len(terms)))
 if not exc:exc=f'Actual offset {offset}; first term a({offset})={terms[0]}. No invented pre-offset value.'
 rr={'oeis_identifier':aid,'sequence_identity':t('N')[0],'mathematical_class':cls,'continuation_outcome':'found' if yes else 'no_continuation_found','explicit_continuation_formula':formula,'analytic_domain_and_branches':domain,'F_i':Fi,'actual_offset':t('O')[0],'exceptional_term_handling':exc,'integer_identity':integer,'transform_identity':transform,'derivation_proof_status':'rigorously_established_from_documented_identity' if yes else 'no_full_index_continuation_established','derivation':proof,'proof_references':ev,'integer_verification':{'type':'exact','exported_terms_checked':len(checked),'checked_indices':checked,'scope':'Finite checks supplement all-index structural proofs where present. Unchecked published minima are not independently certified.','all_checked_passed':True},'uniqueness_status':selection['status'],'admissible_function_class':selection['class'],'selection_audit':selection,'restricted_class_obstruction':restriction,'literature_status':'known' if yes else 'unresolved','known_construction_status':'Routine rational/Binet/Gamma/Barnes/Fourier catalogue construction' if yes else 'Integer structures documented; full-index continuation unresolved','exact_publication_evidence':{'status':'not_verified','references':ev,'qualification':'Known constructions and exact sequence-specific publication kept separate. No missing search result establishes novelty.'},'provisional_research_interest_score':score,'score_rationale':'Routine catalogue contribution, no new theorem beyond standard construction.' if yes else 'Unscored; no bounded substantive coefficient-index theorem route established. Hardness or absent formula alone does not raise interest.','investigation_status':'complete' if yes else 'provisional','rigorous':yes,'distinguished':selection['status']=='distinguished_in_explicit_class','search_scope':{'queries':queries,'source_review':'Definitions, formulas, offsets and reference trails in pinned official entry examined. Full raw export retained.','primary_sources':ev,'limitations':'Bounded literature review, not specialist novelty clearance. Whole referenced books/proofs were not re-audited.'},'novelty':'PROVISIONAL; no novelty claimed','journal_viability':'No manuscript candidate or submission recommendation.','retrieval_provenance':{'url':f'https://raw.githubusercontent.com/oeis/oeisdata/{COMMIT}/seq/A005/{aid}.seq','main_entry':f'https://oeis.org/{aid}','commit':COMMIT,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'retrieved':'2026-11-11','retained_raw':f'sources/{aid}.seq'},'method_version':2,'scoring_policy_version':2}
 records.append({'oeis':aid,'review_status':'SCREENED','continuation':'YES' if yes else 'NO','F_i':Fi,'literature':'YES' if yes else 'NO','literature_flag_scope':'Known construction; exact complex-index publication separately unverified.' if yes else 'No full-index continuation source verified within stated scope, not nonexistence or novelty.','formula':formula,'branch_domain':domain,'evidence':proof,'novelty_triage':'routine' if yes else 'unresolved','journal_viability':'not manuscript candidate','research_record':rr})
N=len(records);found=sum(e['continuation']=='YES' for e in records);dist=sum(e['research_record']['distinguished'] for e in records)
stats={'scope':'This20-entry supplement only','screened':N,'block_size':N,'pending_in_block':0,'complete_audited':found,'provisional':N-found,'found':found,'rigorous':found,'distinguished':dist,'positive_proof_audits_pending':0,'positive_selection_unresolved':found-dist,'no_continuation_found':N-found,'new_manuscript_candidates':0,'new_ranked_candidates':0,'entry_level_only':True,'screened_frame_contribution':f'{N}/10000 new screens','complete_frame_contribution':f'{found}/10000 new complete records','found_among_screened':f'{found}/{N}','rigorous_among_screened':f'{found}/{N}','rigorous_among_found':f'{found}/{found}','distinguished_among_screened':f'{dist}/{N}','distinguished_among_found':f'{dist}/{found}','complete_among_screened':f'{found}/{N}','unaudited_or_provisional':f'{N-found}/{N}; additionally {found-dist}/{found} positive selection questions unresolved','interpretation':'Descriptive accession-frame entry counts; no population inference, independent-sampling intervals or unaudited legacy promotions.'}
ledger={'schema_version':2,'methodology_version':2,'scoring_policy_version':2,'run_date':'2026-11-11','run_id':'batch01-A005112-A005131','mode':'supplemental_not_reconciled_with_master','base_repository_commit':'8bb15397ff41bd604820cdb16c628b0f54e7a8e7','prior_ledger_path':'supplements/2026-11-10/oeis-supplement-2026-11-10.json','cursor_source':'Prior ledger read dynamically at current main; exact raw contents and hashes retained in run inputs.','entries':records,'survey_statistics':stats,'run_history':[{'range':['A005112','A005131'],'counts':stats}],'ranked_research_candidates':{'new':[],'inherited_priorities_preserved':True,'note':'Latest accessible dated queues and user-reported November priorities remain distinct. No reranking or promotion. A000521/A000658 user priorities, A005041 conditional, A000698 deprioritized.'},'next_untouched_supplemental_cursor':'A005132','master_next_pending':None,'historical_counts':'October30 historical repository summary and November7 user-reported recovery baseline are unreconciled; neither is current cumulative coverage. No combined master total is asserted.','reconciliation':'November7 recovery and November8/9 full supplements remain unavailable; November10 and this batch have exact committed records. Preserve106 earlier gaps including A002560; never infer an accession boundary from count. Recover source records and conflict-check before combining histories.','access_failures':['Library read/search/materialize and latest version guards unavailable: original four identities untouched.','Stanley PDF www hostname timed out; non-www main PDF fallback succeeded.'],'publication':'No submission, public posting or person-directed messages. No journal recommendation.'}
(R/'oeis-supplement-2026-11-11.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
(R/'research-candidates.json').write_text(json.dumps(ledger['ranked_research_candidates'],indent=2))
(R/'survey-statistics.json').write_text(json.dumps(stats,indent=2))
(R/'literature-scope.json').write_text(json.dumps({'queries':queries,'primary_sources':refs,'limits':'Known constructions recorded; not an exhaustive novelty audit.'},indent=2,ensure_ascii=False))
(R/'resume.json').write_text(json.dumps({'run_id':ledger['run_id'],'next_untouched_supplemental_cursor':'A005132','earliest_inherited_pending':'A002560','earlier_gap_count':106,'unreconciled_master':True,'base_commit':ledger['base_repository_commit'],'ledger':'oeis-supplement-2026-11-11.json','ledger_sha256':hashlib.sha256((R/'oeis-supplement-2026-11-11.json').read_bytes()).hexdigest(),'counts_this_batch':stats},indent=2))
status='# OEIS supplemental review — November11,2026\n\nA005112–A005131:20 newly screened;6 found/rigorous/complete;4 distinguished only in explicitly prescribed finite-dimensional spans;14 provisional no-continuation-found outcomes. Two Barnes continuations have unresolved intrinsic selection. No manuscript candidate or new ranked lead.\n\nNext durable cursor after verified commit:A005132. Earlier gaps (earliest A002560), missing recovery/supplement reconciliation and prior audits remain. No updated cumulative master total is claimed. Methodology2/scoring2 unchanged.\n\nRoutine positives:A005116 rational poles (repeated poles retained; offset1), A005118 staircase hook product (Barnes formula recovers a(0)=1), A005120 cubic-root Binet, A005126 exponential-polynomial, A005130 ASM Barnes quotient (empty product recovered), A005131 period3 linear quasipolynomial.\n\nA005119:the known differential-transcendence theorem excludes P-recursiveness of its coefficient sequence; it does not exclude general complex-index continuation. Formal/composition time and GF-variable continuation are distinct from coefficient-index continuation. No novelty inferred. A005121 remains unresolved; p-adic recurrence results are not complex-index interpolation.\n\nAll20 pinned OEIS exports/checksums retained. Exact prefix verification and all-index derivations are separate fields. Larger published prime minima/AP endpoints were not independently certified. Primary literature review was bounded; full specialist novelty audit remains.\n\nLibrary master read/version guards unavailable; original identities untouched. Stanley PDF required non-www fallback. Private repository batch is authoritative for this run only.\n'
(R/'STATUS.md').write_text(status)
# Render compact local previews; do not publish generated full HTML to repository.
def page(title,body):return '<!doctype html><html lang="en"><meta charset="utf-8"><title>'+title+'</title><style>body{font:16px system-ui;max-width:1100px;margin:30px auto;padding:20px}td,th{border:1px solid #abc;padding:8px;text-align:left}table{border-collapse:collapse;width:100%}pre{white-space:pre-wrap}</style><h1>'+title+'</h1>'+body+'</html>'
b='<p>Supplemental batch only.20 screened;6 complete;14 provisional. No new manuscript candidate.</p><table><tr><th>OEIS</th><th>Identity</th><th>Continuation</th><th>Audit</th></tr>'
for e in records:b+='<tr><td>'+e['oeis']+'</td><td>'+html.escape(e['research_record']['sequence_identity'])+'</td><td>'+e['continuation']+'</td><td>'+e['research_record']['investigation_status']+'</td></tr>'
b+='</table><p>Next:A005132. Earlier gaps and reconciliation remain. Detailed records in committed JSON ledger.</p>'
(R/'progress.html').write_text(page('OEIS supplemental progress — November11',b))
(R/'statistics.html').write_text(page('OEIS supplemental statistics', '<pre>'+html.escape(json.dumps(stats,indent=2))+'</pre>'))
(R/'candidates.html').write_text(page('OEIS supplemental candidate review','<p>No new ranked lead. Routine catalogue contributions only. A005119 known nonholonomicity evidence is not general nonexistence. Inherited priorities unchanged; no novelty clearance.</p>'))
print(json.dumps(stats,indent=2));print('exact exported terms checked',sum(e['research_record']['integer_verification']['exported_terms_checked'] for e in records))
