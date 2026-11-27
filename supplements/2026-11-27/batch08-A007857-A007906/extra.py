z,x=s.symbols('z x')
add(7518,'z*(z+2)*(2*z-1)/8-3*(1-exp(i*pi*z))/16','Entire; fixed upper negative phase. Actualoffset1.','parity-cubic')
add(7526,'Integral(t=0..infinity,(exp(z*log(1+t))-1)*exp(-t)dt)','Entire; real log(1+t), supportbase>=1.','shifted-exponential')
add(7531,'z*(z-1)*(z-2)','Entire polynomial.','polynomial')
add(7533,'25*z^2+14*z+2','Entire polynomial.','polynomial')
add(7555,'Sum(k>=0,(k+1)*q^k/A^2*exp(z*log(sqrt2*(k+1)-1))); A=(1+sqrt2)/2,q=(sqrt2-1)^2','Entire; positive real bases >=sqrt2-1; real logarithms.','geometric-moments')
add(7556,'Gamma(8*z+1)/(Gamma(z+1)*Gamma(7*z+2))','Holomorphic Re z>-1/8; no variable powers.','fuss-catalan')
for a in [7518,7526,7531,7533,7556]:
 if not lo<=a<=hi:continue
 raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
 for n in range(st,st+len(vs)):
  v=n*(n+2)*(2*n-1)//8 if a==7518 else sum(s.binomial(n,k)*s.factorial(k) for k in range(1,n+1)) if a==7526 else n*(n-1)*(n-2) if a==7531 else 25*n*n+14*n+2 if a==7533 else s.binomial(8*n,n)/(7*n+1)
  out.append(v)
 assert out==vs,(a,out,vs);checks[a]=len(vs)
B='B(w)=(exp(w*log(phi))-exp(w*(log(-psi)+i*pi)))/sqrt5, phi=(1+sqrt5)/2, psi=(1-sqrt5)/2'
add(7559,'exp(z*log3)*Gamma(z+1/3)/Gamma(1/3)','Holomorphic Re z>-1/3; real log3.','gamma-product')
add(7566,'2*Integral(t=0..infinity,exp(-t)*exp(z*log(1+2*t))dt)-2*z-1','Entire; positivebase>=1, real log.','affine-exponential')
add(7570,'B(B(z)); '+B,'Entire; samefixeduppernegativeBinetlog inbothcompositions.','binet')
add(7572,'(7*exp(z*log4)+18*exp(i*pi*z))/5','Entire; real log4, fixeduppernegativephase.','finite-powers')
add(7574,'Sum(r:Q(r)=0,Sum(j=1..m_r,c_rj*binom(z+j-1,j-1)*exp(-z*Log(r)))); Q=(x-1)^2*(x²+x-1)^2,N=-x*(-1+x+x²-x³-x4+2*x5), P=N+2Q; P/Q=Sum c_rj/(1-x/r)^j','Entire; fixedprincipalLogroots; m_r=2; actualn>=1, quotientconstantignoredonlyatauxiliary0.','repeated-rational')
for a,f in [(7581,'(exp(z*log2)+1)*(exp(z*log2)+2)/6'),(7582,'exp((z-1)*log2)*(1+exp(z*log2))'),(7583,'(2*exp(z*log4)+1)/3')]:add(a,f,'Entire; realpositivebaselogs.','finite-powers')
for a,f in [(7584,'z*(z+1)*(7*z-4)/6'),(7585,'z*(z+1)*(8*z-5)/6'),(7586,'z*(z+1)*(3*z-2)/2'),(7587,'z*(z+1)*(10*z-7)/6'),(7588,'z*(2*z²-1)'),(7590,'(2*z²+exp(i*pi*z)-1)/4')]:add(a,f,'Entire polynomial orfixedparityFourier; actuala0=0.','figurate')
add(7595,'(C(z)+(1-exp(i*pi*z))*C((z-1)/2)/2)/2; C(w)=exp(w*log4)*Gamma(w+1/2)/(sqrt(pi)*Gamma(w+2))','Holomorphic C minus nonpositive realaxis; containsi/allactualn>=1, real log4.','catalan-parity')
add(7598,'B(z)^2; '+B,'Entire; fixeduppernegativeBinetlog.','binet')
if lo<=7559<=hi:
 for a in [7559,7566,7570,7572,7581,7582,7583,7584,7585,7586,7587,7588,7590,7595,7598]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   v=s.prod(3*k+1 for k in range(n)) if a==7559 else 2*sum(s.binomial(n,k)*2**k*s.factorial(k) for k in range(n+1))-2*n-1 if a==7566 else s.fibonacci(s.fibonacci(n)) if a==7570 else s.Rational(7*4**n+18*(-1)**n,5) if a==7572 else s.Rational((2**n+1)*(2**n+2),6) if a==7581 else s.Rational(2)**(n-1)*(1+2**n) if a==7582 else s.Rational(2*4**n+1,3) if a==7583 else s.Rational(n*(n+1)*((a-7577)*n-(a-7580)),6) if a in [7584,7585,7586,7587] else n*(2*n*n-1) if a==7588 else n*n//2 if a==7590 else (s.catalan(n)+(s.catalan((n-1)//2) if n%2 else 0))/2 if a==7595 else s.fibonacci(n)**2
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=5
add(7611,'Gamma(z+1)+exp(z*log2)','Holomorphic Re z>-1; real log2.','gamma-plus')
add(7612,'Sum(r=0..5,I_r(z-1)*(27*(z-1-r)/6+c_r)); c=[1,2,4,8,16,23]; I_r(w)=Sum(j=0..5,exp(2*pi*i*j*(w-r)/6))/6','Entire affineFourier; actualoffset1.','digital-cycle')
add(7613,'(exp(z*log8)+2*exp(i*pi*z))/3','Entire; real log8, uppernegativephase.','finite-powers')
if lo<=7611<=hi:
 for a in [7611,7612,7613]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
  for n in range(st,st+len(vs)):
   v=s.factorial(n)+2**n if a==7611 else 27*((n-1)//6)+[1,2,4,8,16,23][(n-1)%6] if a==7612 else s.Rational(8**n+2*(-1)**n,3)
   out.append(v)
  assert out==vs;checks[a]=6
for a,m in [(7661,3),(7662,4)]:add(a,f'Gamma(z/{m}+1)*exp(z*log({m})/{m})*Sum(r=0..{m-1},d_r*I_r(z)); d0=1,d_r={m}^(1-r/{m})/Gamma(r/{m})forr>0,I_r=Sum(j=0..{m-1},exp(2*pi*i*j*(z-r)/{m}))/{m}',f'Holomorphic Re z>-{m}; real log{m}, fixedFourier.','multifactorial')
add(7667,'3*(5-2*sqrt6)/8*exp(4*z*log(sqrt3+sqrt2))+3*(5+2*sqrt6)/8*exp(4*z*log(sqrt3-sqrt2))+5/4','Entire; bothbasespositive,reallogs. Actualoffset1.','pell-powers')
add(7679,'exp((z-1)*log2)+cos(pi*z/2)','Entire; real log2.','finite-powers')
for a,r in [(7680,1),(7681,2)]:add(a,f'(2*z+1)^{r}*Gamma(z+1)','Holomorphic Re z>-1; no powersbranch.','gamma-polynomial')
add(7685,'exp(z*(z+1)*log2-z*log(pi)/2)*BarnesG(z+3/2)/(BarnesG(3/2)*BarnesG(z+2))','Holomorphic Re z>-2; real log2,logpi; BarnesGdenominatorzerosonlynonpositiveintegerarguments.','barnes-product')
add(7689,'exp(z*log2)+exp(z*log3)','Entire; real logs.','finite-powers')
add(7696,'exp(z*log4)*Gamma(z+1/4)/Gamma(1/4)','Holomorphic Re z>-1/4; real log4.','gamma-product-four')
add(7698,'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); Q=1-22x+3x²-18x³+11x4,N=-x*(x-2)*(5x²+2x+5),P=N+5Q/11','Entire; fixedprincipalLognonzeroroots; actualoffset1.','rational-four')
if lo<=7661<=hi:
 Q=1-22*x+3*x*x-18*x**3+11*x**4;assert s.gcd(Q,s.diff(Q,x))==1
 for a in [7661,7662,7667,7679,7680,7681,7685,7689,7696,7698]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   if a in [7661,7662]:v=s.prod(range(n,0,-(3 if a==7661 else 4)))
   elif a==7667:v=s.simplify(3*(5-2*s.sqrt(6))/8*(s.sqrt(3)+s.sqrt(2))**(4*n)+3*(5+2*s.sqrt(6))/8*(s.sqrt(3)-s.sqrt(2))**(4*n)+s.Rational(5,4))
   elif a==7679:v=s.Integer(2)**(n-1)+s.cos(s.pi*n/2)
   elif a in [7680,7681]:v=(2*n+1)**(a-7679)*s.factorial(n)
   elif a==7685:v=s.prod(s.binomial(2*k,k) for k in range(1,n+1))
   elif a==7689:v=2**n+3**n
   elif a==7696:v=s.prod(4*k+1 for k in range(n))
   else:
    vv=[0,10,219,4796,105030]
    for j in range(5,n+1):vv.append(22*vv[-1]-3*vv[-2]+18*vv[-3]-11*vv[-4])
    v=vv[n]
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=5
add(7715,'z*(z+1)*(5*z²+z+6)/24','Entire polynomial; actualoffset1.','quartic-trees')
add(7724,'Gamma(3*z+1)/(Gamma(z)*Gamma(z+1)*Gamma(z+2)*z*(2*z-1)*(2*z+1))','Holomorphic C minus realray(-infinity,1/2]; includesi/allactualn>=2.','factorial-quotients')
add(7742,'z*(4*z+1)','Entire polynomial.','quartic-trees')
add(7744,'Gamma(2*z+4)/(6*Gamma(z+1)^2)','Holomorphic Re z>-2.','factorial-quotients')
add(7746,'4*Gamma(2*z+1)*(z^4+20*z³+107*z²-107*z+15)/(3*Gamma(z-3)*Gamma(z+7))','Holomorphic Re z>-1/2; actualoffset4.','factorial-quotients')
for a,polynum,polyden in [(7750,'x*(1+6*x+x²)','(1-x)*(1-16*x²+x4)'),(7751,'x*(7+x)','(1-x)*(1-16*x+x²)'),(7752,'x*(1+7*x)','(1-x)*(1-16*x+x²)')]:add(a,f'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); P={polynum},Q={polyden}','Entire; fixedprincipalLogofnonzero simplepoles.','pell-rational')
if lo<=7715<=hi:
 for Q in [(1-x)*(1-16*x*x+x**4),(1-x)*(1-16*x+x*x)]:assert s.gcd(Q,s.diff(Q,x))==1
 for a in [7715,7724,7742,7744,7746,7750,7751,7752]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   if a==7715:v=s.Rational(n*(n+1)*(5*n*n+n+6),24)
   elif a==7724:v=s.factorial(3*n)/(s.factorial(n-1)*s.factorial(n)*s.factorial(n+1)*n*(2*n-1)*(2*n+1))
   elif a==7742:v=n*(4*n+1)
   elif a==7744:v=s.binomial(2*n+3,n)*s.binomial(n+3,3)
   elif a==7746:v=4*s.factorial(2*n)*(n**4+20*n**3+107*n*n-107*n+15)/(3*s.factorial(n-4)*s.factorial(n+6))
   else:
    PP,QQ={7750:(x*(1+6*x+x*x),(1-x)*(1-16*x*x+x**4)),7751:(x*(7+x),(1-x)*(1-16*x+x*x)),7752:(x*(1+7*x),(1-x)*(1-16*x+x*x))}[a];vv=[]
    for k in range(n+1):vv.append(PP.expand().coeff(x,k)-sum(QQ.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))
    v=vv[n]
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=5
add(7758,'z^2*exp(z*log2)','Entire; real log2.','power-poly')
add(7775,'Sum(r=0..7,I_r(z-1)*(30*(z-1-r)/8+c_r)); c=[1,7,11,13,17,19,23,29],I_r(w)=Sum(j=0..7,exp(2*pi*i*j*(w-r)/8))/8','Entire affineFourier; actualoffset1.','rough-residues')
add(7798,'(exp(z*log5)-2*exp(z*log3)+1)/4','Entire; realpositivebase logs.','power-poly')
add(7805,'B(6*z+3)/2; B(w)=(exp(w*log(phi))-exp(w*(log(-psi)+i*pi)))/sqrt5,phi=(1+sqrt5)/2,psi=(1-sqrt5)/2','Entire; fixeduppernegativeBinetlog.','binet-affine')
# Exact recurrence family -> rational polynomial construction, all coefficients retained.
rec=[30,-383,2772,-12378,33254,-40395,-44448,239776,-274256,-180404,678758,-301650,-542266,492472,184306,-225284,-102314,25534,97396,10392,-40292,-13218,5328,5376,1822,319,24]
initial=[1,16,125,976,8512,79384,752061,7110272,67005561,630588698,5933085772,55827318685,525343024814,4943673540576,46521924780255,437788749723725,4119750109152730,38768318191017931,364823700357765771,3433121323699285343,32306898830469680384,304019468350280601960,2860931888452842047170,26922391858409506569346,253349332040459400463497,2384107785665647075602841,22435306570786253414376286]
Q27=1-sum(c*x**(j+1) for j,c in enumerate(rec));N27=s.expand(Q27*sum(v*x**(j+1) for j,v in enumerate(initial)));N27=sum(N27.coeff(x,k)*x**k for k in range(28));P27=s.rem(N27,Q27,x)
Q12=(x**6+2*x**5-9*x**4-5*x**3+15*x*x-8*x+1)*(x**6+2*x**5-7*x**4-3*x**3+7*x*x-4*x+1);P12=x*(x**10-15*x**8+6*x**7+50*x**6-26*x**5-39*x**4+36*x**3-4*x*x-4*x+1)
QA=(x-1)**2*(x**3+x*x+x-1);NA=-x*(x**4-x+1);PA=s.rem(NA,QA,x)
for a,polynum,polyden in [(7786,P12,Q12),(7787,P27,Q27),(7800,PA,QA)]:
 add(a,f'Sum(r:Q(r)=0,Sum(j=1..multiplicity(r),c_rj*binom(z+j-1,j-1)*exp(-z*Log(r)))); P={str(s.expand(polynum))}, Q={str(s.expand(polyden))}; P/Q=Sum c_rj/(1-x/r)^j','Entire; fixedprincipalLognonzeropoles, polynomialbinomials; actualoffset1.','strip-rational')
if lo<=7758<=hi:
 for a,polynum,polyden in [(7786,P12,Q12),(7787,P27,Q27),(7800,PA,QA)]:
  assert polyden.subs(x,0)!=0
  raw=(R/'sources'/f'A{a:06}.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8];vv=[]
  for k in range(9):vv.append(s.cancel((polynum.expand().coeff(x,k)-sum(polyden.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))/polyden.subs(x,0)))
  assert vv[1:9]==vs,(a,vv,vs);checks[a]=8
 for a in [7758,7775,7798,7805]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):out.append(n*n*2**n if a==7758 else 30*((n-1)//8)+[1,7,11,13,17,19,23,29][(n-1)%8] if a==7775 else s.Rational(5**n-2*3**n+1,4) if a==7798 else s.fibonacci(6*n+3)/2)
  assert out==vs;checks[a]=5
add(7808,'Integral(t=0..infinity,t*exp(-t)*exp(z*log(1+t))dt)-2*z*Gamma(z+1)','Holomorphic Re z>-1; real positivebaselogs.','gamma-two-moment')
add(7816,'(z+3)*(z+2)*Gamma(4*z+2)/(2*Gamma(3*z+4))','Holomorphic Re z>-1/2; actualoffset1.','sphere-gamma')
poly=29*z**3-77*z*z+106*z-88
add(7817,'exp((z-1)*log4)-2*(29*z³-77*z²+106*z-88)*Gamma(2*z-4)/(Gamma(z)*Gamma(z-3)*(z-3)*(z+1)*(z+2))','Holomorphic C minus realray(-infinity,3]; real log4; actualn>=5.','band-gamma')
QB=(1-x)*(1-x-x*x)*(1-2*x*x)*(1-x*x-x**3);PB=2*x**5*(3-2*x-3*x*x)
add(7829,f'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); P={str(s.expand(PB))},Q={str(s.expand(QB))}','Entire; fixedprincipalLognonzeropoles.','walk-rational')
add(7830,'exp(z*Log(z+3))','Holomorphic C minus realray(-infinity,-3]; principalLog; includes0andi.','shifted-power')
add(7836,'Integral(t in R,((t+i)^z+(t-i)^z-t^z)*exp(pi*t/4)*sech(pi*t/2)/(2*sqrt2)dt)','Holomorphic Re z>-1; principalLogonshiftbases; upperLognegative realt, zero pointmeasure0.','tilted-sech')
add(7851,'(z+3)*exp(z*log4)*Gamma(z+1/2)/(2*sqrt(pi)*Gamma(z+2))-1','Holomorphic Re z>-1/2; real log4; actualoffset1.','weyl-catalan')
if lo<=7808<=hi:
 assert s.gcd(QB,s.diff(QB,x))==1
 for a in [7808,7816,7817,7829,7830,7851]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   if a==7808:v=sum(s.binomial(n,k)*s.factorial(k+1) for k in range(n+1))-2*n*s.factorial(n)
   elif a==7816:v=s.binomial(n+3,2)*s.factorial(4*n+1)/s.factorial(3*n+3)
   elif a==7817:v=4**(n-1)-2*(29*n**3-77*n*n+106*n-88)*s.binomial(2*n-5,n-1)/((n-3)*(n+1)*(n+2))
   elif a==7829:
    vv=[]
    for k in range(n+1):vv.append(PB.expand().coeff(x,k)-sum(QB.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))
    v=vv[n]
   elif a==7830:v=(n+3)**n
   else:v=(n+3)*s.catalan(n)/2-1
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=5
add(7857,'2*Gamma(3*z-2)/(Gamma(z+1)*Gamma(2*z-1))-Gamma(2*z-1)/(Gamma(z)*Gamma(z+1))','Holomorphic C minus realray(-infinity,2/3]; includesi andactualn>=1.','plane-gamma')
add(7868,'(Gamma(z+1)+Integral(t in R,exp(z*Log(1+t))*exp(-t²/2)/sqrt(2*pi)dt))/2','Holomorphic Re z>-1; fixeduppernegativeLog, zero null set.','involution-normal')
add(7877,'1-cos(pi*z/2)','Entire.','clock-fourier')
words={7879:[v for h in range(1,13) for v in [1,h]],7883:[v for h in range(1,13) for v in [4,8,12,16+h]],7884:[v for h in range(1,13) for v in [1,2,3,h]]}
fibs=[0,1]
for k in range(24):fibs.append((fibs[-1]+fibs[-2])%9)
assert fibs[24:26]==[0,1];words[7887]=fibs[:24]
for a,word in words.items():
 shift=1 if a==7883 else 0
 add(a,f'Sum(r=0..{len(word)-1},d_r*Sum(j=0..{len(word)-1},exp(2*pi*i*j*(z-{shift}-r)/{len(word)}))/{len(word)}); d={word}','Entire finite Fourier; actualoffset'+str(shift)+'.','clock-fourier')
for a,m in [(7891,3),(7892,4),(7893,5)]:add(a,f'Sum(r=0..{m-1},((z+{m-1}*r)/{m})²*Sum(j=0..{m-1},exp(2*pi*i*j*(z-r)/{m}))/{m})','Entire polynomial Fourier; actualoffset1.','kutz-fourier')
add(7904,'(10*z³+15*z²+26*z+12)/12-(1-cos(pi*z))/8','Entire cubic parity polynomial.','diamond-parity')
if lo<=7857<=hi:
 for a in [7857,7868,7877,7879,7883,7884,7887,7891,7892,7893,7904]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   if a==7857:v=2*s.binomial(3*(n-1),n-1)/n-s.catalan(n-1)
   elif a==7868:v=(s.factorial(n)+sum(s.factorial(n)/(2**k*s.factorial(k)*s.factorial(n-2*k)) for k in range(n//2+1)))/2
   elif a==7877:v=1-s.cos(s.pi*n/2)
   elif a in words:v=words[a][(n-(1 if a==7883 else 0))%len(words[a])]
   elif a in [7891,7892,7893]:m=a-7888;v=(n-(m-1)*(n//m))**2
   else:v=s.Rational(10*n**3+15*n*n+26*n+12,12)-s.Rational(1-(-1)**n,8)
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=5
