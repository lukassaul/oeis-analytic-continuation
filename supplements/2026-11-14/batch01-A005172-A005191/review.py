from pathlib import Path
from fractions import Fraction as F
from math import factorial,comb
from functools import cache
import json,hashlib,itertools
import sympy as s
import mpmath as mp
R=Path(__file__).parent;date='2026-11-14';run='batch01-A005172-A005191';prefix=f'supplements/{date}/{run}';pin='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def put(p,x): (R/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
S={}
for n in range(5172,5192):
 t=(R/f'sources/A{n:06}.seq').read_text();ls=t.splitlines();f=lambda k:'\n'.join(l.split(' ',2)[2] for l in ls if l.startswith('%'+k+' '))
 S[n]=dict(name=f'A{n:06}',identity=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),terms=[int(v) for l in ls if l.startswith(('%S','%T','%U')) for v in l.split(' ',2)[2].split(',') if v],formulas=f('F'),references=f('H')+'\n'+f('D'))
C={}
def ck(n,a,detail,start=None):
 a=list(a);start=S[n]['start'] if start is None else start;assert a==S[n]['terms'][start-S[n]['start']:start-S[n]['start']+len(a)],(n,a)
 C[n]=dict(type='exact',exported_terms_checked=len(a),range=[start,start+len(a)-1],detail=detail,passed=True)
a=[0,1]
for n in range(2,len(S[5172]['terms'])+1):a.append(2*a[-1]+sum(comb(n,j)*a[j]*a[n-j] for j in range(1,n)))
ck(5172,a[1:],'Exact convolution recurrence from the set-tree EGF.')
# Shape species proof in proofs.md, independently derive all fixed-node coefficients.
y=s.Symbol('y');shapes={1:[()]}
@cache
def size(t):return 1+sum(map(size,t))
@cache
def aut(t):
 from collections import Counter
 out=1
 for a in t:out*=aut(a)
 for v in Counter(t).values():out*=factorial(v)
 return out
@cache
def required(t):return int(len(t)<2)+sum(map(required,t))
for m in range(2,6):
 pool=sorted([t for j in range(1,m) for t in shapes[j]],key=repr);out=[]
 def rec(i,left,ts):
  if left==0:out.append(tuple(ts));return
  for j in range(i,len(pool)):
   k=size(pool[j])
   if k<=left:rec(j,left-k,ts+[pool[j]])
 rec(0,m-1,[]);shapes[m]=out
basis={}
for n,m in [(5173,3),(5174,4),(5175,5)]:
 p=s.expand(sum((y-1)**required(t)*y**(m-required(t))/aut(t) for t in shapes[m]));basis[n]={j:str(p.coeff(y,j)) for j in range(1,m+1)}
 ck(n,(sum(F(basis[n][j])*j**k for j in basis[n]) for k in range(1,len(S[n]['terms'])+1)),'Exact species-derived exponential polynomial; no fitted identity.')
# Enumeration counts for large unlabeled graphs not independently certified.
for n in (5176,5177,5180):C[n]=dict(type='not_independently_recomputed',exported_terms_checked=0,detail='Definition and source qualifications examined. No full classification/count certification.')
a=[0,1,1,5]
for k in range(4,len(S[5178]['terms'])):a.append(a[-1]+5*a[-2]+a[-3]-a[-4])
ck(5178,a,'Exact transfer recurrence including conventional a0=0,a1=1.')
@cache
def mindiv(d,p=2,cap=100):
 if d==1:return 1
 best=None
 for e in range(1,min(cap,d-1)+1):
  if d%(e+1)==0:
   v=p**e*mindiv(d//(e+1),int(s.nextprime(p)),e)
   best=v if best is None else min(best,v)
 return best if best is not None else 10**1000
ck(5179,(mindiv(n) for n in range(1,len(S[5179]['terms'])+1)),'Exact multiplicative partitions, nonincreasing exponents on increasing primes. Sentinel exceeds a(n)<=2^(n-1) in checked range.')
mp.mp.dps=65
for n,op in [(5181,mp.ceil),(5182,mp.floor)]:
 ck(n,(int(op(mp.exp(mp.mpf(k-1)/2))) for k in range(len(S[n]['terms']))),'High-precision floor/ceiling checks; numerical, not certified interval bounds.')
 C[n]['type']='numerical_uncertified';C[n]['working_precision_digits']=65;C[n]['exported_terms_checked_exact']=0
ck(5183,(1+k*2**(k-1) if k else 1 for k in range(len(S[5183]['terms']))),'Exact n2^(n-1)+1; removable n0 handled.')
w=[]
for k in S[5184]['terms']:
 x=k
 for steps in range(1,100000):
  x=x//2 if x%2==0 else 3*x+1
  if x>k and x%k==0:break
 else:raise AssertionError('witness')
 w.append(dict(k=k,steps=steps,multiple=x))
ck(5184,S[5184]['terms'],'Exact Collatz trajectory membership witnesses only; completeness/order gaps not independently certified.');C[5184]['membership_only']=True
q=[0,1,1]
for n in range(3,len(S[5185]['terms'])+1):
 assert 1<=n-q[-1]<n and 1<=n-q[-2]<n
 q.append(q[n-q[-1]]+q[n-q[-2]])
ck(5185,q[1:],'Exact Q recurrence and defined backward indices on exported range only. No global existence claim.')
layer={1};seen=set();a=[]
for k in range(len(S[5186]['terms'])):
 a.append(len(layer));seen|=layer;new={2*x for x in layer}|{(x-1)//3 for x in layer if x%6==4};layer=new-seen
ck(5186,a,'Exact reverse Collatz BFS layers, excluding previously visited vertices: first-hitting time, not paths with cycles.')
ck(5187,(2*k-k.bit_count() for k in range(len(S[5187]['terms']))),'Binary digit sum identity, not source erroneous n-popcount formula.')
for k in S[5188]['terms']:assert k==sum(int(d)**len(str(k)) for d in str(k))
ck(5188,S[5188]['terms'],'Exact digit-power membership only; all89 terms not enumerated or order-completeness independently certified.');C[5188]['membership_only']=True
a=[1,1,1]
for n in range(3,len(S[5189]['terms'])):a.append(2*(n-1)*a[-1]-(n-2)**2*a[-2])
ck(5189,a,'Exact P-recursive integer relation with all initial terms; EGF expression uses a shifted series.')
for n,b in [(5190,4),(5191,5)]:
 a=[];p=[1]
 for k in range(len(S[n]['terms'])):
  a.append(p[(b-1)*k//2]);p=[sum(p[j-i] for i in range(b) if 0<=j-i<len(p)) for j in range(len(p)+b-1)]
 ck(n,a,'Exact central coefficient of polynomial power; parity indexing for quadrinomial.')

# Entire exponential polynomials: coefficients established structurally above.
forms={5173:'(3*3^(z)-8*2^(z)+7)/2',5174:'(8*4^z-27*3^z+33*2^z-17)/3',5175:'(125*5^z-512*4^z+810*3^z-608*2^z+209)/24',5183:'1+z*2^(z-1)'}
assert basis[5173]=={1:'7/2',2:'-4',3:'3/2'}
assert basis[5174]=={1:'-17/3',2:'11',3:'-9',4:'8/3'}
assert basis[5175]=={1:'209/24',2:'-76/3',3:'135/4',4:'-64/3',5:'125/24'}
form172='Sum(k>=1, k^(k-1)*exp(-k/2)/(2^k*k!)*exp(z*log(k)))'
form178='(T(z,alpha)-T(z,beta))/(alpha-beta); alpha=(1+sqrt29)/4, beta=(1-sqrt29)/4; T(z,x)=cosh(z*acosh(x)), acosh(x)=log(x+sqrt(x-1)*sqrt(x+1)) with principal square roots/log.'
forms.update({5172:form172,5178:form178,5190:'F(z)=(1+cos(pi*z))*J0(z)/2+(1-cos(pi*z))*J1(z)/2; Jr(z)=1/pi Integral_0^pi cos(theta/2)^r * K(theta)^z dtheta; K=4cos(theta)cos(theta/2), r=0,1; upper log for negative K.',5191:'F(z)=1/pi Integral_0^pi D(theta)^z dtheta; D=1+2cos(theta)+2cos(2theta); negative-base power uses log|D|+i*pi.'})
func={}
for n in (5173,5174,5175):func[n]=lambda z,n=n:sum(mp.mpf(str(F(basis[n][j]).numerator))/F(basis[n][j]).denominator*mp.power(j,z) for j in basis[n])
func[5183]=lambda z:1+z*mp.power(2,z-1)
func[5172]=lambda z:sum(mp.exp((k-1+z)*mp.log(k)-mp.mpf(k)/2-k*mp.log(2)-mp.loggamma(k+1)) for k in range(1,1001))
al=(1+mp.sqrt(29))/4;be=(1-mp.sqrt(29))/4
func[5178]=lambda z:(mp.cosh(z*mp.acosh(al))-mp.cosh(z*mp.acosh(be)))/(al-be)
def power(v,z):return mp.exp(z*(mp.log(abs(v))+(mp.j*mp.pi if v<0 else 0))) if v else 0
rts=sorted([mp.acos((-1+mp.sqrt(5))/4),mp.acos((-1-mp.sqrt(5))/4)])
func[5191]=lambda z:mp.quad(lambda t:power(1+2*mp.cos(t)+2*mp.cos(2*t),z),[0]+rts+[mp.pi])/mp.pi
def jf(z,r):return mp.quad(lambda t:mp.cos(t/2)**r*power(4*mp.cos(t)*mp.cos(t/2),z),[0,mp.pi/2,mp.pi])/mp.pi
func[5190]=lambda z:((1+mp.cos(mp.pi*z))*jf(z,0)+(1-mp.cos(mp.pi*z))*jf(z,1))/2
nums={n:dict(real=mp.nstr(f(mp.j).real,30),imaginary=mp.nstr(f(mp.j).imag,30),exact='Substitute z=i in explicit formula',working_precision_digits=65,certified_numeric_error=False) for n,f in func.items()}
# Full per-entry mathematical screen; unresolved never implies impossibility.
notes={
5172:('Set-labelled rooted trees; exponential-tail discrete moments','Tree W Taylor series differentiated in EGF variable yields positive discrete moment formula. Actual offset1; F0=1/2 is not an OEIS term. Entire series and exponential-moment selection proved in proofs.md.'),
5173:('Fixed3-node set trees; exponential polynomial','Rooted-shape species derives exact coefficients and validates actual n>=1; finite-dimensional Vandermonde selection only.'),
5174:('Fixed4-node set trees; exponential polynomial','Species derivation fixes offset. Source displayed EGF coefficients are shifted by one; use rational GF and correct exponential polynomial. No novelty claimed.'),
5175:('Fixed5-node set trees; exponential polynomial','All-index rooted-shape derivation agrees with corrected published formula; do not use old fitted offset.'),
5176:('Unlabelled regular simple graph counts','Burnside enumeration depends on integer vertex set and degree. Labelled counts or a fixed-degree asymptotic are not these unlabelled all-degree counts. No complex-size structural identity established.'),
5177:('Connected unlabelled regular graphs','Connectivity and regularity require integer graph size; source explicitly inserts a0=1 by vacuous convention. Euler transforms act on GF variables and do not continue coefficient index.'),
5178:('Domino transfer recurrence; four-root exponential polynomial','Indecomposable tiling GF gives quartic recurrence; Chebyshev factorization proves all n>=0 including conventional a0=0. Complex logarithm branch fixed, selection only in span of four chosen exponentials.'),
5179:('Inverse divisor-count extremum','Prime factorization yields finite minimization over multiplicative partitions of n; subgroup formulas for n prime or squarefree do not handle all n. No index continuation; exact bounded optimization verified.'),
5180:('Sorted orders of finite simple groups with exceptional1','Actual a1=1 is explicitly nonstandard: trivial group is not simple. Classification order formulas are not sorted-index continuation; no classification audit or full-index formula established.'),
5181:('Ceiling of exponential','Smooth exp((z-1)/2) misses integer terms; ceilings cannot be analytically applied to z. No Fourier floor prescription with convergence/branch/selection theorem established. n1 has exact unrounded value1.'),
5182:('Floor of exponential','Floor applied to real exponential only defines integer samples; removing floor changes values. No full structural index continuation. n1 is exceptional exact integer exponential1.'),
5183:('Polynomial times exponential','Exact defining formula extends entirely including n0=1. Finite-dimensional confluent Vandermonde selection, not unrestricted analytic uniqueness.'),
5184:('Collatz orbit-multiple search set','Each listed term has an exact trajectory witness, but bounded exhaustive search claims are not global infinitude or indexed formula. Smoothing Collatz dynamics would not continue the enumeration index.'),
5185:('Hofstadter Q nested recurrence','Finite prefix is well-defined and exactly verified. Primary diluted-recurrence literature studies related existence conditions, not proof of global existence of this Q sequence or a complex-index continuation.'),
5186:('First-hitting-time counts in inverse Collatz tree','Exact inverse BFS defines finite layers. Heuristic exponential ratio/eigenvalue from a six-state matrix is not an exact transfer operator or exact continuation; no spectral/Mellin index formula proved.'),
5187:('Binary digit sum; 2-regular arithmetic recurrence','Binary expansion proves a(n)=2n-s2(n)=sum_j>=0 floor(n/2^j). Source statement n-s2(n) conflicts with a1=1 and is not used. Valuation of Gamma at a complex argument is not a complex-index valuation continuation.'),
5188:('Finite decimal narcissistic-number list','Finite list; membership exact for all exported terms. Bound 10^(m-1)<=m9^m excludes sufficiently large digit lengths, but finite-list polynomial/entire interpolation is arbitrary and excluded. Newly inserted zero is actual a1=0; old a1=1 comments outdated.'),
5189:('Polynomial-coefficient second-order recurrence','Recurrence depends on n and initial0,1,2; standard special-function mechanisms not completed through all exceptional indices. EGF/Ei variable extension alone is not index continuation; F_i remains null.'),
5190:('Central quadrinomial coefficients; parity integral','Symmetric Laurent kernel K yields central coefficient for even n; odd n has additional cos(theta/2) projection. Parity projectors give full-index integral, not merely GF continuation. All zeros simple, integral holomorphic Re z>-1; no intrinsic selection of parity glue.'),
5191:('Central pentanomial coefficients; signed-base compact moment transform','Constant-term integral proves full-index formula with upper negative-base log. Simple zeros give Re z>-1. Positive pushforward measure supported[-5/4,5] is moment-determinate; uniqueness only in stated fixed-branch measure class. Known Fourier kernel family, not new paper.')}
dist=set(func)-{5190};entries=[]
refs={'trees':dict(url='https://people.math.binghamton.edu/zaslav/Tpapers/clad.pdf',title='McMorris–Zaslavsky, The number of cladistic characters, Math Biosci54(1981),3-10',scope='Scanned primary PDF retrieved but no readable text; structural species proof supplied independently, not claimed theorem-by-theorem audit.'),'W':dict(url='https://dlmf.nist.gov/4.13',title='DLMF Lambert W',scope='Principal branch and Taylor-series identities; standard analytic tools, no exact-index publication claim.'),'kernels':dict(url='https://doi.org/10.1016/j.disc.2015.04.001',title='Rudolph-Lilith–Muller, On a link between Dirichlet kernels and central multinomial coefficients, Discrete Math338(2015),1567-1572',scope='Primary abstract/formula excerpts: integer Fourier representations. Exact complex-index integral publication not verified; arXiv PDF fetch failed.'),'Q':dict(url='https://arxiv.org/abs/2311.13854',title='Deane–Gentile, A diluted version of the problem of the existence of the Hofstadter sequence',scope='Primary abstract and publisher excerpts; related diluted recurrence, not global existence theorem for Q.'),'Collatz':dict(url='https://arxiv.org/abs/2111.02635',title='Lagarias, The3x+1 Problem: An Overview',scope='Primary abstract/metadata for2010 survey reposted2021; not current novelty clearance.')}
for n,d in S.items():
 yes=n in func;rs=[refs[k] for k in (['trees','W'] if n==5172 else ['trees'] if n in (5173,5174,5175) else ['kernels'] if n>=5190 else ['Q'] if n==5185 else ['Collatz'] if n in (5184,5186) else [])]
 rr=dict(oeis_identifier=d['name'],sequence_identity=d['identity'],mathematical_class=notes[n][0],explicit_continuation_formula=forms.get(n),
 analytic_domain_and_branches=('Entire; all positive bases use real logarithms; A005178 uses stated fixed principal acosh constants.' if n not in (5190,5191) else 'Holomorphic Re z>-1. Negative real kernel uses log|t|+i*pi; zeros ignored on measure-zero set, not assigned atoms.') if yes else None,
 actual_offset=d['offset'],exceptional_term_handling=notes[n][1],F_i=nums.get(n),integer_identity=d['formulas'] or d['identity'],derivation_proof_status='structurally_proved_full_index' if yes else 'no_full_index_continuation_established',derivation=notes[n][1],proof_references=rs,proof_note='proofs.md',integer_verification=C[n],
 uniqueness_status='proved_in_explicit_class' if n in dist else 'unresolved',admissible_function_class=('Positive measures on[1,infinity) with an exponential moment, Mellin transforms; no atom0 allowed.' if n==5172 else 'Positive measures on[-5/4,5] with fixed upper log and integrable negative moments locally in Re z>-1; includes moment0.' if n==5191 else 'Fixed finite-dimensional span of the displayed exponentials/polynomial-exponentials, fixed logarithms; no larger-class uniqueness.' if n in dist else None),
 literature_status='unresolved',exact_publication_evidence=dict(status='known_integer_family_and_standard_tools; exact complex-index publication not verified',references=rs),search_scope=dict(entry='Full pinned source definition/formulas/comments/offset/references examined.',run_record='literature-scope.json',depth='Bounded family/formula/author searches and cited primary abstracts/tools; not specialist novelty audit.'),provisional_research_interest_score=1 if yes else None,score_rationale='Routine structural catalogue construction.' if yes else 'Unscored: no substantive selected mechanism and bounded novelty audit; absence of formula does not imply interest.',investigation_status='complete' if yes else 'provisional',continuation_outcome='continuation_found' if yes else 'no_continuation_found',rigorous_continuation=yes,distinguished_continuation=n in dist,novelty='PROVISIONAL; none claimed',journal_viability='Not a manuscript candidate',next_test='Substantive theorem beyond this standard construction and primary novelty audit required.' if yes else 'Need an exact structural index prescription, actual-index recovery and admissible selection theorem before promoting; known GF/iteration variables are separate.',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(url=f'https://raw.githubusercontent.com/oeis/oeisdata/{pin}/seq/A005/{d["name"]}.seq',commit=pin,retrieved=date,sha256=sha((R/f'sources/{d["name"]}.seq').read_bytes()),retained_raw=f'sources/{d["name"]}.seq'))
 entries.append(dict(oeis=d['name'],continuation='YES' if yes else 'NO',literature='NO',literature_flag_scope='No exact full-index publication verified in bounded scope; known integer formulas/tools recorded separately, never novelty.',F_i=nums.get(n),review_status='SCREENED',formula=forms.get(n),branch_domain=rr['analytic_domain_and_branches'],evidence=notes[n][1],novelty_triage='routine' if yes else 'unresolved',journal_viability='not a manuscript candidate',research_record=rr))
counts=dict(screened=20,found=8,rigorous=8,complete_audited=8,distinguished=7,no_continuation_found=12,provisional=12,positive_proof_audits_pending=0,positive_intrinsic_uniqueness_unresolved=1,new_ranked_leads=0,manuscript_candidates=0,exact_exported_checks=sum(v['exported_terms_checked'] for v in C.values() if v['type']=='exact'),numerical_uncertified_checks=sum(v['exported_terms_checked'] for v in C.values() if v['type']=='numerical_uncertified'))
put('verification.json',dict(checks={S[n]['name']:v for n,v in C.items()},collatz_membership_witnesses=w,shape_basis={str(n):basis[n] for n in basis},numerics=nums,counts=counts))
put('oeis-supplement-2026-11-14.json',dict(schema_version=2,methodology_version=2,scoring_policy_version=2,run_date=date,run_id=run,run_history=[dict(date=date,start='A005172',through='A005191',new_screens=20,method_version=2,scoring_version=2)],mode='supplemental_master_unreconciled',entries=entries,new_batch_counts=counts,next_untouched_accession='A005192',master_cumulative_totals=None,earlier_gaps=dict(count=106,earliest='A002560',provenance='inherited not recomputed'),unreconciled=['Nov7 recovery','Nov8/9 supplements'],candidate_queue_update='No additions/reranking; preserve specialist audits and prior latest queue.'))
put('survey-statistics.json',dict(scope='New batch only, not cumulative',counts=counts,ratios=dict(new_screens_frame='20/10000',new_complete_frame='8/10000',complete_screened='8/20',found_screened='8/20',rigorous_screened='8/20',rigorous_found='8/8',distinguished_screened='7/20',distinguished_found='7/8'),pending=dict(in_block=0,screened_incomplete=12,positive_intrinsic_selection_unresolved=1,earlier_gaps_inherited=106,untouched_suffix=4809,total_master_pending=None),method_version=2,scoring_version=2,warning='Entry-level only; nonrandom accession frame, no family clustering or independence intervals.'))
put('research-candidates.json',dict(new_ranked_leads=[],new_manuscript_candidates=[],inherited_queue='preserved unchanged; specialist audit reconciliation outstanding',routine_positive_accessions=[S[n]['name'] for n in func],selection_backlog=['A005190'],method_version=2,scoring_version=2))
put('literature-scope.json',dict(queries=['McMorris Zaslavsky number labeled rooted trees subsets phylogenetic trees 1981','Rudolph Lilith Muller central multinomial Dirichlet kernels 1403.5942','Hofstadter sequence existence diluted Deane Gentile 2311.13854'],primary_sources=list(refs.values()),limitations=['No specialist novelty clearance','Scanned cladistic source not text-readable','arXiv1403.5942 PDF disabled; publisher excerpts and abstract available','No Library approved live master read route/version guards; original four identities unchanged'],submission_recommendation=None))
put('source-checksums.json',{f'sources/{d["name"]}.seq':sha((R/f'sources/{d["name"]}.seq').read_bytes()) for d in S.values()})
ledger=f'{prefix}/oeis-supplement-{date}.json';ls=sha((R/f'oeis-supplement-{date}.json').read_bytes())
resume=dict(latest_run_id=run,latest_ledger=ledger,latest_resume_metadata=prefix+'/resume.json',next_untouched_supplemental_cursor='A005192',ledger_sha256=ls,unreconciled_master=True,earliest_inherited_pending='A002560',counts_this_batch=counts)
put('resume.json',resume);put('canonical-resume.json',resume)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["investigation_status"]}|{e["research_record"]["mathematical_class"]}|' for e in entries)
(R/'STATUS.md').write_text(f'''# OEIS review — {date}

New mathematical screens: A005172–A005191,20/20. Complete audited8/20; found8/20; rigorous8/20 screened and8/8 found; distinguished7/20 screened and7/8 found only in the explicitly stated classes.12 provisional no-continuation-found,0 pending in this block;1 positive intrinsic-selection question unresolved. No new ranked lead or manuscript candidate. Methodology2/scoring2 unchanged.

[Ledger](oeis-supplement-{date}.json), [proofs](proofs.md), [statistics](survey-statistics.json), [candidate summary](research-candidates.json), [verification](verification.json). Exact checks:{counts['exact_exported_checks']}; uncertified numerical floor/ceiling checks:{counts['numerical_uncertified_checks']}. Membership-only checks do not certify list completeness. All20 pinned exports retained.

Next durable untouched cursor after commit verification:A005192. Untouched suffix A005192–A010000 contains4809 accessions. Earlier106 inherited gaps/earliestA002560 and incomplete audits remain; no current cumulative master totals asserted. Nov7/8/9 full-record reconciliation outstanding. Library read/version guards unavailable; original four identities unchanged. No public release/submission/messages or schedule change.

Routine findings include positive moment constructions and known finite-dimensional continuations. A005174 displayed EGF is shifted; correct species/rational-GF identity used. A005187 contains a contradictory digit-sum formula; correct2n-s2(n) used. A005188 actual first term is newly inserted0, not the1 in older comments. A005178 conventions0,1 preserved. Bounded primary-source review, not novelty clearance; scanned cladistics paper not text-readable, arXiv kernel PDF inaccessible but primary publisher excerpts available.

|OEIS|Continuation|Investigation|Class|
|---|---|---|---|
{rows}
''')
print(json.dumps(counts));print(json.dumps(nums,indent=2))
