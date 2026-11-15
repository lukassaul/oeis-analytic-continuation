from pathlib import Path
from math import factorial,comb,isqrt
from fractions import Fraction
from functools import cache
import json,hashlib
import mpmath as mp
import sympy as sp
R=Path(__file__).parent;DATE='2026-11-15';RUN='batch01-A005192-A005211';PRE=f'supplements/{DATE}/{RUN}';PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def put(p,x):(R/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
S={}
for n in range(5192,5212):
 t=(R/f'sources/A{n:06}.seq').read_text();ls=t.splitlines();f=lambda k:'\n'.join(l.split(' ',2)[2] for l in ls if l.startswith('%'+k+' '))
 S[n]=dict(name=f'A{n:06}',identity=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),formulas=f('F'),references=f('H')+'\n'+f('D'),terms=[int(v) for l in ls if l.startswith(('%S','%T','%U')) for v in l.split(' ',2)[2].split(',') if v])
C={};extra={}
def ck(n,a,scope):
 a=list(a);assert a==S[n]['terms'][:len(a)],(n,a,S[n]['terms'][:len(a)])
 C[n]=dict(type='exact',exported_terms_checked=len(a),range=[S[n]['start'],S[n]['start']+len(a)-1],passed=True,scope=scope)
C[5192]=dict(type='not_independently_recomputed',exported_terms_checked=0,scope='Five exported counts and original reference examined; precise counting model requires primary full text. No arbitrary finite interpolation.')
ck(5193,(2*sum(factorial(j)**2*j**(n-2*j) for j in range(1,n//2+1))+(factorial((n+1)//2)*factorial((n-1)//2) if n%2 else 0) for n in range(1,len(S[5193]['terms'])+1)),'Exact finite sum; does not prove an index continuation.')
def candidate194(n):
 if n==1:return 1 # explicit exceptional initial term, candidate not a proved identity
 m=n//2;S=lambda j:factorial(j)*j**(m-j)
 if n%2==0:return 2*sum(S(j) for j in range(1,m+1))
 return factorial(m+1)+(factorial(m) if m%2==0 else 0)+2*sum(S(j) for j in range(1,m+1,2))
ck(5194,(candidate194(n) for n in range(1,len(S[5194]['terms'])+1)),'Candidate corrected exponent floor(n/2)-j with separately retained a1=1 matches exported values exactly; not certified from inaccessible primary paper. Source printed exponent floor((n-2)/2) fails n4 (10 versus6).')
extra['A005194_source_formula_counterexample']={'n':4,'printed_formula':10,'exported':6,'candidate_exponent':'floor(n/2)-j for n>=2; separately a1=1','candidate_proof_status':'unproved; finite exact checks only'}
N=45;r=[0,1]+[0]*(N-1)
for n in range(2,N+1):
 v=sum(sum(d*r[d] for d in sp.divisors(j))*r[n-j] for j in range(1,n));assert v%(n-1)==0;r[n]=v//(n-1)
u=[0]*(N+1)
for n in range(1,N+1):u[n]=r[n]-(sum(r[k]*r[n-k] for k in range(n+1))-(r[n//2] if n%2==0 else 0))//2
p=[0,0]+r[1:N]
def euler(c):
 a=[1]+[0]*N
 for n in range(1,N+1):
  v=sum(sum(d*c[d] for d in sp.divisors(k))*a[n-k] for k in range(1,n+1));assert v%n==0;a[n]=v//n
 return a
def weight(c,e):return [sum(e[n-j]*sum(c[d] for d in sp.divisors(j)) for j in range(1,n+1)) for n in range(N+1)]
ef=euler(u);er=euler(r);ep=euler(p)
for n,a in [(5195,ef),(5196,weight(u,ef)),(5197,weight(r,er)),(5198,ep),(5199,weight(p,ep))]:
 ck(n,a[S[n]['start']:S[n]['start']+len(S[n]['terms'])],'Exact Euler-product/marked-component coefficient identities. Rooted tree recurrence and Otter unrooting; no coefficient-index continuation.')
f=[0]*(N+1)
for n in range(1,N+1):f[n]=r[n]+sum(r[i]*f[n-i] for i in range(1,n))-sum(r[n-2*j]*f[j] for j in range(1,(n-1)//2+1))
ck(5200,f[1:len(S[5200]['terms'])+1],'Exact source formal functional equation coefficients, not independent automorphism enumeration.')
b=[0]+[r[n]-sum(r[n-2*j]*f[j] for j in range(1,(n-1)//2+1))-(f[n//2] if n%2==0 else 0) for n in range(1,N+1)]
ck(5201,b[1:len(S[5201]['terms'])+1],'Exact source GF coefficient identity; not a new independent proof of fixed-point classification.')
C[5202]=dict(type='not_independently_recomputed',exported_terms_checked=0,scope='Source triangle and bivariate product program inspected. Rooted/planted fixed-point statistic normalization differs from merely shifted rooted counts; no independent all-term computation or complex-index formula.')
fib=[0,1]
for n in range(30):fib.append(fib[-1]+fib[-2])
a=[0,1]
for n in range(2,len(S[5203]['terms'])):a.append(a[-1]*2**fib[n-1]+a[-2])
ck(5203,a,'Exact concatenation recurrence, actual offset0 seed0,1.')
rr=[1,1,1]
for n in range(3,25):rr.append(rr[-1]+rr[-3])
a=[0,0,0,1]
for n in range(4,len(S[5204]['terms'])):a.append(2**rr[n-4]*a[-1]+a[-3])
ck(5204,a,'Exact corrected source recurrence; a10=316006, original paper158022 rejected by arithmetic.')
words=['1','10']
for n in range(2,len(S[5205]['terms'])):words.append(words[-1]+words[-2])
ck(5205,(int(w,3) for w in words),'Exact base3 word concatenation at actual offset1. Source examples use an offset0 convention; not mixed into ledger.')
g=[0]
for n in range(1,len(S[5206]['terms'])):g.append(n-g[g[-1]])
ck(5206,g,'Exact nested recurrence; also exact quadratic-irrational floor using isqrt.')
assert g==[((n+1+isqrt(5*(n+1)**2))//2)-n-1 for n in range(len(g))]
M=sp.Matrix([[int(abs(i-j)<=1) for j in range(4)] for i in range(4)]);v=sp.eye(4)[:,0];a=[]
for n in range(len(S[5207]['terms'])):a.append(int(v[0]));v=M*v
ck(5207,a,'Exact integer4-state Motzkin transfer, includes newly prepended a0=1; no tail-only formula.')
x=sp.Symbol('x');assert M.charpoly(x).as_expr()==x**4-4*x**3+3*x**2+2*x-1
assert sp.gcd(M.charpoly(x).as_expr(),sp.diff(M.charpoly(x).as_expr(),x))==1
L=len(S[5208]['terms']);cost=[0]*(L+1)
for n in range(2,L+1):
 best=min(cost[j]+cost[n-j]+1 for j in range(1,n))
 for j in range(2,n):
  if n%j==0:best=min(best,cost[j]+cost[n//j]+1)
  z=j*j;k=2
  while z<=n:
   if z==n:best=min(best,cost[j]+cost[k]+1)
   z*=j;k+=1
 cost[n]=best
ck(5208,cost[1:],'Exact monotone expression-tree dynamic program over +,* and power. Trivial operands1 can be removed in a minimum.')
def sieve(k):
 n=k
 for i in range(k-1,0,-1):n=2*n-(n-1)%i-1
 return n
ck(5209,(sieve(n) for n in range(1,len(S[5209]['terms'])+1)),'Exact inverse block-selection maps; finite integer composition, not complex n.')
z=[0,1,1];rec=[1];record_positions=[1]
for n in range(3,100000):
 z.append(abs(z[-1]+2*z[-2]-n))
 if z[-1]>rec[-1]:rec.append(z[-1]);record_positions.append(n)
 if len(rec)>=len(S[5211]['terms']) and n>=len(S[5210]['terms']):break
ck(5210,z[1:len(S[5210]['terms'])+1],'Exact actual offset1 initial1,1 absolute recurrence.')
ck(5211,rec,'Exact strict records of computed recurrence, no claim infinitely many records.');extra['record_positions']=record_positions
mp.mp.dps=65
lam=[1+2*mp.cos(mp.pi*k/5) for k in range(1,5)];w=[mp.mpf(2)/5*mp.sin(mp.pi*k/5)**2 for k in range(1,5)]
def cont(z):return sum(wj*mp.exp(z*(mp.log(abs(lj))+(mp.j*mp.pi if lj<0 else 0))) for wj,lj in zip(w,lam))
fi=cont(mp.j);num=dict(exact='(2/5) Sum(k=1..4, sin(pi*k/5)^2 exp(i Log_upper(1+2cos(pi*k/5))))',real=mp.nstr(fi.real,35),imaginary=mp.nstr(fi.imag,35),working_precision_digits=65,interval_error_certified=False)
form='F(z)=(2/5) Sum(k=1..4, sin(pi*k/5)^2 exp(z L_k)), lambda_k=1+2cos(pi*k/5), L_k=log(lambda_k) for positive lambda, log|lambda_k|+i*pi for negative lambda.'
notes={5192:('Finite combinatorial measurement counts','Only five counts at offset2. The original finite-difference model is not a formula for noninteger size; finite interpolation excluded.'),5193:('Alpha-labelled graph enumeration; truncated factorial-power sum','Finite sum and parity term exact at integers. Extending j! or parity does not justify replacing floor(n/2), divergent infinite tail or moving upper bound. No full-index construction verified.'),5194:('Balanced symmetric graph enumeration; inconsistent displayed formula','Printed S(n,j) exponent fails n4. Candidate floor(n/2)-j, with exceptional a1=1 retained, matches all exported values but primary proof unavailable. Candidate correction is not asserted as a proven identity or analytic continuation.'),5195:('Unlabelled forests; multiset Euler product','Forests are multisets of unrooted trees. Exact Euler product acts on generating variable; analytic continuation of x is not continuation of forest-size coefficient n.'),5196:('Component-marked unlabelled forests','Differentiate bivariate Euler product at marking variable1; exact integer coefficients, no index continuation. Weighted component total is not number of forests.'),5197:('Component-marked rooted unlabelled forests','Rooted multiset Euler product and component marking yield exact coefficient identity. Fractional derivative in size is not automatically an admissible continuation.'),5198:('Planted-component unlabelled forests','Deleting degree1 plant gives c_k=r_(k-1), k>=2; c1=0. Actual offset1 a1=0; auxiliary empty forest at0 is not silently appended.'),5199:('Component-marked planted forests','Mark planted-component Euler product. No substitution of rooted for planted counts or arbitrary entire coefficient interpolation.'),5200:('Fixed vertices in rooted unlabelled trees','Formal equation A=T(1+A-A(x^2)) gives exact coefficients, not selected complex-index values. Automorphism-fixed statistic, not simply orbit count.'),5201:('Fixed vertices in unrooted trees','Uses rooted fixed-point series A(x^2). Exact coefficient equation is not continuation in dimension/size; no full-index formula through i verified.'),5202:('Fixed-point statistic in planted trees','Source bivariate recursion and triangle inspected; definition/normalization not replaced by a shift of A005200. No all-index complex formula independently justified.'),5203:('Binary Fibonacci-word encoding','Concatenation shifts by Fibonacci word lengths, exponential in a Binet quantity. Binet continuation of word length alone does not prove a continuation of word value; no branch/selection solution established.'),5204:('Third-order rabbit-word encoding','Known primary coding construction with corrected arithmetic a10. Finite length/concatenation recurrence not analytically interpolated by merely extending A000930.'),5205:('Base3 Fibonacci-word encoding','Actual offset1 begins1; examples labelled a0=1 use a different convention. Correct integer concatenation retained. Base parameter continuation differs from word-index continuation.'),5206:('Hofstadter G; irrational Beatty floor','Dekking gives known Wythoff/Beatty structure. Exact nested recurrence agrees with floor((n+1)/phi); dropping floor fails. Finite exponential-polynomial class excluded via binary first differences, not general nonexistence.'),5207:('Finite-state Motzkin walks; spectral exponential polynomial','Symmetric4-state transfer diagonalization gives all integers including a0=1. Fixed upper negative-eigenvalue logarithm and finite-dimensional selection only. Routine known Fourier family.'),5208:('Operator-oriented arithmetic complexity','Exact minimum over expression trees. A complex minimum, ordering of costs or merely continuing operation count is not an analytic prescription. No continuation found.'),5209:('Nested block sieve; integer map composition','Rank inverse at stage i is 2n-((n-1) mod i)-1. Integer composition proves terms; mod and number of stages cannot be complexified without another structural theorem.'),5210:('Piecewise-affine absolute-value recurrence','Absolute value is not holomorphic; replacing it by a branch of a square root needs a coherent domain and uniqueness theorem. No such full-index prescription verified.'),5211:('Record values of absolute recurrence','Finite strict record extraction exactly checked; record index is not the original recurrence time and infinitude of records not inferred.')}
refs={'label':dict(title='Sheppard, The factorial representation of balanced labelled graphs, Discrete Math15(1976),379-388',url='https://doi.org/10.1016/0012-365X(76)90051-0',scope='Primary indexed abstract only; full text403; candidate formula correction not source-certified.'),'forest':dict(title='Palmer–Schwenk, On the number of trees in a random forest, JCT B27(1979),109-121',url='https://doi.org/10.1016/0095-8956(79)90073-X',scope='Pinned OEIS formula/reference trail; direct primary page inaccessible, not full theorem audit.'),'fixed':dict(title='Harary–Palmer, Probability that a point of a tree is fixed, MPCPS85(1979),407-415',url='https://doi.org/10.1017/S0305004100055857',scope='Primary metadata/search scope; direct page inaccessible; source coefficient formulas examined, not full automorphism proof audit.'),'coding':dict(title='Gould–Kim–Hoggatt, Sequences associated with t-ary coding of Fibonacci rabbits, FQ15(1977),311-318',url='https://www.fq.math.ca/Scanned/15-4/gould.pdf',scope='Primary tables1/2 and coding recurrences, base3 section read. Table2 erroneous158022 differs from64*4937+38=316006; shifts kept explicit. No coefficient-index continuation theorem.'),'G':dict(title='Dekking, On Hofstadter G-sequence, JIS26(2023),23.9.2',url='https://cs.uwaterloo.ca/journals/JIS/VOL26/Dekking2/dek9.html',scope='Primary PDF introduction Eq.(1) read: known global floor((n+1)/phi) theorem, with1988 references; no complex-index formula audited.'),'spectral':dict(title='Felsner–Heldt, Lattice Path Enumeration and Toeplitz Matrices, JIS18(2015),15.1.3',url='https://cs.uwaterloo.ca/journals/JIS/VOL18/Felsner/felsner2.pdf',scope='Primary introduction/abstract on adjacency powers, spectra and trig sums; A005207 listed. Exact complex-index publication not asserted.')}
entries=[]
for n,d in S.items():
 yes=n==5207;key='label' if n in (5193,5194) else 'forest' if 5195<=n<=5199 else 'fixed' if 5200<=n<=5202 else 'coding' if 5203<=n<=5205 else 'G' if n==5206 else 'spectral' if yes else None;rs=[refs[key]] if key else []
 rr=dict(oeis_identifier=d['name'],sequence_identity=d['identity'],mathematical_class=notes[n][0],actual_offset=d['offset'],exceptional_term_handling=notes[n][1],integer_identity=d['formulas'] or d['identity'],explicit_continuation_formula=form if yes else None,analytic_domain_and_branches='Entire, fixed real logs on3 positive eigenvalues and upper log on1 negative eigenvalue; no zero eigenvalues.' if yes else None,F_i=num if yes else None,derivation_proof_status='structurally_proved_full_index' if yes else 'no_full_index_continuation_established',derivation=notes[n][1],proof_references=rs,proof_note='proofs.md',integer_verification=C[n],uniqueness_status='proved_in_fixed_four_exponential_span' if yes else 'unresolved',admissible_function_class='Span{exp(z L_k):k=1..4}, fixed displayed logs, all sample indices n>=0; no unrestricted analytic uniqueness.' if yes else None,restricted_class_obstruction=dict(status='proved_in_class_only',admissible_class='finite sums P_j(z)exp(alpha_j z)',proof='Binary first-difference recurrence would be eventually periodic, so average rational; Beatty slope irrational. See proofs.md.') if n==5206 else None,literature_status='unresolved',exact_publication_evidence=dict(status='No exact complex-index publication verified in bounded scope',references=rs,scope='Known integer/GF/morphic/spectral family recorded separately; missing hit not novelty.'),search_scope=dict(record='literature-scope.json',entry='Full pinned definition/formulas/comments/offset/reference trail examined.',depth='Bounded primary abstracts/table/sections and formula/family searches, not specialist novelty clearance.'),provisional_research_interest_score=1 if yes else None,score_rationale='Routine finite-spectrum catalogue construction.' if yes else 'Unscored; no verified substantive mechanism or novelty inference from missing formula.',investigation_status='complete' if yes else 'provisional',continuation_outcome='continuation_found' if yes else 'no_continuation_found',rigorous_continuation=yes,distinguished_continuation=yes,next_test='New growth/zero/application theorem beyond routine spectrum required before research promotion.' if yes else 'Require exact coefficient-index prescription, proof for actual integer offset and all exceptional terms, domain through i and an admissible selection condition; GF-variable continuation is separate.',novelty='PROVISIONAL; no novelty claimed',journal_viability='Not a manuscript candidate',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/A005/{d["name"]}.seq',commit=PIN,retrieved=DATE,sha256=sha((R/f'sources/{d["name"]}.seq').read_bytes()),retained_raw=f'sources/{d["name"]}.seq'))
 entries.append(dict(oeis=d['name'],review_status='SCREENED',continuation='YES' if yes else 'NO',literature='NO',literature_flag_scope='Exact complex-index publication not verified; known integer sources separately recorded. NO never proves nonexistence or novelty.',F_i=num if yes else None,formula=form if yes else None,branch_domain=rr['analytic_domain_and_branches'],evidence=notes[n][1],novelty_triage='routine' if yes else 'unresolved',journal_viability='not a manuscript candidate',research_record=rr))
counts=dict(screened=20,found=1,rigorous=1,complete_audited=1,distinguished=1,provisional=19,no_continuation_found=19,positive_proof_audits_pending=0,restricted_class_obstructions=1,new_ranked_leads=0,manuscript_candidates=0,exact_exported_checks=sum(v['exported_terms_checked'] for v in C.values()))
put('verification.json',dict(checks={S[n]['name']:v for n,v in C.items()},extra=extra,spectral_evaluation=num,counts=counts,limits='Finite exact comparisons supplement structural proofs; source GF consistency checks are not independent classification proofs. A005194 candidate not proven.'))
put('oeis-supplement-2026-11-15.json',dict(schema_version=2,methodology_version=2,scoring_policy_version=2,run_date=DATE,run_id=RUN,run_history=[dict(date=DATE,start='A005192',through='A005211',screens=20)],mode='supplemental_master_unreconciled',entries=entries,new_batch_counts=counts,next_untouched_accession='A005212',master_cumulative_totals=None,earlier_gaps=dict(count=106,earliest='A002560',provenance='inherited not recomputed'),unreconciled=['Nov7 recovery','Nov8/9 supplements'],candidate_queue_update='No additions/reranking; specialist audits preserved.'))
put('survey-statistics.json',dict(scope='New batch only',methodology_version=2,scoring_policy_version=2,counts=counts,ratios=dict(screening_frame_contribution='20/10000',complete_frame_contribution='1/10000',complete_screened='1/20',found_screened='1/20',rigorous_screened='1/20',rigorous_found='1/1',distinguished_screened='1/20',distinguished_found='1/1'),pending=dict(in_block=0,screened_incomplete=19,positive_proof_audits_pending=0,untouched_suffix=4789,earlier_inherited_gaps=106,current_master_pending=None),limits='Entry-level, nonrandom convenience frame. No clustering or independence confidence intervals.'))
put('research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Unchanged; full recovery reconciliation outstanding.',routine_constructions=['A005207'],candidate_identity_checks=[dict(oeis='A005194',status='unproved formula correction, not research lead',next_test='Read original Sheppard counting theorem and resolve exponent. Finite agreement does not prove candidate.')],methodology_version=2,scoring_policy_version=2))
put('literature-scope.json',dict(queries=['Sheppard balanced symmetric graphs alpha labelings 1976','Otter trees fixed points automorphisms planted trees Harary Robinson Schwenk','Hofstadter G sequence Dekking 2023 Beatty floor'],primary_sources=list(refs.values()),access_failures=['Sheppard full text403','Harary–Palmer and Palmer–Schwenk DOI pages inaccessible','No approved live Library master/schema read route or version guards; original four identities unchanged'],depth='Known source families and primary abstract/selected sections; no specialist novelty clearance.',submission_recommendation=None))
put('source-checksums.json',{f'sources/{d["name"]}.seq':sha((R/f'sources/{d["name"]}.seq').read_bytes()) for d in S.values()})
resume=dict(latest_run_id=RUN,latest_ledger=f'{PRE}/oeis-supplement-{DATE}.json',latest_resume_metadata=f'{PRE}/resume.json',next_untouched_supplemental_cursor='A005212',ledger_sha256=sha((R/f'oeis-supplement-{DATE}.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',counts_this_batch=counts)
put('resume.json',resume);put('canonical-resume.json',resume)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["investigation_status"]}|{e["research_record"]["mathematical_class"]}|' for e in entries)
(R/'STATUS.md').write_text(f'''# OEIS survey — {DATE}

New20 screens A005192–A005211. Complete audited1/20; found1/20; rigorous1/20 screened and1/1 found; distinguished1/20 screened and1/1 found, only in an explicit fixed four-exponential span.19 provisional investigations,0 pending within block;0 positive proof audits deferred. One restricted finite-exponential-polynomial obstruction (A005206), not general nonexistence. No new ranked lead or manuscript candidate. Methodology2/scoring2 unchanged.

[Ledger](oeis-supplement-{DATE}.json), [proofs](proofs.md), [verification](verification.json), [statistics](survey-statistics.json), [candidate summary](research-candidates.json). {counts['exact_exported_checks']} exact exported checks; several are source coefficient consistency checks, not independent enumeration proofs. All20 full pinned official exports/checksums retained. Reproduce with python review.py.

Routine A005207 spectral continuation includes actual a0=1; fixed upper branch for negative eigenvalue. A005194 printed formula fails n4; candidate exponent correction agrees finitely but is unproved. A005205 source examples use offset0 while actual offset1 starts1. Original rabbit-coding paper arithmetic error at a10 corrected to316006; no word-index continuation inferred from Binet length. Exact forest products and fixed-point GFs are not index continuations.

Primary literature depth bounded: coding tables/recurrences, spectral matrix introduction, G-sequence abstract, indexed graph-labeling abstract. Sheppard full text403; two forest/fixed-point DOI pages inaccessible. No novelty clearance. Master Library read/version guards unavailable; original four identities unchanged, no current cumulative totals asserted. Nov7/8/9 full-record reconciliation, earlier106 gaps includingA002560 and all incomplete prior audits remain.

Next durable untouched cursor after commit verification:A005212. Suffix A005212–A010000 contains4789 accessions; not total pending. No public release/submission/messages or schedule changes.

|OEIS|Continuation|Investigation|Class|
|---|---|---|---|
{rows}
''')
print(json.dumps(counts));print(json.dumps(num))
