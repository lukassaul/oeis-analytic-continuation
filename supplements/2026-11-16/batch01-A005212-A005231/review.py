from pathlib import Path
from fractions import Fraction as Q
from math import factorial,comb,isqrt
import json,hashlib
import mpmath as mp
R=Path(__file__).parent;DATE='2026-11-16';RUN='batch01-A005212-A005231';PRE=f'supplements/{DATE}/{RUN}';PIN='22f61a38082e35fa4d80f1b8c92d0874238bd522'
def put(p,x):(R/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(p):
 ls=p.read_text().splitlines();f=lambda k:'\n'.join(l.split(' ',2)[2] for l in ls if l.startswith('%'+k+' '))
 return dict(name=p.stem,identity=f('N'),offset=f('O'),start=int(f('O').split(',')[0]),formulas=f('F'),references=f('H')+'\n'+f('D'),terms=[int(v) for l in ls if l.startswith(('%S','%T','%U')) for v in l.split(' ',2)[2].split(',') if v])
S={n:parse(R/f'sources/A{n:06}.seq') for n in range(5212,5232)};C={};extra={}
def ck(n,a,scope):
 a=list(a);assert a==S[n]['terms'][:len(a)],(n,a,S[n]['terms'][:len(a)])
 C[n]=dict(type='exact',exported_terms_checked=len(a),range=[S[n]['start'],S[n]['start']+len(a)-1],passed=True,scope=scope)
def none(n,scope):C[n]=dict(type='not_independently_recomputed',exported_terms_checked=0,scope=scope)
ck(5212,(factorial(k) if k%2 else 0 for k in range(len(S[5212]['terms']))),'Actual defining factorial/parity identity. Printed EGF is an integral of correct EGF, not used.')
def tri(n):return sum(comb(n,2*k)*comb(2*k,k) for k in range(n//2+1))
ck(5213,(tri(k//2) if k%2==0 else (tri((k+1)//2)-tri((k-1)//2))//2 for k in range(len(S[5213]['terms']))),'Exact central trinomial parity identity including a0=1.')
L=len(S[5214]['terms']);ss=set(k*k for k in range(1,2*L));ss.update(k*(k+1)//2 for k in range(1,2*L))
ck(5214,sorted(ss)[:L],'Sorted union, square-triangular coincidences counted once; complete finite prefix.')
for n in (5215,5216,5219):none(n,'Definition, actual offset and Hanlon/Robinson reference trail examined. Graph enumeration not independently certified; labelled/unlabelled/identity classes not substituted.')
N=40
def mul(a,b):return [sum((a[j]*b[k-j] for j in range(k+1)),Q(0)) for k in range(N+1)]
def inv(a):
 b=[1/a[0]]+[Q(0)]*N
 for k in range(1,N+1):b[k]=-sum(a[j]*b[k-j] for j in range(1,k+1))/a[0]
 return b
def power1(c,alpha,stride=1):
 a=[Q(0)]*(N+1);b=Q(1)
 for k in range(N//stride+1):
  if k:b*=Q(alpha-k+1,k)*(-c)
  a[k*stride]=b
 return a
# psi=(1+2x)/(4sqrt(1-4x^2))-sqrt(1-4x)/4. Formal exact arithmetic.
a=power1(4,Q(-1,2),2);b=power1(4,Q(1,2));connected=[(a[k]+(2*a[k-1] if k else 0)-b[k])/4 for k in range(N+1)];assert connected[0]==0
E=[Q(1)]+[Q(0)]*N
for n in range(1,N+1):E[n]=sum(sum(d*connected[d] for d in range(1,k+1) if k%d==0)*E[n-k] for k in range(1,n+1))/n
ck(5217,E[:len(S[5217]['terms'])],'Exact source connected-series Euler transform, includes newly prepended empty graph at0. Source-GF consistency, not independent graph isomorphism counts.')
a=[Q(tri(k//2)) if k%2==0 else Q(0) for k in range(N+1)];b=mul(power1(3,Q(1,2)),power1(-1,Q(-1,2)))
g=[(a[k]+(2*a[k-1] if k else 0)-(a[k-2] if k>=2 else 0)-b[k])/4-int(k==1) for k in range(N+1)]
ck(5218,g[1:len(S[5218]['terms'])+1],'Exact radical GF germ, square roots normalized +1 at0; -x transient retained. No full-index continuation counted.')
# Independent height-by-abscissa dynamic programming for knight excursions and height1.
dp=[[0]*(2*N+3) for k in range(N+1)];dp[0][0]=1
for x in range(N+1):
 for h in range(2*N+1):
  if not dp[x][h]:continue
  for dx,dh in ((1,2),(1,-2),(2,1),(2,-1)):
   if x+dx<=N and 0<=h+dh<len(dp[0]):dp[x+dx][h+dh]+=dp[x][h]
A=[Q(dp[k][0]) for k in range(N+1)];B=[Q(dp[k][1]) for k in range(N+1)]
ck(5220,A[:len(S[5220]['terms'])],'Independent exact knight-path DP with horizontal size, nonnegative heights; includes empty path.')
ck(5221,B[:len(S[5221]['terms'])],'Independent exact DP for paths ending at height 1; source name lacks endpoint qualification, primary paper resolves it.')
zA=[Q(0)]+A[:-1];den=[Q(1)-zA[0]]+[-v for v in zA[1:]];iDen=inv(den)
Bformula=[Q(0),Q(0)]+mul(mul(A,A),iDen)[:-2];assert Bformula==B
C222=[A[k]+(mul(A,B)[k-2] if k>=2 else 0)+(mul(B,B)[k-1] if k>=1 else 0) for k in range(N+1)]
ck(5222,C222[:len(S[5222]['terms'])],'Exact source GF transforms A+x^2AB+xB^2, algebraically A+x^4A^3/(1-xA)^2. Independent endpoint model not asserted.')
P=[Q(1)-inv(A)[0]]+[-v for v in inv(A)[1:]]
ck(5223,P[:len(S[5223]['terms'])],'Exact first-return/primitive-excursion identity P=1-1/A; no Cauchy interpolation counted.')
# Coefficient polynomial identity tested as formal series.
A2=mul(A,A);A3=mul(A2,A);A4=mul(A3,A)
for n in range(N+1):
 coeff=(A4[n-4] if n>=4 else 0)-(A3[n-2] if n>=2 else 0)-(2*A3[n-3] if n>=3 else 0)+(A2[n-4] if n>=4 else 0)+(2*A2[n-2] if n>=2 else 0)+(2*A2[n-1] if n else 0)-A[n]-(2*A[n-1] if n else 0)+int(n==0)
 assert coeff==0
none(5224,'English ordinal self-reference source definition/examples examined; spelling conventions not silently changed. Prefix generator not independently executed.')
from fractions import Fraction
ck(5225,(sum(Fraction(factorial(n),factorial(n//k)*k**(n//k)) for k in range(1,n+1) if n%k==0) for n in range(1,len(S[5225]['terms'])+1)),'Exact equal-cycle permutations by n!/(k^m m!), n=k*m. Divisors of complex n not defined by this sum.')
aux=parse(R/'sources/A000638.seq');ct=aux['terms'];assert aux['start']==0 and ct[0]==1
at=[0]*len(ct);bb=[0]*len(ct)
for n in range(1,len(ct)):
 bb[n]=n*ct[n]-sum(bb[j]*ct[n-j] for j in range(1,n));num=bb[n]-sum(d*at[d] for d in range(1,n) if n%d==0);assert num%n==0;at[n]=num//n
ck(5226,at[:len(S[5226]['terms'])],'Exact inverse Euler transform of freshly pinned A000638; source identity check, not independent subgroup enumeration.')
bb2=[0]*len(ct)
for n in range(2,len(ct)):bb2[n]=at[n]-sum(bb2[d]*ct[n//d] for d in range(2,n) if n%d==0)
export227=bb2[:len(S[5227]['terms'])];export227[1]=1
ck(5227,export227,'Exact stated Dirichlet deconvolution uses auxiliary b1=d1=0. Actual exported a1=1 is a separate convention, restored only after deconvolution; independent species enumeration not asserted.')
a=[1];d=2
while len(a)<len(S[5228]['terms']):
 while d in a:d+=1
 a.append(a[-1]+d);d+=1
ck(5228,a,'Exact complement-greedy prefix; asymptotic expansion not exact continuation.')
a=[0,1,1]
for n in range(3,len(S[5229]['terms'])+1):
 k=a[n-2];assert 1<=k<n and 1<=n-k<n;a.append(a[k]+a[n-k])
ck(5229,a[1:],'Exact nested recurrence with defined backward arguments on checked range; asymptotic source claim not audited.')
a=[1]
for n in range(1,len(S[5230]['terms'])):
 m=1
 while m*(m+1)//2<n:m+=1
 a.append(sum(a[-m:]))
ck(5230,a,'Exact triangular-block lookback lengths; not the different Stern diatomic sequence.')
lim=S[5231]['terms'][-1];sig=[0]*(lim+1)
for d in range(1,lim+1):
 for k in range(d,lim+1,d):sig[k]+=d
ck(5231,(n for n in range(1,lim+1,2) if sig[n]>2*n),'Exact exhaustive odd divisor-sum sieve through largest exported term; omissions checked, not membership only.')
mp.mp.dps=65
zero=2*mp.pi/3
@mp.memoize
def T(z):
 def integrand(t):
  v=1+2*mp.cos(t)
  return mp.exp(z*(mp.log(abs(v))+(mp.j*mp.pi if v<0 else 0))) if v else 0
 return mp.quad(integrand,[0,zero,mp.pi])/mp.pi
f212=lambda z:mp.gamma(z+1)*(1-mp.cos(mp.pi*z))/2
f213=lambda z:(1+mp.cos(mp.pi*z))*T(z/2)/2+(1-mp.cos(mp.pi*z))*(T((z+1)/2)-T((z-1)/2))/4
F={5212:f212,5213:f213};nums={}
for n,f in F.items():
 v=f(mp.j);nums[n]=dict(exact='Substitute z=i in stated structural formula',real=mp.nstr(v.real,30),imaginary=mp.nstr(v.imag,30),working_precision_digits=65,interval_error_certified=False)
forms={5212:'F(z)=Gamma(z+1)*(1-cos(pi*z))/2',5213:'T(s)=1/pi Integral_0^pi (1+2cos(theta))^s dtheta, upper log for negative base; F(z)=(1+cos(pi*z))*T(z/2)/2+(1-cos(pi*z))*(T((z+1)/2)-T((z-1)/2))/4'}
notes={5212:('Odd factorials; Gamma times parity projector','Actual offset0 includes a0=0. Gamma/parity proves all samples. Printed -log(cos(arcsin x)) is an antiderivative of correct EGF x/(1-x^2), so not used without differentiation.'),5213:('Symmetric reduced schemes; central-trinomial parity transform','Signed-base central-trinomial moment kernel gives full-index parity construction, including actual a0=1. Domain Re z>-1 and fixed upper negative log; no arbitrary interpolation.'),5214:('Ordered union of squares and triangular numbers','Each family has polynomial parameter continuation, but sorting their union and merging coincidences changes index. Asymptotic quadratic law is not exact index continuation; no verified F(i).'),5215:('Labelled interval graph enumeration','Finite labelled graph counts and Hanlon structural reference examined; no full complex-size count, no replacement by interval representations or unlabelled count.'),5216:('Unlabelled identity interval graphs','Identity means trivial automorphism group, not all unlabelled interval graphs. No complex-index count or normalization proof established.'),5217:('Unlabelled unit interval graphs; Euler product','Exact connected GF/Euler coefficient check, including newly prepended a0=1. Continuing GF variable or using connected counts instead does not continue coefficient index.'),5218:('Reduced unit interval graphs; radical GF and transient','Exact radical coefficients verified; -x transient creates actual initial zeros. A tail special-function continuation without a1=0 is not full-sequence continuation.'),5219:('Identity unit interval graphs','Different reduced/identity classes preserved. No all-index structural continuation found from finite counts/reference trail.'),5220:('Nonnegative knight excursions by horizontal size','Exact DP and quartic GF known; algebraic GF continuation does not continue coefficient number. Nonnegative-support positive-measure Mellin class excluded by a1=0,a2=1, not general analytic continuations.'),5221:('Partial knight paths ending at height 1','Primary Baril–Ramirez resolves ambiguous OEIS name: endpoint1, not excursions. DP and A1=x^2*A^2/(1-x*A) exact; a0=0 prevents a finite-positive-measure Mellin continuation with mass at0 included.'),5222:('Algebraic knight-path transform','Known transform of excursion/height1 series checked, without inventing an endpoint interpretation. Nonnegative-support positive Mellin class excluded by a1=0,a2=1 only.'),5223:('Primitive knight excursions; first-return transform','P=1-1/A and exact checks. a0=0,a2=1 exclude finite-positive-measure Mellin class with moment0 equal mass. No general impossibility.'),5224:('English self-referential ordinal sentence','Spelling/convention-dependent self-description, no structural complex ordinal or index formula verified. Numerical analogues are different sequences.'),5225:('Permutations whose cycle lengths are all equal; divisor sum','Cycle-type counting proves integer formula and infinite EGF. Divisor sum and GF-variable continuation are not full-index continuation; no arbitrary complex divisor convention.'),5226:('Atomic species; connected permutation groups','Inverse Euler transform of pinned subgroup counts checked. Species size and symmetric-group degree discrete; coefficient/Dirichlet transforms do not justify analytic rank continuation.'),5227:('Substitution-indecomposable atomic species','Auxiliary b1=d1=0 deconvolution checked, with actual a0=0,a1=1 restored separately; not promoted to analytic continuation in degree, nor replaced by all atomic species.'),5228:('Hofstadter figure-figure complement-greedy sequence','Exact complement prefix. Jubin proves asymptotic expansions, not an exact analytic index identity or selection theorem; growth alone not continuation.'),5229:('Nested Mallows-type recurrence with lag2','Exact finite nested recurrence; not confused with original Conway sequence or other lags. Newly cited asymptotic n/psi theorem was not fully audited and is not index continuation.'),5230:('Stern triangular-lookback recurrence','Exact variable-memory integer recurrence. Blocks are indexed by triangular thresholds; replacing ceil(sqrt) changes samples and no analytic sewing/selection proof established.'),5231:('Odd abundant integers in sorted order','Exact divisor-sum sieve verifies complete exported prefix. Positive density/inverse-linear asymptotic does not continue enumeration index; odd perfect/weird questions not used as assumptions.')}
refs={
'gamma':dict(title='DLMF5.2',url='https://dlmf.nist.gov/5.2',scope='Gamma integral and meromorphic properties read; routine analytic tool, not exact index-publication evidence.'),
'hanlon':dict(title='Hanlon, Counting interval graphs, Trans AMS272(1982),383-426',url='https://doi.org/10.1090/S0002-9947-1982-0662044-8',scope='Primary indexed abstract and pinned entry formulas/reference trail; official PDF 403, not full specialist theorem audit.'),
'knight':dict(title='Labelle–Yeh, Dyck paths of knight moves, Discrete Appl Math24(1989),213-221; Baril–Ramirez, Knights paths towards Catalan numbers, author PDF dated2023',url='https://jl.baril.u-bourgogne.fr/knight.pdf',scope='Primary sections1–2 read: size versus length, excursion quartic, height1 GF and coefficients; no coefficient-index continuation theorem asserted.'),
'aronson':dict(title='Cloitre–Sloane–Vandermast, Numerical Analogues of Aronson sequence, JIS6(2003),03.2.2',url='https://cs.uwaterloo.ca/journals/JIS/VOL6/Cloitre/cloitre2.html',scope='Primary abstract: English sequence and distinct numerical analogues; no complex-index result.'),
'species':dict(title='Naughton–Pfeiffer, Integer sequences realized by subgroup pattern, JIS16(2013),13.5.8',url='https://cs.uwaterloo.ca/journals/JIS/VOL16/Naughton/naughton2.html',scope='Primary abstract/sequence list read. arXiv endpoint disabled; exact full-species enumeration and novelty audit not completed.'),
'figure':dict(title='Jubin, Asymptotic series for Hofstadter figure-figure sequences, JIS17(2014),14.7.2',url='https://cs.uwaterloo.ca/journals/JIS/VOL17/Jubin/jubin2.html',scope='Primary abstract and arXiv metadata; known asymptotic work not exact continuation.'),
'abundant':dict(title='Ross, A Perfect Number Generalization and Some Euclid-Euler Type Results, JIS27(2024),24.7.5',url='https://cs.uwaterloo.ca/journals/JIS/VOL27/Ross/ross3.html',scope='Primary abstract; generalized perfect numbers not sorted odd-abundant index continuation or proof of conditional odd-perfect statements.')}
entries=[]
for n,d in S.items():
 yes=n in F;key='gamma' if n==5212 else 'hanlon' if 5213<=n<=5219 else 'knight' if 5220<=n<=5223 else 'aronson' if n==5224 else 'species' if n in (5226,5227) else 'figure' if n==5228 else 'abundant' if n==5231 else None;rs=[refs[key]] if key else []
 domain=('Meromorphic C, holomorphic Re z>-1, contains all actual n>=0 and i; standard single-valued Gamma and cosine.' if n==5212 else 'Holomorphic Re z>-1, using real log on positive kernel and log|t|+i*pi on negative kernel. T is holomorphic Re s>-1; all three arguments regular including inactive sector atz0.') if yes else None
 sel=('Fixed class Gamma(z+1)*span{1,cos(pi*z)}; selection from n0,1 only. No all-meromorphic uniqueness.' if n==5212 else 'Fixed parity construction from a positive measure on[-1,3], fixed upper negative log, whose Mellin seed is holomorphic Re s>-1. Even-index values give every seed moment; compact moment uniqueness. No unrestricted analytic uniqueness.') if yes else None
 rr=dict(oeis_identifier=d['name'],sequence_identity=d['identity'],mathematical_class=notes[n][0],actual_offset=d['offset'],exceptional_term_handling=notes[n][1],integer_identity=d['formulas'] or d['identity'],explicit_continuation_formula=forms.get(n),analytic_domain_and_branches=domain,F_i=nums.get(n),derivation_proof_status='structurally_proved_full_index' if yes else 'no_full_index_continuation_established',derivation=notes[n][1],proof_note='proofs.md',proof_references=rs,integer_verification=C[n],uniqueness_status='proved_in_explicit_prescription_class' if yes else 'unresolved',admissible_function_class=sel,restricted_class_obstruction=dict(status='proved_in_class_only',class_description='Mellin transforms of finite positive measures on[0,infinity), actual moments and zero-index mass where applicable',proof='proofs.md; zero mass or zero first moment contradicts a2=1',not_general_nonexistence=True) if 5220<=n<=5223 else None,literature_status='unresolved',exact_publication_evidence=dict(status='Exact complex-index publication not verified in bounded scope',references=rs,scope='Known integer/GF constructions separately recorded; missing hit never novelty.'),search_scope=dict(record='literature-scope.json',entry='Full pinned definition/formulas/comments/offset/reference trail examined.',depth='Bounded primary abstract/selected sections and family/formula searches, no specialist novelty clearance.'),provisional_research_interest_score=1 if yes else None,score_rationale='Routine standard Gamma/parity or moment construction.' if yes else 'Unscored; missing formula/search hit does not imply mathematical promise.',investigation_status='complete' if yes else 'provisional',continuation_outcome='continuation_found' if yes else 'no_continuation_found',rigorous_continuation=yes,distinguished_continuation=yes,next_test='A substantive new characterization/growth/zero/application theorem beyond this routine prescription is needed.' if yes else 'Need a structurally selected coefficient-index formula matching every actual integer and exceptional term, with a domain through i; GF-variable extension and asymptotic fits are insufficient.',novelty='PROVISIONAL; none claimed',journal_viability='Not a manuscript candidate',method_version=2,scoring_policy_version=2,retrieval_provenance=dict(url=f'https://raw.githubusercontent.com/oeis/oeisdata/{PIN}/seq/A005/{d["name"]}.seq',commit=PIN,retrieved=DATE,sha256=sha((R/f'sources/{d["name"]}.seq').read_bytes()),retained_raw=f'sources/{d["name"]}.seq'))
 entries.append(dict(oeis=d['name'],review_status='SCREENED',continuation='YES' if yes else 'NO',literature='NO',literature_flag_scope='No exact full-index publication verified in stated scope; known integer/GF sources separate, NO not novelty/nonexistence.',F_i=nums.get(n),formula=forms.get(n),branch_domain=domain,evidence=notes[n][1],novelty_triage='routine' if yes else 'unresolved',journal_viability='not a manuscript candidate',research_record=rr))
counts=dict(screened=20,found=2,rigorous=2,complete_audited=2,distinguished=2,provisional=18,no_continuation_found=18,positive_proof_audits_pending=0,restricted_class_obstructions=4,new_ranked_leads=0,manuscript_candidates=0,exact_exported_checks=sum(v['exported_terms_checked'] for v in C.values()),source_exports=21,supporting_not_newly_screened=['A000638'])
put('verification.json',dict(checks={S[n]['name']:v for n,v in C.items()},numerics=nums,counts=counts,qualifications='GF/Euler/Dirichlet checks are exact source consistency, not independent isomorphism enumeration. A000638 supporting source only, not newly reviewed.'))
put('oeis-supplement-2026-11-16.json',dict(schema_version=2,methodology_version=2,scoring_policy_version=2,run_date=DATE,run_id=RUN,mode='supplemental_master_unreconciled',run_history=[dict(date=DATE,start='A005212',through='A005231',screens=20)],entries=entries,new_batch_counts=counts,next_untouched_accession='A005232',master_cumulative_totals=None,earlier_gaps=dict(count=106,earliest='A002560',provenance='inherited, not recomputed'),unreconciled=['Nov7 recovery','Nov8/9 supplements'],candidate_queue_update='No additions/reranking; specialist audits preserved.'))
put('survey-statistics.json',dict(scope='New batch only',methodology_version=2,scoring_policy_version=2,counts=counts,ratios=dict(screening_frame_contribution='20/10000',complete_frame_contribution='2/10000',complete_screened='2/20',found_screened='2/20',rigorous_screened='2/20',rigorous_found='2/2',distinguished_screened='2/20',distinguished_found='2/2'),pending=dict(in_block=0,screened_incomplete=18,positive_proof_audits_pending=0,untouched_suffix=4769,earlier_inherited_gaps=106,current_master_pending=None),limits='Entry-level nonrandom convenience frame; no family clustering counts/independence confidence intervals.'))
put('research-candidates.json',dict(new_ranked_leads=[],manuscript_candidates=[],inherited_queue='Unchanged; full recovery reconciliation outstanding.',routine_constructions=['A005212','A005213'],methodology_version=2,scoring_policy_version=2))
put('literature-scope.json',dict(queries=['Hanlon enumeration interval graphs reduced unit interval schemes 1982','Labelle Yeh Dyck paths knight moves 1989 analytic generating function','Cloitre Sloane Vandermast Numerical analogues Aronson sequence 2003'],primary_sources=list(refs.values()),access_failures=['Hanlon official AMS PDF 403; indexed abstract available','Naughton arXiv endpoint disabled; JIS primary abstract available','Library master/schema live read and version guards unavailable; originals unchanged'],depth='Bounded primary selected sections, abstract/metadata and formula/family trails, not novelty clearance.',submission_recommendation=None))
put('source-checksums.json',{str(p.relative_to(R)):sha(p.read_bytes()) for p in sorted((R/'sources').glob('*.seq'))})
resume=dict(latest_run_id=RUN,latest_ledger=f'{PRE}/oeis-supplement-{DATE}.json',latest_resume_metadata=f'{PRE}/resume.json',next_untouched_supplemental_cursor='A005232',ledger_sha256=sha((R/f'oeis-supplement-{DATE}.json').read_bytes()),unreconciled_master=True,earliest_inherited_pending='A002560',counts_this_batch=counts)
put('resume.json',resume);put('canonical-resume.json',resume)
rows='\n'.join(f'|{e["oeis"]}|{e["continuation"]}|{e["research_record"]["investigation_status"]}|{e["research_record"]["mathematical_class"]}|' for e in entries)
(R/'STATUS.md').write_text(f'''# OEIS survey — {DATE}

New 20 mathematical screens A005212–A005231. Complete audited 2/20; found 2/20; rigorous 2/20 screened and 2/2 found; distinguished 2/20 screened and 2/2 found, ONLY within the fixed classes in proofs.md. 18 provisional investigations, 0 pending within block; 0 positive proof audits deferred. 4 restricted nonnegative-positive-measure Mellin obstructions, not general nonexistence. No new ranked lead/manuscript candidate. Methodology 2/scoring 2 unchanged.

[Ledger](oeis-supplement-{DATE}.json), [proofs](proofs.md), [verification](verification.json), [statistics](survey-statistics.json), [candidate summary](research-candidates.json). {counts['exact_exported_checks']} exact exported comparisons, including qualified source-GF consistency checks. 20 full pinned exports plus supporting A000638 retained; supporting source is not a new review.

Routine positives A005212 Gamma/parity, A005213 central-trinomial parity integral include actual index-0 terms. Printed A005212 EGF is shifted (antiderivative), correct EGF x/(1-x^2) retained. Primary Baril–Ramirez paper resolves A005221 as partial paths ending at height 1, not excursions; horizontal size differs from path length. Other algebraic GFs not promoted to coefficient-index continuation. Hanlon official PDF 403; Naughton arXiv disabled, JIS abstracts available. Bounded primary selected-section/abstract review, no novelty clearance.

Next durable cursor after commit verification: A005232. Untouched suffix A005232–A010000 contains 4769 accessions, not total pending. Earlier 106 inherited gaps/earliest A002560, incomplete audits, Nov 7/8/9 full-record reconciliation remain. No current cumulative master totals asserted. Library master live read/version guards unavailable; original four identities unchanged. No public release/submission/messages or schedule changes.

|OEIS|Continuation|Investigation|Class|
|---|---|---|---|
{rows}
''')
print(json.dumps(counts));print(json.dumps(nums))
