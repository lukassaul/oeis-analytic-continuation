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
