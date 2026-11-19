candidates.add(5725)
for n,m in [(5708,6),(5709,7),(5710,8),(5711,9)]:
 H=f'1/(1-x-x^{m})' if n!=5711 else '(1+x^8)/(1-x-x^9)'
 positive(n,f'R_H(z), H(x)={H}; R_H is the exact partial-fraction transform in shared-proofs.md#rational','Entire C; fixed root logsArg(-pi,pi], repeated-pole polynomials retained.','lag-rational','Finite lag recurrence / proper rational')
for n,m in [(5712,4),(5714,6),(5715,7),(5716,8)]:positive(n,f'Sum_{{j=0..{m//2}}} falling(z,{m}-j)/(j!*({m}-2*j)!), falling(z,r)=Product_{{h=0..r-1}}(z-h)','Entire C; explicit finite polynomial, no Gamma quotient singularities.','fixed-trinomial','Fixed-column trinomial polynomial')
positive(5717,'Integral_0^pi cos(theta)*exp(z*Log(1+2*cos(theta))) dtheta/pi','Holomorphic Re z>-1; real log on positive bases, upper log|base|+i*pi on negative; simple zero theta=2pi/3 integrable.','fourier-moment','Next-central trinomial Fourier moment')
positive(5718,'binom(z+2,2)+binom(z+3,3)+binom(z+4,4), fixed-lower binomials evaluated as falling-factorial polynomials','Entire C; polynomial with actuala0=3.','polynomial','Shifted quadrinomial finite polynomial')
positive(5719,'2*binom(z,2)+6*binom(z,3)+4*binom(z,4)+binom(z,5), fixed-lower binomials are polynomials','Entire C; polynomial, actualrequiredn>=2.','polynomial','Quadrinomial finite polynomial')
positive(5720,'binom(z,2)+7*binom(z,3)+10*binom(z,4)+5*binom(z,5)+binom(z,6), fixed-lower binomials are polynomials','Entire C; polynomial, actualrequiredn>=2.','polynomial','Quadrinomial finite polynomial')
for n,weight in [(5721,'1'),(5724,'cos(theta)')]:positive(n,f'Integral_0^(2*pi) {weight}*exp(z*log(16*cos(theta)^2*cos(theta/2)^2)) dtheta/(2*pi)','Holomorphic Re z>-1/2; real log of nonnegative kernel away its quadratic zeros, improper values integrable.','quadrinomial-moment','Even-row quadrinomial compact positive-base moment')
for n,d in S.items():
 ks=range(d['start'],d['start']+5)
 if 5708<=n<=5711:
  m=n-5702;v=[1]*(m-1)+[2 if n==5711 else 1]
  for k in range(m,m+5):v.append(v[k-1]+v[k-m])
  ck(n,v[:5])
 if n in(5712,5714,5715,5716):
  m={5712:4,5714:6,5715:7,5716:8}[n];ck(n,[sum(Q(prod(k-h for h in range(m-j)),factorial(j)*factorial(m-2*j)) for j in range(m//2+1)) for k in ks])
 if n==5717:ck(n,[sum(comb(k,2*j+1)*cat(j)*(2*j+1) for j in range((k-1)//2+1)) for k in ks])
 if n==5718:ck(n,[comb(k+2,2)+comb(k+3,3)+comb(k+4,4) for k in ks])
 if n==5719:ck(n,[sum(c*comb(k,j) for j,c in [(2,2),(3,6),(4,4),(5,1)] if j<=k) for k in ks])
 if n==5720:ck(n,[sum(c*comb(k,j) for j,c in [(2,1),(3,7),(4,10),(5,5),(6,1)] if j<=k) for k in ks])
 if n in(5721,5724):
  vals=[]
  for k in ks:
   a=[1]
   for j in range(2*k):
    b=[0]*(len(a)+3)
    for h,v in enumerate(a):
     for t in range(4):b[h+t]+=v
    a=b
   vals.append(a[3*k-(n==5724)])
  ck(n,vals)
