candidates.update({5893,5897,5899,5901,5903,5905})
f='(1-x+x^2)*(1+x-x^3-x^4-x^5+x^7+x^8)/((1-x)^3*(1+x)^2*(1+x^2)*(1+x+x^2+x^3+x^4))'
positive(5868,'R_H(z), H(x)='+f,'Entire C; fixed Arg(-pi,pi] rootlogs, repeatedpolesretained.','rational','Molien properrational')
pol={5891:'(5*z^2+5*z+2)/2',5892:'7*z^2+4*z+1',5894:'(2*z+1)*(z^2+z+3)/3',5898:'z^3+(z+1)^3',5900:'z*(2*z^2+1)/3',5902:'(2*z+1)*(5*z^2+5*z+3)/3',5904:'(2*z+1)*(5*z^2+5*z+1)',5906:'(z+1)*(23*z^2+19*z+6)/6'}
for n,p in pol.items():positive(n,p,'Entire C; polynomial includesactuala0.','polynomial','Defining figuratepolynomial')
for n in S:
 if n in pol:ck(n,[Q(eval(pol[n].replace('^','**'),{'z':Q(k)})) for k in range(5)])
 if n==5868:
  h=sp.sympify(f.replace('^','**'));p,q=sp.fraction(h);assert sp.degree(p,x)<sp.degree(q,x);p=sp.Poly(sp.expand(p),x);q=sp.Poly(sp.expand(q),x);v=[]
  for k in range(16):v.append((p.nth(k)-sum(q.nth(j)*v[k-j] for j in range(1,k+1)))/q.nth(0))
  ck(n,v)
