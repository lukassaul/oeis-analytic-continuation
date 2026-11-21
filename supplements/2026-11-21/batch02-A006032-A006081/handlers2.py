# Reusable fixed-coefficient recurrence, hypergeometric, and factorial-tail handlers.
if lo>=6032:
 candidates={6063,6071,6078,6079,6080}&set(S);failed=set()
 add(6040,'Gamma(z+1)^2*(BesselI(0,2)-Sum(k=0..infinity,1/Gamma(z+2+k)^2))','reciprocal-Gamma tail','Holomorphic Re(z)>-1; meromorphic extension outside that half-plane not audited, no branches.','gamma-tail')
 add(6043,'(z+1)*(z+2)*exp(z*log(3))','rational exponential polynomial','Entire; log3 real.','elementary-exp')
 add(6044,'exp((z-4)*log(4))*(z-1)*(z-2)*(z-3)','exponential polynomial','Entire; log4 real.','elementary-exp')
 for k,A,B,a1,a2 in [(6051,194,-24,1,169),(6060,194,60,1,253),(6061,98,24,1,121),(6062,34,4,1,37)]:
  if k not in S:continue
  rt=s.sqrt(A*A-4);rp=(A+rt)/2;rm=(A-rt)/2;c=s.Rational(B,2-A);u=a1-c;v=a2-c;C=s.simplify((v-rm*u)/(rp-rm));E=s.simplify((rp*u-v)/(rp-rm))
  add(k,f'{c}+({C})*exp((z-1)*log({rp}))+({E})*exp((z-1)*log({rm}))','inhomogeneous Binet','Entire; both positive reciprocal roots use real logarithms.','recurrence')
  vals=[a1,a2]
  while len(vals)<5:vals.append(A*vals[-1]-vals[-2]+B)
  assert vals==S[k]['terms'][:5];checks[k]=5
 for k,A,B in [(6053,1,2),(6054,2,1)]:
  if k not in S:continue
  r=s.symbols('r');poly=r**3-A*r*r-B*r+1
  assert s.gcd(poly,s.diff(poly,r))==1 and poly.subs(r,0)!=0
  add(k,f'Sum(r: r^3-{A}*r^2-{B}*r+1=0, exp(z*Log(r))/(3*r^2-{2*A}*r-{B}))','proper rational spectral','Entire; each root fixed, Log(r) principal argument in (-pi,pi], negative real roots use +i*pi.','cubic-spectral')
 add(6077,'exp(z*log(3))*hypergeom([-z/3,(1-z)/3,(2-z)/3],[1,1],1)','terminating hypergeometric','Holomorphic Re(z)>-1 by parametric excess1+z; log3 real; argument1 approached by convergent defining series.','hypergeometric')
 # Diagnostic finite factorial sums, not proof of the Gamma tail.
 if 6040 in S:
  import math
  for j,v in enumerate(S[6040]['terms'][:5]):assert sum((math.factorial(j)//math.factorial(j-h))**2 for h in range(j+1))==v
  checks[6040]=5
 for k,f in [(6043,lambda j:(j+1)*(j+2)*3**j),(6044,lambda j:4**(j-4)*(j-1)*(j-2)*(j-3))]:
  if k in S:
   for j,v in enumerate(S[k]['terms'][:5]):assert f(S[k]['start']+j)==v
   checks[k]=5
 verification_seconds=time.time()-t0
