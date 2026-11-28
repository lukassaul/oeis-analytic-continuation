exec((__import__('pathlib').Path(__file__).parent/'prepare2.py').read_text())
import sympy as sy,re
x=sy.symbols('x');audits={}
for n in range(8007,8057):
 raw=(R/'sources'/f'A{n:06}.seq').read_text();fs=[l[11:] for l in raw.splitlines() if l.startswith('%F') and l[11:].startswith('G.f.:')]
 if not fs:
  if n==8046:
   put([n], 'Order191 source recurrence supplied but191 exact initials and universal starting range not in export. Candidatefinite-spectrum route requires fullinitialvector and recurrencevalidity/proof, origin1 retained; no fittedGF orFi.');candidates.append(n)
  else:
   put([n], 'Named zeolite/site shell count, actualoffset0 origin1; precise periodic graph/site adjacency or referencedGF absent from export. Source references to graph/GF archive retained, next recover exact adjacency or source rationalGF and compare initial shells. Pendingdefinition, no fitting or mathematical negative.');pending.append(n)
  continue
 f=fs[-1][5:].split('. -')[0].rstrip('.').strip();g=sy.cancel(sy.sympify(f.replace('^','**'),locals={'x':x}));num,den=sy.fraction(g);q,rem=sy.div(num,den,x)
 vs=[int(t) for l in raw.splitlines() if l.startswith('%S') for t in l[11:].strip(',').split(',') if t][:6];vv=[]
 for k in range(6):vv.append(sy.cancel((num.expand().coeff(x,k)-sum(den.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))/den.subs(x,0)))
 assert vv==vs,(n,vv,vs)
 audits[str(n)]={'source_GF':f,'numerator_degree':sy.degree(num,x),'denominator_degree':sy.degree(den,x),'polynomial_quotient':str(q),'proper_remainder':str(rem),'diagnostic_terms':6,'all_index_argument':'Partial fractions continue proper rational remainder; polynomial quotient changes finitely many coefficients and is not an analytic patch. Full-index normalization unresolved.'}
 put([n],f'Exact source rationalGF inspected and first6coefficients compared exactly (diagnostic only). Numerator/denominator degrees {sy.degree(num,x)}/{sy.degree(den,x)}, polynomial quotient {q}. Thus proper partialfraction tail omits finite contributions at requiredindices; full-origin/initial analytic prescription unproved. Candidateproofdeferred, noFi. Next structuralfullindexnormalization rather than arbitrary finitepatch. All references are trails only, no primary contents audited.')
 candidates.append(n)
(R/'rational-audit.json').write_text(json.dumps(audits,indent=2,default=str))
for name,obj in [('notes.json',notes),('pending.json',pending),('candidates.json',candidates)]: (R/name).write_text(json.dumps(obj,indent=2))
