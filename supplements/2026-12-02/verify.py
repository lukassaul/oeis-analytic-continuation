from pathlib import Path
import sympy as s,json,time
R=Path(__file__).parent;x=s.symbols('x');t=time.time();out={}
items={9294:(s.exp(x)*2*(1+x)/(x*x+2*x+2),False),9537:(s.sin(x)*((1+x)+1/(1+x))/2,False),9557:(s.sin(x)*2*(1+x)/(x*x+2*x+2),False),9572:(s.cos(x)*((1+x)-1/(1+x))/2,False),9573:(s.cosh(x)*((1+x)-1/(1+x))/2,False),9574:(s.exp(x)*((1+x)-1/(1+x))/2,False),9578:(s.exp(-x)*((1+x)-1/(1+x))/2,False),9769:((2*x+1)/(2*x*x+2*x+1),False),9776:((1-2/(x*x+2*x+2))*s.cos(x),False),9777:((1-2/(x*x+2*x+2))*s.cosh(x),False),9778:((1-2/(x*x+2*x+2))*s.exp(x),False),9782:((1-2/(x*x+2*x+2))*s.exp(-x),False),9759:((3-21*x+4*x*x)/((x-1)*(x*x-6*x+1)),True)}
for n,(g,ordinary) in items.items():
 f={}
 for l in (R/'sources'/f'A{n:06}.seq').read_text().splitlines():f.setdefault(l[1],[]).append(l[11:])
 a=[int(v) for v in ','.join(sum([f.get(k,[]) for k in 'STU'],[])).split(',') if v.strip()];p=s.series(g,x,0,6).removeO().expand();v=[p.coeff(x,j)*(1 if ordinary else s.factorial(j)) for j in range(6)];assert v==a[:6],(n,v,a[:6]);out[str(n)]={'count':6,'values':list(map(str,v))}
# Exact rational partial fractions behind newly verified handlers.
i=s.I;la=(-1+i)/2;lb=s.conjugate(la)
assert s.cancel((1-i)/2/(1-la*x)+(1+i)/2/(1-lb*x)-2*(1+x)/(x*x+2*x+2))==0
assert s.cancel((1+i)/2/(1-la*x)+(1-i)/2/(1-lb*x)-2/(x*x+2*x+2))==0
old=json.load(open(R/'additional-diagnostics.json'));old['additional_records']=out;old['total']=30+78;old['rational_identities']=2;old['additional_seconds']=time.time()-t;old['scope']='108 exact small indexing comparisons; two rational identities are symbolic structural checks. Neither independent enumeration nor a full audit.';(R/'additional-diagnostics.json').write_text(json.dumps(old,indent=2)+'\n');print('verified108 indexing comparisons plus2 rational identities',time.time()-t)
