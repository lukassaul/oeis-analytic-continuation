candidates.update({5908,5911,5914,5918,5919,5921,5922})
pol5={5910:'16*z^3-33*z^2+24*z-6',5912:'(77*z^3+69*z^2+19*z+3)/3',5915:'(z+1)*(3*z^2+3*z+1)',5917:'z^4-(z-1)^4',5920:'(3*z^3+7*z^2+6*z+2)/2'}
for n,p in pol5.items():positive(n,p,'Entire C; polynomial, actualoffsetretained.','polynomial','Defining figuratepolynomial')
f='(1-x+x^5+x^11-x^13+x^14)/((1-x)*(1-x^2)*(1-x^4)*(1-x^13))'
positive(5916,'R_H(z), H(x)='+f,'Entire C; fixed Arg(-pi,pi] reciprocal-rootlogs, repeatedpoles retained.','rational','Molienproperrational')
for n in S:
 if n in pol5:ck(n,[Q(eval(pol5[n].replace('^','**'),{'z':Q(k)})) for k in range(S[n]['start'],S[n]['start']+5)])
 if n==5916:
  h=sp.sympify(f.replace('^','**'));p,q=sp.fraction(h);assert sp.degree(p,x)<sp.degree(q,x);p=sp.Poly(sp.expand(p),x);q=sp.Poly(sp.expand(q),x);v=[]
  for k in range(5):v.append((p.nth(k)-sum(q.nth(j)*v[k-j] for j in range(1,k+1)))/q.nth(0))
  ck(n,v)
