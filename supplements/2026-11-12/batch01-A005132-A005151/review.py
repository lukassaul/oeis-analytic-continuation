import json,hashlib,math,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sympy as sp
R=Path(__file__).parent
C='22f61a38082e35fa4d80f1b8c92d0874238bd522'
refs={
'pi':{'title':'Newman–Shanks, On a sequence arising in series for pi; appendix by Zagier','publication':'Math. Comp.42 (1984),199–217','url':'https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1090/S0025-5718-1984-0725996-9/fulltext.pdf','scope':'Primary introduction, growth discussion and modular appendix sections read. Positivity, congruences, known modular structure/asymptotics precede this review; no new index continuation established.'},
'brent':{'title':'Brent, On the constant terms of certain meromorphic modular forms for Hecke groups','url':'https://arxiv.org/abs/2212.12515','scope':'Primary abstract read; polynomial interpolation of modular constant terms is distinct from coefficient-index continuation.'},
'clausen':{'title':'DLMF16.12.2, Clausen formula','url':'https://dlmf.nist.gov/16.12.E2','scope':'Product identity checked with a=b=1/4; used for an exact GF rewrite, not an index-continuation theorem.'},
'euler':{'title':'DLMF15.6.1, Euler integral','url':'https://dlmf.nist.gov/15.6.E1','scope':'Integral representation checked for a=b=1/4,c=1; since Gamma(c)=1, ordinary and normalized hypergeometric functions agree.'},
'lattice':{'title':'Allombert–Chenevier, Unimodular Hunting II','url':'https://arxiv.org/abs/2410.19569','publication':'Forum Math. Sigma13 (2025),e136','scope':'Primary abstract and publication metadata read; rank28 isometry classification and restricted rank29 classification. These are dimension-specific counts, not a continuous-dimension theorem or an unweighted count obtained from a mass formula.'},
'inventory':{'title':'Cain–Enin, Inventory Loops','url':'https://arxiv.org/abs/2004.00209','scope':'Primary abstract read; infinite-base inventory theorem not silently applied to all decimal encodings. The particular A005151 fixed point is independently verified exactly.'},
'gamma':{'title':'Char, On Stieltjes’ continued fraction for the gamma function','url':'https://ntrs.nasa.gov/citations/19800049951','publication':'Math. Comp.34 (1980),547–551','scope':'Institutional bibliographic record inspected; no downloadable proof there. OEIS exact quotient-difference algorithm independently reproduced, but no coefficient-index continuation verified.'}}
queries=['Newman Shanks sequence arising series pi Beukers hypergeometric','A005148 analytic continuation','A005148 Mellin hypergeometric','On Stieltjes gamma function Char1980','Number index modular group Godsil']

def parse(n):
 p=R/'sources'/f'A{n:06}.seq';txt=p.read_text()
 def tag(c):return [s.split(' ',2)[2] for s in txt.splitlines() if s.startswith('%'+c+' ')]
 return p,tag,[int(v) for v in ','.join(tag('S')+tag('T')+tag('U')).split(',') if v.strip()]
# Exact quotient-difference table, matching the continued-fraction coefficients.
L=12
mom=lambda p:F((-1)**p*sp.bernoulli(2*p+2), (2*p+1)*(2*p+2))
m={(n,1):F(0) for n in range(L+1)}
for n in range(L):m[n,2]=mom(n+1)/mom(n)
for k in range(3,L+1):
 for n in range(L-k+2):
  m[n,k]=m[n+1,k-2]+m[n+1,k-1]-m[n,k-1] if k%2 else m[n+1,k-2]*m[n+1,k-1]/m[n,k-1]
for n in range(L+1):m[n,1]=mom(n)
cf=[m[0,k] for k in range(1,L+1)]
# Exact coefficient operators used for the modular/pi entries.
def negative_product_coefficient(exponent,N):
 out=[1]+[0]*N
 for k in range(1,N+1):
  nxt=[0]*(N+1)
  for j in range(N//k+1):
   coeff=(-1)**j*math.comb(exponent+j-1,j)
   for d in range(N-j*k+1):nxt[d+j*k]+=out[d]*coeff
  out=nxt
 return out[N]
obstruction148='''Class: F(z)=integral_[0,R] t^z dmu(t) for Re(z)>0, mu a finite signed Borel measure, with an analytic extension through z=0 and F(n)=a(n) for every n>=0. Such a full-sequence continuation cannot exist. Let H(y)=2F1(1/4,1/4;1;y). The exact GF is A(x)=((1-64x)^(-1/2)/H(64x)^2-1)/24 near0. Put M=mu([0,R]). If mu has the required positive moments, its Stieltjes GF integral (1-xt)^(-1)dmu(t) equals M+A(x), and equality extends down the negative real axis: Euler's integral makes H(-u)>0 there. For u>2, restricting that integral to v in[1/u,1/2] gives H(-u)>=c*u^(-1/4)*log(u/2), c>0. Therefore (1+u)^(-1/2)/H(-u)^2 tends to0, so A(-s) tends to-1/24 as s tends to infinity. Dominated convergence on finite signed measures gives mu({0})=M-1/24. Consequently mu((0,R])=1/24 regardless of M, and the limit as z decreases to0 through positive reals of the Mellin integral is1/24. If one additionally requires the ordinary zeroth moment to equal a(0)=0, the forced atom is mu({0})=-1/24. This contradicts continuity at0 and F(0)=0. This argument does NOT assert existence of any representing measure, exclude generalized distributions or other kernels, or prove general nonexistence of analytic continuation.'''
records=[]
for n in range(5132,5152):
 aid=f'A{n:06}';p,tag,terms=parse(n);offset=int(tag('O')[0].split(',')[0]);calc=None;ev=[];score=None;restriction=None;transform=None;formula=None;domain=None;proof='';identity='';exc=f'Actual offset{offset}; a({offset})={terms[0]}. No invented pre-offset terms.';nexttest=None
 if n==5132:
  cls='History-dependent greedy arithmetic recurrence';identity='a(0)=0; subtract n from a(n-1) if the result is nonnegative and has not appeared, otherwise add n.'
  calc=[0];seen={0}
  for k in range(1,len(terms)):
   v=calc[-1]-k;v=v if v>=0 and v not in seen else calc[-1]+k;calc.append(v);seen.add(v)
  proof='Definition gives an exact integer recurrence with memory of the whole previous set. Choosing a complex sign or smoothing the membership test is not a verified analytic continuation.'
 elif n==5133:
  cls='Finite-index subgroup count for PSL2(Z)=C2*C3; formal logarithmic derivative';identity='Let h_j(n)=n! Sum_{k=0..floor(n/j)}1/(j^k k!(n-jk)!), j=2,3; b_n=h_2(n)h_3(n)/n!. Then a(n)=n b_n-Sum_{k=1..n-1}a(k)b_(n-k).'
  B=[]
  for k in range(len(terms)+1):
   h=lambda j:sum((F(math.factorial(k),j**q*math.factorial(q)*math.factorial(k-j*q)) for q in range(k//j+1)),F(0))
   B.append(h(2)*h(3)/math.factorial(k))
  calc=[]
  for k in range(1,len(terms)+1):
   v=k*B[k]-sum((calc[j-1]*B[k-j] for j in range(1,k)),F(0));assert v.denominator==1;calc.append(v.numerator)
  proof='PSL2(Z) permutation actions correspond to a permutation of order dividing2 and one of order dividing3. Decomposition into transitive orbits yields the formal exponential/logarithmic identity; coefficient comparison gives the exact recurrence. This is not a convergent complex-index formula.';transform='A(x)=x S\'(x)/S(x), S(x)=Sum b_n x^n, interpreted formally; do not assume ordinary GF convergence.'
 elif 5134<=n<=5141:
  cls={5134:'Isometry-class counts of positive definite integral unimodular lattices by dimension',5135:'Laminated-lattice isometry-class counts by dimension',5136:'Extremal minimum norm of unimodular lattices',5137:'Extremal minimum distance of self-dual codes',5138:'Determinant2 lattice counts by dimension',5139:'Determinant3 lattice counts by dimension',5140:'Determinant4 lattice counts by dimension',5141:'Genera of quadratic forms by absolute determinant; precise form class requires source audit'}[n]
  identity=tag('N')[0];proof='Finite classification/extremal data and referenced source examined at OEIS-entry level. No all-index structural formula or continuous dimension/determinant mechanism established. Fitting the finite list is arbitrary interpolation and excluded. The cited Conway–Sloane book/chapter was not accessed; published extrema/counts were not independently certified.'
  if n==5134:ev=[refs['lattice']];proof+=' The linked primary classification abstract was read. A weighted mass formula is not an unweighted number of isometry classes; no substitution of these quantities is permitted.'
  if n==5136:proof+=' The OEIS extension note gives uncertain alternatives at further dimensions; none is treated as an exact continuation.'
  if n==5137:exc+=' The parameter is n while code length is2n; no mixing of these indices.'
 elif n in (5142,5143,5144):
  cls={5142:'Unlabeled connected bipartite graph counts',5143:'Sub-Eulerian graph counts; graph-class definition requires original reference',5144:'Sub-Hamiltonian graph counts; graph-class definition requires original reference'}[n]
  identity=tag('N')[0];proof='Graph-counting definitions and the available entry formulas/reference trails were examined. No verified coefficient-index analytic mechanism; finite graph counts and cycle-index/Euler transforms do not select analytic n.'
  if n==5142:
   def graph_count(k):
    pairs=list(itertools.combinations(range(k),2));classes=set()
    for mask in range(1<<len(pairs)):
     edges={pairs[j] for j in range(len(pairs)) if mask>>j&1};adj=[[] for _ in range(k)]
     for a,b in edges:adj[a].append(b);adj[b].append(a)
     color={0:0};todo=[0];ok=True
     while todo and ok:
      a=todo.pop()
      for b in adj[a]:
       if b not in color:color[b]=1-color[a];todo.append(b)
       elif color[b]==color[a]:ok=False;break
     if not ok or len(color)!=k:continue
     code=min(tuple(sorted(tuple(sorted((perm[a],perm[b]))) for a,b in edges)) for perm in itertools.permutations(range(k)))
     classes.add(code)
    return len(classes)
   calc=[1]+[graph_count(k) for k in range(1,6)]
   exc='Offset0; a(0)=1 is an OEIS convention, not the usual connected-empty-graph test. Color-class swap is identified.'
  else:proof+=' The referenced Field Guide was not accessed; the precise sub-class convention and full finite enumeration remain unaudited.'
 elif n==5145:
  cls='Triangularly repeated prime sequence';identity='a(m)=p_k where k(k-1)/2<m<=k(k+1)/2; equivalently k=floor(1/2+sqrt(2m)).'
  calc=[int(sp.prime((math.isqrt(8*k)+1)//2)) for k in range(1,len(terms)+1)]
  proof='Triangular run boundaries give the exact integer rank identity for every m>=1. Neither flooring a complex square root nor an approximate nth-prime function is an analytic continuation.'
 elif n in (5146,5147):
  cls='Numerator/denominator extraction of Stieltjes gamma continued-fraction coefficients';which='numerator' if n==5146 else 'denominator';identity=f'a(n) is the reduced {which} of the (n+1)st quotient-difference coefficient constructed from s_j=(-1)^j B_(2j+2)/((2j+1)(2j+2)).'
  calc=[v.numerator if n==5146 else v.denominator for v in cf];proof='Exact rational quotient-difference table independently reproduces the complete exported prefix. The gamma function variable in the continued fraction is different from the coefficient number n; numerator/denominator extraction via integer gcd has no verified complex-index extension.';ev=[refs['gamma']]
 elif n==5148:
  cls='Newman–Shanks modular/pi coefficients; reciprocal hypergeometric GF';identity='a(0)=0; for n>=1, Sum_{k=0..n} binom(2(n-k),n-k)^3 a(k)=binom(2n,n)(16^n-binom(2n,n)^2)/24.'
  calc=[0]
  for k in range(1,len(terms)):
   cb=math.comb(2*k,k);v=F(cb*(16**k-cb**2),24)-sum(math.comb(2*(k-j),k-j)**3*calc[j] for j in range(k));assert v.denominator==1;calc.append(v.numerator)
  # Independent exact Clausen coefficient check, not just numerical agreement.
  hs=[F(sp.rf(F(1,4),j)**2,math.factorial(j)**2)*64**j for j in range(len(terms))]
  assert all(sum(hs[j]*hs[k-j] for j in range(k+1))==math.comb(2*k,k)**3 for k in range(len(terms)))
  transform='A(x)=Sum_{n>=0}a(n)x^n=1/24*((1-64x)^(-1/2)/2F1(1/4,1/4;1;64x)^2-1), initially |x| small. Along x<0 take the positive square root and positive Euler-integral hypergeometric value; no denominator zeros there.'
  proof='Summing the exact binomial convolution gives A(x)C(x)=((1-64x)^(-1/2)-C(x))/24, where C(x)=Sum binom(2n,n)^3 x^n. Pochhammer expansion and Clausen give C(x)=2F1(1/4,1/4;1;64x)^2. This is an exact generating-variable identity, NOT coefficient-index continuation.'
  exc='Offset0, a(0)=0. The source product formula (1/24)[x^n]Product(1+x^(2k-1))^(24n) applies only n>=1: at n0 it would give1/24, not0. The subtracted1 in the derived GF handles the true zero coefficient.'
  ev=[refs['pi'],refs['brent'],refs['clausen'],refs['euler']];score=2
  restriction={'status':'proved_in_defined_class','admissible_class':'Mellin transforms of finite signed measures on a compact nonnegative interval, analytically extending through0 and matching all n>=0','proof':obstruction148,'global_nonexistence_claim':False,'measure_existence_claim':False}
  nexttest='Bounded catalogue follow-up, not ranked manuscript lead: determine whether the hypergeometric GF has a finite signed Stieltjes measure via its cut discontinuity and zero structure. Any ordinary compact-measure Mellin continuation already fails a0; a different intrinsic normalization/mechanism and a substantive new theorem would be needed. Compare Newman–Shanks/Zagier and Brent before any novelty claim.'
 elif n==5149:
  cls='Coefficients of inverse modular product series';identity='If Y(q)=q Product_{k>=1}(1+q^k)^24, a(n)=[x^n]Y^(-1)(x)=(1/n)[q^(n-1)]Product_{k>=1}(1+q^k)^(-24n), n>=1.'
  calc=[F(negative_product_coefficient(24*k,k-1),k) for k in range(1,len(terms)+1)];assert all(v.denominator==1 for v in calc);calc=[v.numerator for v in calc]
  proof='Formal Lagrange inversion gives the exact all-integer coefficient formula; each target coefficient needs finitely many factors. Inversion in the generating variable does not continue the coefficient index.';ev=[refs['pi']]
 elif n==5150:
  cls='Decimal look-and-say word morphism; integer encoding';identity='Start word1; concatenate each maximal consecutive run length followed by its digit. Interpret the resulting decimal word as an integer.'
  word='1';calc=[]
  for _ in terms:
   calc.append(int(word));word=''.join(str(len(list(g)))+k for k,g in itertools.groupby(word))
  proof='Exact word iteration verifies the exported prefix. Audioactive-element linear recurrences for digit lengths or counts are different sequences and cannot be assigned as continuations of the full decimal integer. No full encoded-index continuation established.'
 elif n==5151:
  cls='Decimal digit inventory iteration, eventually fixed';identity='Start1; replace by concatenating count(d),d for present digits d in increasing order. Fixed point21322314 is reached at n13.'
  word='1';calc=[]
  for _ in terms:
   calc.append(int(word));ct=Counter(word);word=''.join(str(ct[d])+d for d in sorted(ct))
  assert word=='21322314';proof='The finite orbit is computed exactly and the fixed point is checked by the same map, proving a(n)=21322314 for all n>=13. A rational GF with a nonconstant polynomial part does NOT imply a full Binet continuation: the exceptional prefix cannot simply be discarded.';ev=[refs['inventory']]
  restriction={'status':'proved_in_defined_class','admissible_class':'Finite exponential polynomials Sum P_j(z)exp(alpha_j z)','proof':'Subtract the constant fixed-point value. If a finite exponential polynomial represented the full sequence, its sampled sequence would satisfy a constant-coefficient recurrence with nonzero trailing coefficient (all characteristic bases exp(alpha_j) are nonzero). The zero tail forces every earlier value to be zero by backward recurrence. But a(1)-21322314 is nonzero. Contradiction only in this class; no general impossibility theorem.','global_nonexistence_claim':False}
 checked=0
 if calc is not None:
  assert calc==terms[:len(calc)],(aid,calc[:8],terms[:8]);checked=len(calc)
 rr={'oeis_identifier':aid,'sequence_identity':tag('N')[0],'mathematical_class':cls,'explicit_continuation_formula':None,'analytic_domain_and_branches':None,'F_i':None,'actual_offset':tag('O')[0],'exceptional_term_handling':exc,'integer_identity':identity,'transform_identity':transform,'derivation_proof_status':'no_full_index_continuation_established','derivation':proof,'proof_references':ev,'integer_verification':{'type':'exact' if checked else 'not_independently_verified','exported_terms_checked':checked,'range':[offset,offset+checked-1] if checked else None,'all_checked_passed':True if checked else None,'limits':'Finite checks do not prove index continuation. Classification/extremal counts with zero checked terms were examined mathematically but not independently recomputed.'},'uniqueness_status':'unresolved','admissible_function_class':None,'restricted_class_obstruction':restriction,'literature_status':'unresolved','exact_publication_evidence':{'status':'no_full_index_publication_verified','references':ev,'scope':'Known integer structures, gamma-variable, GF-variable, modular-form and word-dynamical results are separate from index continuation.'},'provisional_research_interest_score':score,'score_rationale':'Exact hypergeometric foothold, proved restricted Mellin obstruction and a falsifiable signed-Stieltjes-measure test; likely routine normalization follow-up, not a manuscript lead.' if score else 'Unscored. Search failure, finite-data hardness and lack of formula do not establish interest or novelty.','investigation_status':'provisional','continuation_outcome':'no_continuation_found','rigorous_continuation':False,'distinguished_continuation':False,'next_test':nexttest,'novelty':'PROVISIONAL; no novelty claimed','journal_viability':'No manuscript candidate; no submission recommendation.','retrieval_provenance':{'url':f'https://raw.githubusercontent.com/oeis/oeisdata/{C}/seq/A005/{aid}.seq','main_entry':f'https://oeis.org/{aid}','commit':C,'retrieved':'2026-11-12','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'retained_raw':f'sources/{aid}.seq'},'search_scope':{'queries':queries,'entry_material':'Full pinned official definition, offset, formulas, comments and reference trails retained and examined; routine programs inspected where relevant.','primary_sources_read':ev,'literature_depth':'Bounded formula/family/author trails, not specialist novelty clearance. Referenced books and all classification proofs not re-audited.'},'method_version':2,'scoring_policy_version':2}
 records.append({'oeis':aid,'review_status':'SCREENED','continuation':'NO','F_i':None,'literature':'NO','literature_flag_scope':'No full-index continuation source verified within stated scope; known generating-variable/arithmetic literature recorded separately. Not nonexistence or novelty.','formula':None,'branch_domain':None,'evidence':proof,'novelty_triage':'unresolved','journal_viability':'not a manuscript candidate','research_record':rr})
stats={'scope':'New batch only, master unreconciled','screened':20,'pending_in_block':0,'complete_audited':0,'provisional':20,'found':0,'rigorous':0,'distinguished':0,'positive_proof_audits_pending':0,'new_manuscript_candidates':0,'new_ranked_theorem_leads':0,'routine_normalization_followups':1,'restricted_class_obstructions':2,'screening_frame_contribution':'20/10000 new screens','complete_frame_contribution':'0/10000 new complete records','complete_among_screened':'0/20','found_among_screened':'0/20','rigorous_among_screened':'0/20','rigorous_among_found':'0/0 undefined, no positives','distinguished_among_screened':'0/20','distinguished_among_found':'0/0 undefined, no positives','unaudited_or_provisional':'20/20 provisional; zero positive proof audits pending','entry_level_only':True,'interpretation':'No updated cumulative master totals or representative sampling inference. Zero verified positives in this block is not a general nonexistence claim.'}
ledger={'schema_version':2,'methodology_version':2,'scoring_policy_version':2,'run_date':'2026-11-12','run_id':'batch01-A005132-A005151','mode':'supplemental_not_reconciled_with_master','run_inputs':'run-inputs.json','entries':records,'survey_statistics':stats,'run_history':[{'range':['A005132','A005151'],'counts':stats}],'ranked_research_candidates':{'new_manuscript_or_theorem_leads':[],'routine_followups':[{'oeis':'A005148','score':2,'status':'PROVISIONAL normalization audit, not a verified continuation','note':'See A005148-normalization-audit.md; no promotion into inherited theorem ranking.'}],'inherited_priorities_preserved':True,'note':'Historical repository queue and user-reported November priorities remain separate; no specialist record overwritten.'},'next_untouched_supplemental_cursor':'A005152','master_next_pending':None,'historical_counts':'Historical October30 checkpoint summary and user-reported November7 recovery baseline remain distinct and unreconciled; no current cumulative total asserted.','remaining_work':'A005152 onward through A010000;106 earlier gaps including A002560; classification/proof/uniqueness backlogs and missing November7/8/9 full-record reconciliation remain.','access_failures':['Library current read/materialize routes and version guards unavailable: original four identities untouched.','AMS Newman–Shanks PDF timed out; author-hosted Zagier PDF fallback succeeded.','Vidal arXiv page inaccessible; no claim of having read its full proof.','Referenced lattice/graph books not accessed; original classification counts not recomputed.'],'publication':'No public release, submission or person-directed messages.'}
(R/'oeis-supplement-2026-11-12.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
(R/'survey-statistics.json').write_text(json.dumps(stats,indent=2))
(R/'research-candidates.json').write_text(json.dumps(ledger['ranked_research_candidates'],indent=2))
(R/'literature-scope.json').write_text(json.dumps({'queries':queries,'primary_sources':refs,'limits':'No specialist novelty clearance; primary reading scopes explicit.'},indent=2,ensure_ascii=False))
(R/'resume.json').write_text(json.dumps({'run_id':ledger['run_id'],'next_untouched_supplemental_cursor':'A005152','earliest_inherited_pending':'A002560','earlier_gap_count':106,'master_unreconciled':True,'ledger':'oeis-supplement-2026-11-12.json','ledger_sha256':hashlib.sha256((R/'oeis-supplement-2026-11-12.json').read_bytes()).hexdigest(),'counts_this_batch':stats},indent=2))
print(json.dumps(stats,indent=2));print('Exact exported terms checked:',sum(e['research_record']['integer_verification']['exported_terms_checked'] for e in records))
