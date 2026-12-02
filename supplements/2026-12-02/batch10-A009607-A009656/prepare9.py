from pathlib import Path
import json
R=Path(__file__).parent;notes=json.load(open(R/'notes.json'));cand=json.load(open(R/'candidates.json'));pending=json.load(open(R/'pending.json'))
for n in range(9557,9657):
 ls=(R/'sources'/f'A{n:06}.seq').read_text().splitlines();f=lambda k:[l[11:] for l in ls if l[:2]=='%'+k];name=' '.join(f('N'));off=f('O')[0];initial=','.join(f('S')).split(',')[:4]
 notes[str(n)]=f'{name} Actual offset {off}, first terms {initial}; formulas, reference trails and exact odd/even/fourth-power EGF extraction conventions inspected. '
 if n==9561:notes[str(n)]+='Index is relative to A006987, whose defining order/ties are absent here and not retrieved in this bounded pass. PENDING dependent definition, not screened; next pin A006987 and determine ranking/multiplicity convention.';pending.append(n)
 elif n==9589:notes[str(n)]+='Implication alone does not specify minimal choice, initial condition or domains of p,q. PENDING exact least-denominator recurrence; next locate construction underlying listed1,2,3,5 before coefficient-index analysis.';pending.append(n)
 elif n==9560:notes[str(n)]+='Prime-sum divisibility is an exact membership predicate (empty prime sum at k1 gives0). Accession enumerates qualifying integers, not polynomial prime sum. Next exact counting/Dirichlet identity and selected inverse preserving first1; no full-index continuation in bounded arithmetic triage.'
 elif n==9571:notes[str(n)]+='Finite Farey gaps define an integer minimization over reduced fractions; changing coprimality constraints block routine finite-spectrum/Gamma reduction in this pass. Next characterize denominator m via all adjacent Farey gaps and a proven minimization formula, then test an analytic mechanism. Bounded unresolved, no exclusion.'
 else:notes[str(n)]+='Bounded composition-EGF triage checks rational log simplification, reciprocal-Gamma, finite spectra and factorial-decaying Laurent modes. tan/tanh nested poles and variable exponents need additional kernel/domain control. Next derive a normally convergent signed coefficient kernel with fixed branches, preserving actualorigin and each derivative compression. Finite recurrences, asymptotics and generating-variable continuation are not coefficient-index proof. Literature, selection and independent enumeration unassessed.'
verified=[9557,9564,9572,9573,9574,9578,9586,9590,9593,9619,9621,9622,9626,9628,9632,9641]
for n in verified:notes[str(n)]+=' Verified by parameterized shared proof in extra.py/shared-proofs.md: displayed formula has domain containing i and every actual integer; all-index identity follows from exact EGF factorization or defining floor product, with initial terms preserved. Fixed spectral bases nonzero; no finite interpolation or sample-only argument.'
notes['9564']+=' Required extraction is derivative4n+2 of sin(x^2)/2; coefficient (-1)^n/(2*(2n+1)!) gives exact Gamma quotient, actuala0=1.'
notes['9586']+=' Odd modes I_|k|(1)*(-i)^k of sinh(sin u), u=log(1+x); alpha=ik nonzero in B(alpha,z). Actuala0=0 cancels.'
notes['9593']+=' sinh(sinx*cosx)=sinh(sin(2x)/2), odd Fourier modes I_|k|(1/2)*(-i)^k, derivative2n+1, no zero base.'
notes['9641']+=' For n=7q+r,0<=r<7, product is q^(7-r)*(q+1)^r. Finite Fourier residue selectors extend each polynomial, including initial zeros n0..6. Floors never applied to complex z.'
for n,clue in {9591:'sinx*sinh(sinx) Fourier zero coefficient I1(1) is nonzero; even derivative tail omitting it fails actuala0=0.',9598:'sinh(sinhx)*exp x has odd J modes shifted k+1, zero at k=-1 with weight -J1(1); tail origin mismatch.',9599:'sinh((exp(2x)-1)/2) has signed Poisson zero-frequency weight -sinh(1/2), so tail fails origin0.',9623:'sinhx*exp(sinhx) is parameter derivative exp(a*sinhx) at a1; Laurent zero mode J0 prime(1)=-J1(1), so omitted-mode tail misses origin0.'}.items():notes[str(n)]+=' Candidate clue: '+clue+' Holomorphic normalization/selection deferred, no Fi.';cand.append(n)
notes['9570']+=' Source PARI program uses sin(log(1+tanhx)) instead of sinh; at n3 sin gives -1 while requiredsinh gives1. Reject that program; Mathematica and definition agree.'
notes['9600']+=' Printed title sin(tanx)*x/2 is inconsistent with actuala0=1: its x2 derivative/2 is1 but next compressed x6 derivative is not56. Defining %F and full program agree on derivative4n+2 of sinh(sinhx*sinx)/2. Use that explicit coefficient identity as scope; no complex-index formula claimed.'
notes['9601']+=' PARI uses sinh(tanh(log(1+x))) whereas title/Mathematica use sinh(tan(log(1+x))); n3 differs1vs5. Reject secondary program, keep explicit tan definition.'
notes['9635']+=' Printed formula has an unmatched exponent parenthesis; Maxima program places inner Stirling sum outside power as expected from composita. No use of malformed line as continuation proof.'
for f,v in [('notes.json',notes),('candidates.json',cand),('pending.json',pending)]:(R/f).write_text(json.dumps(v,indent=2))
with (R/'extra.py').open('a') as f:f.write("""
add(9557,'sum_{j=1,2} A_j*(T(i,lambda_j,z)-T(-i,lambda_j,z))/(2*i)','Entire; T(c,l,z)=exp(z*Log(l)+c/l)*Gamma(z+1,c/l); lambda1=(-1+i)/2,A1=(1-i)/2, conjugates second; principal paths/logs avoid0.','rational-exponential')
add(9564,'exp(i*pi*z)*Gamma(4*z+3)/(2*Gamma(2*z+2))','Holomorphic Re z>-3/4; exp(i*pi*z) fixes upper log(-1), no other branches.','gamma')
add(9572,'(C(z)+z*C(z-1)-(K(i,z)+K(-i,z))/2)/2','Entire; C(z)=cos(pi*z/2); K(c,z)=exp(i*pi*z-c)*Gamma(z+1,-c), principal paths ±i.','rational-exponential')
add(9573,'(C(z)+z*C(z-1)-H(z))/2','Entire; C(z)=(1+exp(i*pi*z))/2; H(z)=exp(i*pi*z)*(exp(1)*Gamma(z+1,1)+exp(-1)*Gamma(z+1,-1))/2, upper path at -1.','rational-exponential')
add(9574,'(1+z-exp(i*pi*z-1)*Gamma(z+1,-1))/2','Entire; fixed upper path at -1 avoids0.','rational-exponential')
add(9578,'exp(i*pi*z)*(1-z-exp(1)*Gamma(z+1,1))/2','Entire; positive argument1, fixed log(-1)=i*pi.','rational-exponential')
add(9586,'sum_{k odd in Z} I_|k|(1)*(-i)^k*B(k*i,z)','Entire; B(alpha,z)=Gamma(alpha+1)/Gamma(alpha+1-z), nonzero odd k.','odd-laurent')
add(9590,'sum_{k odd in Z} I_|k|(1)*(-i)^k*exp(z*Log(1+k*i))','Entire; principal logs of nonzero bases.','odd-laurent')
add(9593,'sum_{k odd in Z} I_|k|(1/2)*(-i)^k*exp((2*z+1)*Log(2*k*i))','Entire; principal logs of nonzero odd imaginary bases.','odd-laurent')
add(9619,'sum_{r in Z} (J_(2|r|)(1)/2)*(exp((2*z+1)*Log(1+2*r*i))-exp((2*z+1)*Log(-1+2*r*i)))','Entire; principal logs of nonzero bases.','odd-laurent')
add(9621,'(E(z)+z*E(z-1)+V(z))/2','Entire; E(z)=(1-exp(i*pi*z))/2; V(z)=(K(1,z)-K(-1,z))/2, K(c,z)=exp(i*pi*z-c)*Gamma(z+1,-c), upper path at -1.','rational-exponential')
add(9622,'sum_{k in Z} (I_|k|(1)*(-i)^k/2)*(exp(z*Log(1+k*i))-exp(z*Log(-1+k*i)))','Entire; principal logs, nonzero bases.','odd-laurent')
add(9626,'sum_{k odd in Z} (J_k(1)/(2*i))*(exp(2*z*Log(1+k*i))-exp(2*z*Log(-1+k*i)))','Entire; principal logs, signed J_k.','odd-laurent')
add(9628,'exp(i*pi*z)*(exp(-1)*Gamma(z+1,-1)-exp(1)*Gamma(z+1,1))/2','Entire; fixed upper path at -1 and positive path at1.','rational-exponential')
add(9632,'sum_{j=1,2} A_j*(T(1,lambda_j,z)-T(-1,lambda_j,z))/2','Entire; T(c,l,z)=exp(z*Log(l)+c/l)*Gamma(z+1,c/l); lambda1=(-1+i)/2,A1=(1-i)/2, conjugates second; principal paths/logs avoid0.','rational-exponential')
add(9641,'sum_{r=0..6} delta_r(z)*((z-r)/7)^(7-r)*((z-r)/7+1)^r','Entire; delta_r(z)=(1/7)*sum_{k=0..6} exp(2*pi*i*k*(z-r)/7); integer polynomial powers, no branch.','residue-polynomial')
""")
with (R/'shared-proofs.md').open('a') as f:f.write('''
## rational-exponential
Define T(c,l,z)=exp(z*Log(l)+c/l)*Gamma(z+1,c/l) for nonzero c,l and fixed branch paths at c/l avoiding0. Integer recurrence proves T(c,l,n)=n!*l^n*sum_(j<=n)(c/l)^j/j!, the nth derivative of exp(cx)/(1-l*x). Entire in z. K(c,z)=T(c,-1,z). A009557 and A009632 use exact partial fractions of 2(1+x)/(x^2+2x+2) already proved, combined with sinx or sinhx (difference at c=±i divided2i or c=±1 divided2). All endpoints c/l nonzero. For A009572/73/74/78 use sinh(log(1+x))=((1+x)-(1+x)^-1)/2 and the cos,cosh,exp±x finite-spectrum derivatives recorded. For A009621 use cosh(log(1+x)) plus sign and sinh derivatives E(n)=(1-(-1)^n)/2. For A009628 use K(1,z)-K(-1,z) divided2, exactly sinhx/(1+x). These formulas retain n0 and every initial derivative, with no finite patch.

A009564: sin(x^2)/2=sum_(n>=0)(-1)^n*x^(4n+2)/(2*(2n+1)!). Multiplying by(4n+2)! gives the recorded Gamma quotient at all n>=0, a0=1. Holomorphic Re z>-3/4 by Gamma pole locations.

Additional odd-Laurent cases: sinh(a*sin u) is the odd-k part sum_(odd k) I_|k|(a)*(-i)^k exp(iku). This proves A009586 after u=log(1+x) and B(ik,z), A009590 after multiplying expx, and A009593 with a1/2,u2x and derivative2z+1. A009619 uses sinhx*cos(sinx), A009622 uses sinhx*exp(sinx), A009626 uses sinhx*sin(sinx); the exact shifts/differences and compression are in records. Factorial normal convergence, nonzero bases and origin extraction are as in odd-laurent.

## residue-polynomial
For n=7q+r, 0<=r<=6, among floor((n+j)/7), j0..6, exactly7-r equalq and r equalq+1. Hence product q^(7-r)(q+1)^r at every n>=0. Fourier delta_r selects each residue exactly at integer n, so the displayed sum is entire and agrees at all indices, including seven initial zeros. Only constant residue endpoints use floors; no floor of complex argument is used.
''')
p=R/'review.py';s=p.read_text().replace("for f in ['CORRECTIONS.json'","for f in ['prepare9.py','CORRECTIONS.json'");p.write_text(s)
