add(7004,'Gamma(3*z+1)/(Gamma(z+1)^2*Gamma(z+2))','Holomorphic Re z>-1/3; no variable-power branch.','gamma-factorial')
add(7019,'Gamma(2*z+2)*exp(-z*log(2))','Holomorphic Re z>-1; real log2 fixed.','gamma-factorial')
z=s.symbols('z');x=s.symbols('x')
e9=z**4+6*z**3+12*z**2+8*z;o9=e9+2*z+3
e10=z**8+16*z**7+106*z**6+376*z**5+784*z**4+1024*z**3+864*z**2+384*z;o10=e10+30*z**2+120*z+135
for n,E,O,d in [(7009,e9,o9,32),(7010,e10,o10,3840)]:
 add(n,f'((1+exp(i*pi*z))*({E})+(1-exp(i*pi*z))*({O}))/{2*d}','Entire; exp(i*pi*z) fixes upper negative logarithm.','parity-polynomial')
 if lo<=n<=hi:
  def gf(poly,u):
   q=1/(1-u);terms=[q]
   for k in range(s.degree(poly,z)):q=s.cancel(u*s.diff(q,u));terms.append(q)
   return sum(poly.expand().coeff(z,k)*terms[k] for k in range(len(terms)))
  u=s.symbols('u');g=(gf((E+O)/(2*d),u).subs(u,x)+gf((E-O)/(2*d),u).subs(u,-x));target=x*(1+x+x*x)/((1-x)**5*(1+x)**2) if n==7009 else x*(1+6*x+21*x*x+28*x**3+21*x**4+6*x**5+x**6)/((1+x)**3*(1-x)**9);assert s.cancel(g-target)==0
  raw=(R/'sources'/f'A{n:06}.seq').read_text();vals=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];assert [int((E if k%2==0 else O).subs(z,k)/d) for k in range(1,7)]==vals;checks[n]=6
add(7039,'exp(z*log(phi))+exp(z*(log(abs(psi))+i*pi))+2*cos(pi*z/3); phi=(1+sqrt5)/2, psi=(1-sqrt5)/2','Entire; positive logphi, upper negative logpsi; actualn>=1.','rational-spectral')
add(7043,'Integral(t=0..4, exp(z*L(t²-3*t+1))*sqrt(t*(4-t))/t dt)/(2*pi); L(u)=log(u) foru>0, log(abs(u))+i*pi foru<0','Holomorphic Re z>-1; two simple interior zeros, endpoint density integrable.','signed-moment')
add(7047,'Sum(k>=1, exp(z*log(k+1))/2^k)','Entire by compact normal convergence; real logs.','geometric-moment')
add(7051,'(exp(z*log(3))+1)/2','Entire; real log3.','rational-spectral')
add(7052,'(1/2+1/(2*sqrt2))*exp(z*log(2+sqrt2))+(1/2-1/(2*sqrt2))*exp(z*log(2-sqrt2))','Entire; both bases positive, real logs.','rational-spectral')
add(7054,'6*exp(z*log4)*Gamma(z+1/2)/(sqrt(pi)*Gamma(z+3))','Holomorphic Re z>-1/2; real log4.','gamma-factorial')
add(7060,'Integral(t=0..infinity,exp(z*L(t*(t-2)))*exp(-t)dt); L(u)=log(u) ifu>0, log(abs(u))+i*pi ifu<0','Holomorphic Re z>-1; upper negative log; endpoint0/interior2 simple zeros.','signed-moment')
add(7070,'((2+sqrt2)*exp(z*log(2+sqrt2))-(2-sqrt2)*exp(z*log(2-sqrt2)))/(2*sqrt2)','Entire; real positive base logs.','rational-spectral')
add(7068,'Sum(r:Q(r)=0,-R(r)/(r*Qprime(r))*exp(-z*Log(r))); P=-x*(1+x)*(2*x²-2*x-1), Q=1-4*x²+2*x^4, R=rem(P,Q)','Entire; fixed principal logarithms of nonzero simple roots. Actualoffset1 ignoresconstant polynomial quotient only.','rational-spectral')
if lo<=7039<=hi:
 x,t=s.symbols('x t');rat={7039:2*x*(1+x)*(1-2*x+2*x*x)/((1-x+x*x)*(1-x-x*x)),7051:(1-2*x)/((1-x)*(1-3*x)),7052:(1-x)/(1-4*x+2*x*x),7068:-x*(1+x)*(2*x*x-2*x-1)/(1-4*x*x+2*x**4),7070:1/(1-4*x+2*x*x)}
 for n,g in rat.items():
  raw=(R/'sources'/f'A{n:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);v=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];ser=s.series(g,x,0,8).removeO();assert [ser.coeff(x,k) for k in range(st,st+6)]==v;checks[n]=6
 for n in [7043,7060]:
  vals=[]
  for k in range(6):
   pol=s.Poly((t*t-3*t+1)**k if n==7043 else (t*(t-2))**k,t);vals.append(sum(c*(s.binomial(2*j[0],j[0])/(j[0]+1) if n==7043 else s.factorial(j[0])) for j,c in pol.terms()))
  raw=(R/'sources'/f'A{n:06}.seq').read_text();v=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];assert vals==v;checks[n]=6
add(7123,'(C(z-1)+(1+cos(pi*(z-1)))*E(z-1)/2+(1-cos(pi*(z-1)))*O(z-1)/2)/2; C(m)=Gamma(2*m+1)/(Gamma(m+1)*Gamma(m+2)); E(m)=exp(m*log2)*Gamma(m/2+1/2)/(sqrt(pi)*Gamma(m/2+1)); O(m)=exp(m*log2)*Gamma(m/2+1)/(sqrt(pi)*Gamma(m/2+3/2))','Holomorphic C excluding {1/2,0,-1/2,-1,...}; includesi andallactualn>=1; real log2.','catalan-parity')
add(7155,'exp(log(3)*exp(z*log(3))+log(2/3)*exp(z*log(2)))','Entire; allpositiveconstants use real logs.','explicit-entire')
add(7160,'(z+1)*(z+2)*(z+3)*Gamma(2*z+5)/(24*Gamma(z)*Gamma(z+6))','Holomorphic Re z>-5/2; reciprocalGamma entire, actualn>=1.','gamma-dissection')
add(7179,'exp((z-1)*log2)-exp(z*log2/2)*(1+exp(i*pi*z))/4','Entire; real log2, upper negativephase.','rational-spectral')
add(7173,'B(3*z,z)/(3*(2*z+1)*(2*z+2))+((1+cos(pi*z))*B(3*z/2,z)+(1-cos(pi*z))*B((3*z-1)/2,(z-1)/2))/(2*(2*z+2))+2*(D1(z)*B(z,(z-1)/3)+D2(z)*B(z,(z-2)/3))/(3*z); B(u,v)=Gamma(u+1)/(Gamma(v+1)*Gamma(u-v+1)); Dr(z)=(1+2*cos(2*pi*(z-r)/3))/3','Holomorphic C excluding {-k/6:k>=0integer}; allactualn>=1 andi included; no variable powers.','fourier-binomial')
if lo<=7155<=hi:
 for n in [7155,7160,7173,7179]:
  raw=(R/'sources'/f'A{n:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);v=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];vals=[]
  for k in range(st,st+len(v)):
   if n==7155:f=2**(2**k)*3**(3**k-2**k)
   elif n==7160:f=s.binomial(k+3,4)*s.binomial(2*k+4,k-1)/k
   elif n==7179:f=s.Rational(2)**k/2-s.Rational(2)**s.Rational(k,2)*(1+(-1)**k)/4
   else:f=s.binomial(3*k,k)/(3*(2*k+1)*(2*k+2))+(s.binomial(3*k//2,k) if k%2==0 else s.binomial((3*k-1)//2,(k-1)//2))/(2*k+2)+s.Rational(2,3*k)*(s.binomial(k,(k-1)//3) if k%3==1 else s.binomial(k,(k-2)//3) if k%3==2 else 0)
   vals.append(f)
  assert vals==v,(n,vals,v);checks[n]=len(v)
