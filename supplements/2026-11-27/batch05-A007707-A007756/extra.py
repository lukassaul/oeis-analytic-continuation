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
