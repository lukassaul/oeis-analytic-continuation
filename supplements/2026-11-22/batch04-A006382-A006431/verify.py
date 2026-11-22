from pathlib import Path
import sympy as s
R=Path(__file__).parent;x=s.symbols('x');u=s.sqrt(1-4*x)
for n,g,sh in [(6295,x*(1-u)*(11+12*x+9*u)/(4*(4*x-1)**4),1),(6296,x*(1-u)*(45+152*x+(25+8*x)*u)/(2*(1-4*x)**s.Rational(11,2)),2)]:
 ls=(R/'sources'/f'A{n:06}.seq').read_text().splitlines();v=[int(a) for l in ls if l.startswith('%S') for a in l[11:].split(',') if a][:5];off=int(next(l[11:] for l in ls if l.startswith('%O')).split(',')[0]);p=s.series(g,x,0,off-sh+5).removeO().expand();assert [p.coeff(x,off-sh+j) for j in range(5)]==v
print('10 exact indexing diagnostics passed; not all-index proofs')
