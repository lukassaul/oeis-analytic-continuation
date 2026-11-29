from pathlib import Path
import re,json,sys,time,sympy as s
R=Path(__file__).parent;lo,hi=map(int,sys.argv[1:]);x=s.symbols('x');notes=json.load(open(R/'notes.json')) if (R/'notes.json').exists() else {};pending=json.load(open(R/'pending.json')) if (R/'pending.json').exists() else [];candidates=json.load(open(R/'candidates.json')) if (R/'candidates.json').exists() else [];audit={};start=time.time()
for n in range(lo,hi+1):
 p=R/'sources'/f'A{n:06}.seq'
 if not p.exists():print(n,'MISSING');continue
 ls=p.read_text().splitlines();field=lambda k:[l[11:] for l in ls if l[:2]=='%'+k];name=' '.join(field('N'));off=field('O')[0];first=','.join(field('S')).split(',')[:6];fs=field('F');refs=field('D')+field('H');flags=[l for l in field('C') if re.search('conject|error|except|initial|empir|finite',l,re.I)]
 if 'Coordination sequence' not in name:
  print(n,'MANUAL',name,off,first,'FORMULAS',fs[:5],'REFS',refs[:3],'FLAGS',flags[:3]);continue
 gs=['G.f.:'+t for t in re.findall(r'G.f.:\s*(.*?)(?=G.f.:|$)', ' '.join(fs))];a=None
 if gs:
  try:
   f=gs[-1][5:].split('. -')[0].split('. This')[0].split('. a(')[0].split('. Apart')[0].split('. [')[0].split(' = ')[0].split('. E.g.f.')[0].split('. n*')[0].rstrip('.').strip();g=s.cancel(s.sympify(f.replace('^','**'),locals={'x':x}));num,den=s.fraction(g);q,rem=s.div(num,den,x)
   if not g.is_rational_function(x):raise ValueError('not rational')
   vals=[int(v) for v in first if v];vv=[]
   for k in range(len(vals)):vv.append(s.cancel((num.expand().coeff(x,k)-sum(den.expand().coeff(x,j)*vv[k-j] for j in range(1,k+1)))/den.subs(x,0)))
   a=dict(gf=f,numerator_degree=str(s.degree(num,x)),denominator_degree=str(s.degree(den,x)),polynomial_quotient=str(q),proper_remainder=str(rem),first_actual_index=int(off.split(',')[0]),source_first=vals,computed_first=[str(v) for v in vv],exact_diagnostic_terms=len(vv),matches=vv==vals,reference_trails=refs,flags=flags)
   notes[str(n)]=f'Bounded first pass of named zeolite/site, actualoffset {off}, firstterms {first}. Exact rational GF inspected with reusable division/partialfraction handler: degrees {s.degree(num,x)}/{s.degree(den,x)}, polynomial quotient {q}; first6 coefficient diagnostics match={vv==vals}. Proper rational remainder has an entire fixed-log partialfraction tail, but nonzero quotient alters finite requiredterms; if quotientzero, full coefficient identity/domain still awaits proofaudit. Candidate coefficient-index formula/normalization deferred, Fi null; no arbitraryfinitepatch. Next verify structural fullindex prescription and actualorigin, not GF-variable continuation. Reference trails retained, primarycontents/literature/selection not assessed.'
   candidates.append(n);pending=[v for v in pending if v!=n];audit[str(n)]=a;print(n,name,off,first,'GFDEGREES',s.degree(num,x),s.degree(den,x),'QUOTIENT',q,'MATCH',vv==vals,'FLAGS',flags)
  except Exception as e:print(n,'GF_PARSE_DEFERRED',str(e));notes[str(n)]='Explicit GF needs parse/structural audit; not examined sufficiently, pending.';pending.append(n)
 else:
  notes[str(n)]='Named zeolite/site shell count, actualoffset '+off+', origin/firstterms '+str(first)+'. Exact periodic adjacency/site selection and full GF absent in pinned export. Shared graph/GF primary references retained but not inspected; earlier Irvine PDF access403 remains unresolved, not retried here. Pending precise definition. Next obtain graph/explicitGF and verify initial shells before continuation screening; no polynomial fit or negative outcome.';pending.append(n);print(n,name,off,first,'PENDING',fs,'FLAGS',flags)
for f,v in [('notes.json',notes),('pending.json',sorted(set(pending))),('candidates.json',sorted(set(candidates)))]: (R/f).write_text(json.dumps(v,indent=2))
(R/f'audit-{lo}-{hi}.json').write_text(json.dumps(audit,indent=2));(R/f'analysis-{lo}-{hi}.json').write_text(json.dumps({'automated_rational_inspection_seconds':time.time()-start,'scope':'Parser/division/exact coefficient diagnostics only, not active human/model reasoning time.'}))
