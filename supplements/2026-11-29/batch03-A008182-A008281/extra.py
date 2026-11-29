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
