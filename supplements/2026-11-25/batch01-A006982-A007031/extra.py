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
