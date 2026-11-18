# Additional reusable handlers for the third checkpoint.
positive(5460,'(3*z+4)*Gamma(z+4)/24','Meromorphic C; holomorphic Re z>-4; standard Gamma.','gamma-polynomial','Polynomial times factorial')
positive(5461,'z*(z+1)*Gamma(z+4)/48','Meromorphic C; holomorphic Re z>-4; standard Gamma.','stirling-diagonal','Fixed Stirling defect3 / factorial')
for n in range(5462,5465):
 d=n-5458;positive(n,f'Gamma(z+3)*Q_{d}(z+2), Q_d is the explicit finite polynomial in shared-proofs.md#stirling-diagonal','Meromorphic C; holomorphic Re z>-3. Polynomial Q_d evaluated without apparent Gamma/polynomial quotients.','stirling-diagonal',f'Fixed Stirling defect{d} / factorial')
positive(5465,'exp(-1)*Sum_{k>=0} exp(z*log(k+2))/k! - exp(z*log(3))','Entire C; locally uniformly convergent factorial-weighted series; all logarithms real positive-base.','dobinski','Shifted Poisson moment difference')
positive(5475,'z*(5*z+1)/2','Entire C; polynomial, a0=0.','polynomial','Quadratic polynomial')
positive(5476,'z*(5*z-1)/2','Entire C; polynomial, a0=0.','polynomial','Quadratic polynomial')
positive(5477,'exp(log(2)*(z^2+z-2)/2)*(exp(z*log(2))-1)*(-q;q)_infinity/(-q^z;q)_infinity, q=1/2','Meromorphic C with possible poles z=-k+(2m+1)*pi*i/log(q), k>=0,m integer; holomorphic off this lattice, containing every actual n>=0 and i. q^z=exp(-z*log2).','q-plus','q-Pochhammer product')
positive(5491,'z^3+3*z+1','Entire C; polynomial.','polynomial','Cubic polynomial')
positive(5492,'z^4-16*z^3+102*z^2-300*z+340','Entire C; polynomial; required integers n>=4.','polynomial','Quartic polynomial')
for n,r in [(5493,2),(5494,3)]:positive(n,f'exp(-1)*Sum_{{k>=0}} exp(z*log(k+{r}))/k!','Entire C; locally uniformly convergent factorial-weighted series, positive-base real logarithms.','dobinski',f'{r}-Bell shifted Poisson moments')
def stirl(N,K):
 a=[1]+[0]*N
 for m in range(1,N+1):a=[0]+[a[j-1]+j*a[j] for j in range(1,N+1)]
 return a[K]
def bell(N):return sum(stirl(N,k) for k in range(N+1))
for n in S:
 start=S[n]['start']
 if n==5460:ck(n,[(3*k+4)*factorial(k+3)//24 for k in range(5)])
 if n==5461:ck(n,[k*(k+1)*factorial(k+3)//48 for k in range(1,6)])
 if 5462<=n<=5464:ck(n,[factorial(k-start)*stirl(k+2,k-(start-1)) for k in range(start,start+5)])
 if n in (5465,5493,5494):
  r=3 if n==5494 else 2
  ck(n,[sum(comb(k,j)*r**(k-j)*bell(j) for j in range(k+1))-(3**k if n==5465 else 0) for k in range(5)])
 if n in (5475,5476):ck(n,[k*(5*k+(1 if n==5475 else -1))//2 for k in range(5)])
 if n==5477:
  vals=[0]
  for k in range(1,5):
   v=2**(k-1)*(2**k-1)
   for j in range(1,k):v*=2**j+1
   vals.append(v)
  ck(n,vals)
 if n==5491:ck(n,[k**3+3*k+1 for k in range(5)])
 if n==5492:ck(n,[k**4-16*k**3+102*k*k-300*k+340 for k in range(4,9)])
