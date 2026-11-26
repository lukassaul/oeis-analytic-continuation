z,x=s.symbols('z x')
add(7202,'7*(2*z+1)*(2*z^2+2*z+1)/8+exp(i*pi*z)/8','Entire; fixedupperlog(-1)=i*pi.','polynomial-fourier')
add(7204,'(2*z^2+2*z+1)^2','Entire polynomial.','polynomial-fourier')
for n,q in [(7226,3),(7228,4)]:add(n,f'{q-1}*Gamma({q}*z+1)/(Gamma(z+2)*Gamma({q-1}*z+1))',f'Holomorphic Re z>-1/{q}; no variablepowerbranch.','gamma-binomial')
for n,q,m in [(7223,2,2),(7224,2,3),(7225,2,4),(7227,3,2),(7229,4,2)]:
 ds=s.divisors(m);add(n,f'Sum(d in {ds},phi(d)*I_d(z)*Gamma({q}*z/d+1)/(Gamma((z+{m})/d+1)*Gamma(({q-1}*z-{m})/d+1)))/z; I_d(z)=Sum(j=0..d-1,exp(2*pi*i*j*z/d))/d','Holomorphic C excluding {-k/24:k>=0integer}; containsi andallactualpositiveindices. FixedentireFourierexponentials, Gammaquotients.','gamma-binomial')
if lo<=7202<=hi:
 e=7*(2*z+1)*(2*z*z+2*z+1)/8;f=(2*z*z+2*z+1)**2
 def pgf(p):
  v=1/(1-x);g=p.expand().coeff(z,0)*v
  for k in range(1,s.degree(p,z)+1):v=s.cancel(x*s.diff(v,x));g+=p.expand().coeff(z,k)*v
  return g
 assert s.cancel(pgf(e)+1/(8*(1+x))-(x**4+10*x**3+20*x*x+10*x+1)/((1-x)**4*(1+x)))==0
 assert s.cancel(pgf(f)-(1+20*x+54*x*x+20*x**3+x**4)/(1-x)**5)==0
 for n in [7202,7204,7223,7224,7225,7226,7227,7228,7229]:
  raw=(R/'sources'/f'A{n:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for k in range(st,st+len(vs)):
   if n==7202:a=e.subs(z,k)+s.Rational((-1)**k,8)
   elif n==7204:a=f.subs(z,k)
   elif n in [7226,7228]:q=3 if n==7226 else 4;a=(q-1)*s.binomial(q*k,k)/(k+1)
   else:
    q,m={7223:(2,2),7224:(2,3),7225:(2,4),7227:(3,2),7229:(4,2)}[n];a=sum(s.totient(d)*s.binomial(q*k//d,(k+m)//d) for d in s.divisors(m) if k%d==0)/k
   out.append(a)
  assert out==vs,(n,out,vs);checks[n]=len(vs)
add(7272,'60*exp(z*log4)*Gamma(z+1/2)/(sqrt(pi)*Gamma(z+4))','Holomorphic Re z>-1/2; real log4.','super-ballot')
add(7273,'Sum(k=1..1155,gcd(k,1155)=1, -exp(-2*pi*i*k*z/1155)/(r_k*Phi1155prime(r_k))); r_k=exp(2*pi*i*k/1155)','Entire; fixedLog(r_k)=2*pi*i*k/1155, allprimitive roots once.','cyclotomic')
if lo<=7272<=hi:
 xx=s.symbols('xx');q=s.cyclotomic_poly(1155,xx);assert s.gcd(q,s.diff(q,xx))==1 and q.subs(xx,0)==1;inv=[s.Integer(1)]
 for k in range(1,8):inv.append(-sum(q.expand().coeff(xx,j)*inv[k-j] for j in range(1,k+1)))
 ser=sum(inv[k]*xx**k for k in range(8))
 for n in [7272,7273]:
  raw=(R/'sources'/f'A{n:06}.seq').read_text();v=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[60*s.factorial(2*k)/(s.factorial(k)*s.factorial(k+3)) if n==7272 else ser.coeff(xx,k) for k in range(6)];assert out==v;checks[n]=6
add(7283,'3*exp(z*log2)','Entire; real log2.','elementary')
add(7290,'z*(z-1)*(z-2)/3','Entire polynomial.','elementary')
add(7291,'z*(z-1)*(11*z^2-13*z+3)/6','Entire polynomial; actualoffset2.','elementary')
add(7310,'(6*z+exp(i*pi*z)-3)/2','Entire; uppernegativephase. Actualoffset1.','elementary')
for n,a,b in [(7286,1,2),(7289,2,1)]:
 add(n,f'Integral(t in R,((exp(z*Log(t+{a}*i))-exp(z*Log(t-{a}*i)))/(2*i)+(exp(z*Log(t+{b}*i))+exp(z*Log(t-{b}*i)))/2)*sech(pi*t/6)/6 dt)','Entire; principalLogon eachnonrealshift, allbasesdistance>=1from0.','shifted-sech')
for n,c in [(7307,2),(7309,4)]:add(n,f'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); Q(x)=1-x²-x³, P(x)=x*(1+{c}*x)','Entire; fixedprincipalLogofnonzerosimpleroots.','rational')
add(7297,'exp((z-1)*log4)*(Gamma(3*z/2-1)/(Gamma(z/2+1)*Gamma(z))-Gamma((3*z-1)/2)/(Gamma((z+1)/2)*Gamma(z+1)))','Holomorphic C excluding {k/3:k<=2 integer}; containsi/allactualn>=1; real log4.','noncrossing-gamma')
add(7317,'Integral(t=1..5,exp((z-1)*log(t))*sqrt((5-t)/(t-1))/(2*pi)dt)','Entire; real positive logt, integrable endpointdensity, supportaway0. Actualoffset1.','shifted-catalan')
if lo<=7283<=hi:
 n=s.symbols('n');A=n*(n-1)*(3*n-4);B=12*(3*n-8)*(3*n-1)*(3*n-7)
 assert s.cancel(A-36*(n-1)*n/(4*(3*n-4))-B*n*(n-1)/(12*(3*n-4)*(3*n-8)))==0
 assert s.cancel(-A+36*(n-1)*n/(3*(3*n-5))+B*n*(n-1)/(12*(3*n-5)*(3*n-7)))==0
 Q=1-x*x-x**3;assert s.gcd(Q,s.diff(Q,x))==1
 for a in [7283,7290,7291,7310,7307,7309,7297,7317]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for k in range(st,st+len(vs)):
   if a==7283:v=3*2**k
   elif a==7290:v=s.Rational(k*(k-1)*(k-2),3)
   elif a==7291:v=s.Rational(k*(k-1)*(11*k*k-13*k+3),6)
   elif a==7310:v=s.Rational(6*k+(-1)**k-3,2)
   elif a in [7307,7309]:
    vv=[0,1,2 if a==7307 else 4]
    for j in range(3,k+1):vv.append(vv[j-2]+vv[j-3])
    v=vv[k]
   elif a==7317:v=sum(s.binomial(k-1,j)*s.catalan(j) for j in range(k))
   else:v=s.simplify(4**(k-1)*(s.gamma(s.Rational(3*k,2)-1)/(s.gamma(s.Rational(k,2)+1)*s.gamma(k))-s.gamma(s.Rational(3*k-1,2))/(s.gamma(s.Rational(k+1,2))*s.gamma(k+1))))
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
 # shifted sourceGF identity for polynomial7291
 p=(z+2)*(z+1)*(11*(z+2)**2-13*(z+2)+3)/6;g=1/(1-x);sg=p.expand().coeff(z,0)*g
 for k in range(1,s.degree(p,z)+1):g=s.cancel(x*s.diff(g,x));sg+=p.expand().coeff(z,k)*g
 assert s.cancel(sg-(7+28*x+9*x*x)/(1-x)**5)==0
add(7333,'Sum(r=0..3,I_r(z)*p_r((z-r)/4)); I_r(z)=Sum(j=0..3,exp(2*pi*i*j*(z-r)/4))/4; p0(k)=k*(k-1)*(k-2)*(7*k-3)/6; p1(k)=k*(k-1)*(7*k^2-10*k+4)/6; p2(k)=k*(k-1)*(7*k^2-3*k-1)/6; p3(k)=k^2*(k-1)*(7*k+4)/6','Entire polynomial-Fourier; fixedexponentials. Actualn>=1.','quartic-residues')
add(7334,'2*exp((z-3)*Log(z))','Holomorphic C minus nonpositive realaxis; principalLog; containsi andallactualn>=2.','contracted-cayley')
add(7339,'Gamma(z+1)-z^3','Holomorphic Re z>-1; no branches; a0=1.','factorial-subtraction')
if lo<=7333<=hi:
 for a in [7333,7334,7339]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:10];out=[]
  for n in range(st,st+len(vs)):
   if a==7334:v=2*s.Integer(n)**(n-3)
   elif a==7339:v=s.factorial(n)-n**3
   else:
    k,r=divmod(n,4);v=[s.Rational(k*(k-1)*(k-2)*(7*k-3),6),s.Rational(k*(k-1)*(7*k*k-10*k+4),6),s.Rational(k*(k-1)*(7*k*k-3*k-1),6),s.Rational(k*k*(k-1)*(7*k+4),6)][r]
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
add(7395,'2','Entire constant; actualoffset1.','constant')
add(7403,'(z+2)*exp((3*z-1)*log2)-3*z*exp((3*z-2)*log2)*Gamma(z+1/2)/(sqrt(pi)*Gamma(z+1))','Holomorphic Re z>-1/2; real log2.','calkin')
add(7405,'exp(-1/2)*Sum(k>=0,exp(z*log(2*k+1))/(2^k*k!))','Entire; positivebaselogreal, normallyconvergentfactorialtail.','dowling')
add(7415,'Gamma(z+1)*exp(-z*log2/2)*Sum(r=0..7,c_r*I_r(z)); c=[0,sqrt2,-1,sqrt2,0,-sqrt2,1,-sqrt2]; I_r=Sum(j=0..7,exp(2*pi*i*j*(z-r)/8))/8','Holomorphic Re z>-1; real log2, fixedentireFourier.','reciprocal-sine')
add(7420,'Sum(r:Q(r)=0,-r/Qprime(r)*exp(-z*Log(r))); Q(x)=1-2*x+4*x²-4*x³','Entire; fixedprincipalLogofnonzero simpleroots.','berstel')
if lo<=7395<=hi:
 Q=1-2*x+4*x*x-4*x**3;assert s.gcd(Q,s.diff(Q,x))==1
 for a in [7395,7403,7405,7415,7420]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8];out=[]
  for n in range(st,st+len(vs)):
   if a==7395:v=2
   elif a==7403:v=(n+2)*s.Rational(2)**(3*n-1)-3*s.Rational(2)**(n-2)*n*s.binomial(2*n,n)
   elif a==7405:v=sum(s.binomial(n,j)*sum(s.functions.combinatorial.numbers.stirling(j,k,kind=2)*2**(j-k) for k in range(j+1)) for j in range(n+1))
   elif a==7415:v=0 if n%4==0 else (-1)**(n+1+n//4)*s.factorial(n)/s.Integer(2)**(n//2)
   else:
    vv=[0,0,1]
    for j in range(3,n+1):vv.append(2*vv[-1]-4*vv[-2]+4*vv[-3])
    v=vv[n]
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
add(7440,'Integral(t=-2..2,exp((z-1)*Log(-1+i*t))*sqrt(4-t²)/(2*pi)dt)','Entire; principalLogon t>0 andt<0halves; at t0chooseuppervalue (measurezero). |base|>=1.','imaginary-motzkin')
add(7450,'Sum(r=0..15,d_r*I_r(z)); d=[0,5,8,8,2,3,5,2,9,4,1,1,7,6,4,7]; I_r(z)=Sum(j=0..15,exp(2*pi*i*j*(z-r)/16))/16','Entire; fixedfiniteFourier; actualoffset0fractionaldigit.','seventeenth')
add(7452,'Gamma(z+1)*exp(-z*log2/2)*Sum(r=0..7,c_r*I_r(z)); c=[1,-sqrt2,0,sqrt2,-1,sqrt2,0,-sqrt2]; I_r=Sum(j=0..7,exp(2*pi*i*j*(z-r)/8))/8','Holomorphic Re z>-1; real log2, fixedentireFourier.','reciprocal-cosine')
for a,p in [(7455,'1+x+2*x³'),(7481,'1+2*x+x³')]:add(a,f'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); Q(x)=1-3*x²-2*x^4; P(x)={p}','Entire; fixedprincipalLogofnonzero simpleroots.','neighbor-recurrence')
add(7465,'exp(z*log2)*(1+2*z+5*z*(z-1)/4+z*(z-1)*(z-2)/4+z*(z-1)*(z-2)*(z-3)/64)','Entire; real log2.','finite-egf')
add(7466,'exp((z-1)*log2)*z+exp((z-3)*log2)*(z-1)*(z-2)','Entire; real log2; actualoffset1.','finite-egf')
if lo<=7440<=hi:
 Q=1-3*x*x-2*x**4;assert s.gcd(Q,s.diff(Q,x))==1
 assert pow(10,16,17)==1 and all(pow(10,j,17)!=1 for j in [1,2,4,8]);rem=1;digits=[]
 for j in range(16):digits.append(10*rem//17);rem=10*rem%17
 assert digits==[0,5,8,8,2,3,5,2,9,4,1,1,7,6,4,7]
 for a in [7440,7450,7452,7455,7465,7466,7481]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8];out=[]
  for n in range(st,st+len(vs)):
   if a==7440:v=sum(s.binomial(n-1,2*j)*s.catalan(j)*(-1)**(n-1-j) for j in range((n-1)//2+1))
   elif a==7450:v=digits[n%16]
   elif a==7452:v=0 if n%4==2 else (-1)**int(n%8 in [1,4,7])*s.factorial(n)/s.Integer(2)**(n//2)
   elif a in [7455,7481]:
    vv=[1,1,3,5] if a==7455 else [1,2,3,7]
    for j in range(4,n+1):vv.append(3*vv[-2]+2*vv[-4])
    v=vv[n]
   elif a==7465:v=2**n*(1+2*n+s.Rational(5,4)*n*(n-1)+s.Rational(1,4)*n*(n-1)*(n-2)+s.Rational(1,64)*n*(n-1)*(n-2)*(n-3))
   else:v=s.Integer(2)**(n-1)*n+s.Integer(2)**(n-3)*(n-1)*(n-2)
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
for a,v0,v1 in [(7482,1,3),(7483,1,5),(7484,2,7)]:add(a,f'cplus*exp(z*log(alpha))+cminus*exp(z*(log(-beta)+i*pi)); alpha=(3+sqrt17)/2,beta=(3-sqrt17)/2; cplus=({v1}-{v0}*beta)/(alpha-beta), cminus=({v0}*alpha-{v1})/(alpha-beta)','Entire; fixedupperlognegativebeta, realpositivealpha.','binet-three')
add(7486,'Sum(r:Q(r)=0,-P(r)/(r*Qprime(r))*exp(-z*Log(r))); Q=1-x-x²-x³, P=x*(1+2*x)','Entire; fixedprincipalLognonzerosimpleroots; actualoffset1.','tribonacci')
add(7487,'z²*(z+1)²*(z²+z-1)*(2*z^4+4*z³-z²-3*z+3)/20','Entire polynomial.','ninth-power')
add(7489,'Integral(t=0..infinity,exp(-t)*t*(exp(z*log(t))-1)/(t-1)dt)','Holomorphic Re z>-2; real logt, t1removabilityvaluez; no principalvalueorbranchseparation.','factorial-sum')
add(7492,'(exp(z*log(phi))-exp(z*(log(-psi)+i*pi)))/sqrt5-exp(i*pi*z); phi=(1+sqrt5)/2,psi=(1-sqrt5)/2','Entire; fixedupperlognegativepsi, realpositivephi.','fibonacci-parity')
add(7494,'(6*z+1-exp(i*pi*z))/4','Entire; fixeduppernegativephase.','fibonacci-parity')
add(7502,'B(z)+(z-1)*B(z-1); B(w)=(exp(w*log(phi))-exp(w*(log(-psi)+i*pi)))/sqrt5, phi=(1+sqrt5)/2,psi=(1-sqrt5)/2','Entire; fixedupperlognegativepsi; actualoffset1.','fibonacci-parity')
if lo<=7482<=hi:
 p=z*z*(z+1)**2*(z*z+z-1)*(2*z**4+4*z**3-z*z-3*z+3)/20;assert s.expand(p-p.subs(z,z-1)-z**9)==0
 assert s.gcd(1-x-x*x-x**3,-1-2*x-3*x*x)==1
 for a in [7482,7483,7484,7486,7487,7489,7492,7494,7502]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
  for n in range(st,st+len(vs)):
   if a in [7482,7483,7484]:
    vv={7482:[1,3],7483:[1,5],7484:[2,7]}[a].copy()
    for j in range(2,n+1):vv.append(3*vv[-1]+2*vv[-2])
    v=vv[n]
   elif a==7486:
    vv=[0,1,3,4]
    for j in range(4,n+1):vv.append(sum(vv[-3:]))
    v=vv[n]
   elif a==7487:v=sum(k**9 for k in range(1,n+1))
   elif a==7489:v=sum(s.factorial(k) for k in range(1,n+1))
   elif a==7492:v=s.fibonacci(n)-(-1)**n
   elif a==7494:v=s.Rational(6*n+1-(-1)**n,4)
   else:v=s.fibonacci(n)+(n-1)*s.fibonacci(n-1)
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
