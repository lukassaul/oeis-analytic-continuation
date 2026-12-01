for a,p in json.load(open(R/'positives.json')).items():add(int(a),p['formula'],p['domain'],p['proof'])

# Exact diagnostics: source coefficient/index normalization only, not proofs.
from fractions import Fraction
for nn,fn in [(8911,lambda k:Fraction(k*k*(k*k-1),6)),(8922,lambda k:Fraction(35+37*k+679*k*k+392*k**3+280*k**4+518*k**5-14*k**6+68*k**7,35)),(8931,lambda k:36**k*s.rf(s.Rational(1,6),k)*s.rf(s.Rational(2,3),k)/(s.rf(s.Rational(4,3),k)*s.factorial(k))),(8954,lambda k:k*(k+1)//2%10),(8959,lambda k:k*k%10),(8960,lambda k:k**3%10),(8977,lambda k:s.factorial(4*k)/s.factorial(k)**4),(8978,lambda k:s.factorial(5*k)/s.factorial(k)**5),(8979,lambda k:s.factorial(6*k)/s.factorial(k)**6),(9001,lambda k: [1, k, -1, -k][k%4]),(9014,lambda k:-s.factorial(k)*(((-1+s.I)/2)**(k+1)+((-1-s.I)/2)**(k+1))),(9024,lambda k:0 if k==0 else s.Rational(k,2)*(s.prod(s.I-j for j in range(k-1))+s.prod(-s.I-j for j in range(k-1)))),(9056,lambda k:k+2)]:
 ll=(R/'sources'/f'A{nn:06}.seq').read_text().splitlines();st=int(next(l[11:] for l in ll if l.startswith('%O')).split(',')[0]);vv=[int(v) for l in ll if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v]
 for k,b in enumerate(vv[:8],st):assert s.simplify(fn(k)-b)==0,(nn,k,fn(k),b)
 checks[nn]=min(8,len(vv))
