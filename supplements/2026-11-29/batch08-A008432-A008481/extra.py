for f in R.glob('audit-*.json'):
 for a,v in json.load(open(f)).items():
  if lo<=int(a)<=hi:checks[int(a)]=v['exact_diagnostic_terms']
add(8130,'Sum(r=0..2,((z-r)/3)*((z-r)/3+epsilon_r)*I_r(z)); epsilon_0=0,epsilon_1=epsilon_2=1,I_r(z)=Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))/3','Entire polynomial Fourier; actualoffset0 includesorigin0.','floor-ceiling-three')
if lo<=8130<=hi:
 import sympy as sy
 for n in range(12):
  q,r=divmod(n,3);assert q*(q+(r!=0))==(n//3)*((n+2)//3)
 checks[8130]=12
add(8133,'Sum(r=0..2,((z-r)/3)*((z-r)/3+epsilon_r)*I_r(z)); epsilon_0=epsilon_1=0,epsilon_2=1,I_r(z)=Sum(j=0..2,exp(2*pi*i*j*(z-r)/3))/3','Entire polynomialFourier; origin0.','floor-floor-three')
if lo<=8133<=hi:
 for n in range(12):
  q,r=divmod(n,3);assert q*(q+(r==2))==(n//3)*((n+1)//3)
 checks[8133]=12
for a,shifts in [(8217,[0,1]),(8218,[0,1,2]),(8233,[0,1,2,3]),(8238,[0,3])]:
 add(a,'Sum(r=0..3,I_r(z)*Product(j in '+str(shifts)+',((z-r)/4+floor((r+j)/4)))); I_r(z)=Sum(k=0..3,exp(2*pi*i*k*(z-r)/4))/4; floors only fixed finiteconstants','Entire polynomialFourier.','floor-products-four')
 if lo<=a<=hi:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8]
  assert [math.prod((n+j)//4 for j in shifts) for n in range(8)]==vs;checks[a]=8
add(8269,'Integral(t=0..infinity,exp(-t)*exp(z*log(1+t²/2))dt)','Entire; real log ofpositivebase>=1.','stockhausen-moments')
add(8270,'z*Integral(t=0..infinity,exp(-t)*(t²-t)*exp((z-1)*log(1+t²/2))dt)','Entire; real positivebase logs.','stockhausen-moments')
add(8273,'Integral(t=0..infinity,exp(-t)*exp(z*log(1+t²/2))dt)-1-z*Integral(t=0..infinity,exp(-t)*t*exp((z-1)*log(1+t))dt)','Entire; real positivebase logs.','stockhausen-moments')
for a in [8269,8270,8273]:
 if not lo<=a<=hi:continue
 raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:5];out=[]
 for n in range(st,st+5):
  if a==8269:v=sum(s.binomial(n,k)*s.factorial(2*k)/2**k for k in range(n+1))
  elif a==8270:v=n*sum(s.binomial(n-1,k)*(s.factorial(2*k+2)-s.factorial(2*k+1))/2**k for k in range(n))
  else:v=sum(s.binomial(n,k)*s.factorial(2*k)/2**k for k in range(n+1))-1-n*sum(s.binomial(n-1,k)*s.factorial(k+1) for k in range(n))
  out.append(v)
 assert out==vs,(a,out,vs);checks[a]=5
phi=(1+s.sqrt(5))/2;psi=(1-s.sqrt(5))/2
add(8346,'(exp(z*log(phi))-exp(z*(log(-psi)+i*pi)))/sqrt5+exp(i*pi*z);phi=(1+sqrt5)/2,psi=(1-sqrt5)/2','Entire; fixeduppernegativeBinetLog.','binet-parity')
add(8353,'exp((2*z+1)*log2)-(z+1)*exp(z*log2)','Entire; real log2.','polynomial-exponential')
add(8354,'(5*z²+1)*z²/6','Entire polynomial.','polynomial-exponential')
add(8380,'4*Gamma(2*z)*(digamma(2*z+1)+EulerGamma)','Holomorphic C minus realray(-infinity,0]; includesi andallrequiredn>=1.','harmonic-gamma')
for a,v in json.load(open(R/'ball-handlers.json')).items():
 a=int(a);d=v['d'];cs=v['coefficients'];add(a,f'Sum(j=0..{d-1},p_j*binom(z+{d-1}-j,{d-1})); p={cs}; binom ispolynomial','Entire polynomial; actualoffset0.','ball-polynomial')
 if lo<=a<=hi:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];assert [sum(cs[j]*s.binomial(n+d-j-1,d-1) for j in range(d)) for n in range(6)]==vs;checks[a]=6
for a,sh in [(8363,[0,4]),(8381,[0,1,2,3])]:
 add(a,'Sum(r=0..4,I_r(z)*Product(j in '+str(sh)+',((z-r)/5+floor((r+j)/5)))); I_r(z)=Sum(k=0..4,exp(2*pi*i*k*(z-r)/5))/5; floors arefixedconstants','Entire polynomialFourier; origin0.','floor-products-five')
 if lo<=a<=hi:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8];assert [math.prod((n+j)//5 for j in sh) for n in range(8)]==vs;checks[a]=8
for a,M in [(8364,210),(8365,2310),(8366,30030)]:
 cs=[j for j in range(1,M) if math.gcd(j,M)==1];L=len(cs)
 add(a,f'Sum(r=0..{L-1},I_r(z-1)*({M}*(z-1-r)/{L}+c_r)); c_r isr-th0basedsortedinteger1<=c<{M} withgcd(c,{M})=1;I_r(w)=Sum(k=0..{L-1},exp(2*pi*i*k*(w-r)/{L}))/{L}','Entire finiteaffineFourier; actualoffset1includingunit1.','rough-fourier')
 if lo<=a<=hi:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];assert cs[:6]==vs;checks[a]=6
if lo<=8346<=hi:
 for a in [8346,8353,8354,8380]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
  for n in range(st,st+6):out.append(s.fibonacci(n)+(-1)**n if a==8346 else 2**(2*n+1)-(n+1)*2**n if a==8353 else s.Rational((5*n*n+1)*n*n,6) if a==8354 else 4*s.factorial(2*n-1)*s.harmonic(2*n))
  assert out==vs,(a,out,vs);checks[a]=6
add(8382,'Sum(r=0..4,I_r(z)*Product(j=0..4,((z-r)/5+floor((r+j)/5))));I_r(z)=Sum(k=0..4,exp(2*pi*i*k*(z-r)/5))/5; floors arefixedconstants','Entire polynomialFourier includingorigin0.','floor-products-five')
if lo<=8382<=hi:
 raw=(R/'sources'/'A008382.seq').read_text();vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:8];assert [math.prod((n+j)//5 for j in range(5)) for n in range(8)]==vs;checks[8382]=8
for a,k in [(8454,10),(8455,11),(8456,12)]:add(a,f'z^{k}','Entire polynomial includingorigin0.','integer-powers')
add(8464,'exp((2*z+3)*log2)-(z+3)*exp(z*log2)','Entire includingactualn=-1, first1.','polynomial-exponential')
add(8465,'exp((2*z-6)*log2)*binom(z,3)-exp((z-2)*log2)*binom(z,4); binomials arepolynomials','Entire; actualoffset3.','polynomial-exponential')
add(8466,'exp(z*log2)-B(z+2);B(w)=(exp(w*log(phi))-exp(w*(log(-psi)+i*pi)))/sqrt5;phi=(1+sqrt5)/2,psi=(1-sqrt5)/2','Entire; fixeduppernegativeBinetLog.','binet-parity')
for a in [8454,8455,8456,8464,8465,8466]:
 if not lo<=a<=hi:continue
 raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
 for n in range(st,st+6):out.append(s.Integer(n)**(a-8444) if a in [8454,8455,8456] else s.Integer(2)**(2*n+3)-(n+3)*s.Integer(2)**n if a==8464 else s.Integer(2)**(2*n-6)*s.binomial(n,3)-s.Integer(2)**(n-2)*s.binomial(n,4) if a==8465 else 2**n-s.fibonacci(n+2))
 assert out==vs,(a,out,vs);checks[a]=6
