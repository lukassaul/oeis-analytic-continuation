candidates.add(5832);failed.add(5844)
positive(5840,'Sum_{k>=1} 2^(-k)*(exp(z*log(k))-z*exp((z-1)*log(k)))','Entire C; real logk, geometric weights give locally uniform convergence. Includesa0=1.','ordered-moment','Positive-index geometric moment difference')
positive(5843,'2*z','Entire C; polynomial, a0=0.','polynomial','Linear polynomial')
for n in S:
 if n==5843:ck(n,[2*k for k in range(5)])
 if n==5840:
  def stirl(n,k):
   a=[1]+[0]*n
   for j in range(1,n+1):a=[0]+[a[j-1]+j*a[j] for j in range(1,n+1)]
   return a[k]
  def b(n):return sum(factorial(j)*stirl(n,j) for j in range(n+1))
  ck(n,[1,1]+[2*(b(k)-k*b(k-1)) for k in range(2,5)])
