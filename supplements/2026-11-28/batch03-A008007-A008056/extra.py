z,x=s.symbols('z x')
add(7909,'(2*exp(z*log2)+3*cos(pi*z/2)+sin(pi*z/2))/5','Entire; real log2.','rational-trig')
add(7910,'(4*exp(z*log2)+cos(pi*z/2)+2*sin(pi*z/2))/5','Entire; real log2.','rational-trig')
add(7911,'D(z-1)-D(z-2); D(w)=exp(w*log2/2)*((1+cos(pi*w))*Gamma(w/2+1)/2+(1-cos(pi*w))*sqrt(2/pi)*Gamma((w+1)/2)/2)','Holomorphic C minus realray(-infinity,1]; actualn>=3, includesi.','double-factorial')
for a in [7909,7910,7911]:
 if not lo<=a<=hi:continue
 raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
 for n in range(st,st+len(vs)):
  v=(2*2**n+3*s.cos(s.pi*n/2)+s.sin(s.pi*n/2))/5 if a==7909 else (4*2**n+s.cos(s.pi*n/2)+2*s.sin(s.pi*n/2))/5 if a==7910 else s.factorial2(n-1)-s.factorial2(n-2);out.append(v)
 assert out==vs;checks[a]=len(vs)
rot=[]
for k in range(9):rot.append(s.Rational(int(''.join(str((k+j)%9+1) for j in range(9))),999999999))
add(7923,f'Sum(r=0..8,I_r(z)*(exp(z*log10)*C_s-C_((s+r)mod9)));s=(r*(r-1)/2)mod9,C={rot}, I_r(z)=Sum(j=0..8,exp(2*pi*i*j*(z-r)/9))/9','Entire; real log10, finite residue projectors.','cyclic-decimal')
add(7945,'5*sin(pi*z/3)/sqrt(3)+3*cos(pi*z/3)-1','Entire.','rational-trig')
add(7946,'6*Gamma(2*z+2)/(Gamma(z+1)^2*(z+3))','Holomorphic Re z>-1.','factorial-quotient')
for a in [7923,7945,7946]:
 if not lo<=a<=hi:continue
 raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
 for n in range(st,st+len(vs)):
  if a==7923:r=n%9;u=(r*(r-1)//2)%9;v=10**n*rot[u]-rot[(u+r)%9]
  elif a==7945:v=s.simplify(5*s.sin(s.pi*n/3)/s.sqrt(3)+3*s.cos(s.pi*n/3)-1)
  else:v=6*s.factorial(2*n+1)/(s.factorial(n)**2*(n+3))
  out.append(v)
 assert out==vs,(a,out,vs);checks[a]=len(vs)
rat={7979:((1+x*x)*(1+x**4),(1-x)**2*(1-x*x)*(1-x**3)),7980:(1+x*x,(1-x)**2*(1-x**3)),7983:(-x**3*(x**4-x-1),(x-1)**4*(x+1)**2*(x*x+x+1)),7988:(x**6-x**5-x**4+2*x*x,(1-x**3)*(1-x*x)**2*(1-x)),7986:(-2*x*(1-5*x+66*x*x),(11*x-1)*(11*x*x+1))}
for a,(num,den) in rat.items():
 pp=s.rem(num,den,x);add(a,f'Sum(r:Q(r)=0,Sum(j=1..mult(r),c_rj*binom(z+j-1,j-1)*exp(-z*Log(r)))); P={str(s.expand(pp))},Q={str(s.expand(den))};P/Q=Sum c_rj/(1-x/r)^j','Entire; fixedprincipalLog nonzero poles, polynomial binomials; actualoffset fromrecord.','rational-repeated')
add(7993,'3+9*(z-1)+19*(z-1)*(z-2)/2+15*(z-1)*(z-2)*(z-3)/6+6*(z-1)*(z-2)*(z-3)*(z-4)/24+(z-1)*(z-2)*(z-3)*(z-4)*(z-5)/120','Entire polynomial; actualoffset1.','polynomial-newton')
add(7997,'(40+3*(z-7)*z-4*cos(2*pi*z/3)-4*sqrt(3)*sin(2*pi*z/3))/18','Entire quasipolynomial; actualoffset3.','ceiling-residue')
if lo<=7979<=hi:
 for a in [7979,7980,7983,7986,7988,7993,7997]:
  raw=(R/'sources'/f'A{a:06}.seq').read_text();st=int(next(l[11:] for l in raw.splitlines() if l.startswith('%O')).split(',')[0]);vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];out=[]
  for n in range(st,st+len(vs)):
   if a in rat:
    num,den=rat[a];vv=[]
    for k in range(n+1):vv.append(s.cancel((num.expand().coeff(x,k)-sum(den.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))/den.subs(x,0)))
    v=vv[n]
   elif a==7993:v=3+9*(n-1)+19*s.binomial(n-1,2)+15*s.binomial(n-1,3)+6*s.binomial(n-1,4)+s.binomial(n-1,5)
   else:v=s.ceiling(s.Rational((n-3)*(n-4),6))
   out.append(v)
  assert out==vs,(a,out,vs);checks[a]=len(vs)
if lo==8007:
 import json
 for a,v in json.load(open(R/'rational-audit.json')).items():checks[int(a)]=v['diagnostic_terms']
