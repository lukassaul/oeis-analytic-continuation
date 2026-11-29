from pathlib import Path
import json,re,sympy as s
R=Path(__file__).parent;notes=json.load(open(R/'notes.json'));pending=json.load(open(R/'pending.json'));candidates=json.load(open(R/'candidates.json'))
def put(ns,t):
 for n in ns:notes[str(n)]=t
put([8382], 'Definingproductfive consecutivefloor factors modulus5. Residue splittingn=5q+r givesentirepolynomialFourier viafixedconstantshifts, matchingallactualn>=0/fiveinitialzeros. All-indexdefinition proof, routine.')
put([8384,8386,8388,8390,8392,8394,8396,8398,8400,8402,8417,8419,8421], 'Exactproper crystal-ball GF over(1-x)^d givesentirepolynomial binomialsum withnumerator degree<d. All-indexformalcoefficient argument includesactualorigin1; no discardedtransient unlike coordination shelltails. Routine, domainentire, no primaryenumeration/selection/literatureaudit.')
put([8403],'G-symmetric Costas inequivalentunderdihedral/excludingWelch construction needs exact G-symmetry andconstructionversion fromprimaryreference absentinexport. Pending definition; no automatic ordinaryCostas count.')
put([8404],'Costas permutationmatrices have distinct nonzero displacementvectors, rotations/flipscountedasdistinct. Integerpermutationcount foothold first1,2,4. Number-theoretic generators are notcomplete enumeration; no formula impossibility inferredfromoldsourcecomment. Next exact displacement/Burnside kernel withsmallnconventions, bounded unresolved.')
put([8405],'Derivativeindex of x^(1/x) atx1; defininganalyticgerm exp(log(1+t)/(1+t)) andStirlingtransform exactintegerfoothold. Continuingfunctionargument t not derivativeindex. Candidatebranchcut/Mellin coefficientmechanism requiresholomorphy,targetdomain andn0normalizationproof; deferred,noFi.')
put([8406],'Unlabeled graphcount byvertices/edges triangle, exactpair-group determinantBurnside GF givesfixedrowfoothold. Variable rowlengthn(n-1)/2+1 andflattenedindex needselectedinverse-coordinatekernel; fixedvertex/edgeGFparameter notindex. Bounded unresolved, actualoffset1 first1retained.')
put([8407],'Minimaldiameter ofadmissible k-tuple residuepatterns, notactual consecutiveprime gaps. Exactfinitecoveringavoidance predicate forprimes<=k isfoothold; conjecturalboundsandprimeexistence notassumed. Next certifiedadmissible-pattern count/selectedminimuminverse includinga1=0, bounded unresolved.')
put([8408,8409,8410,8411],'Theta/modularFourier coefficients forLeech/BarnesWall/Eisenstein/directE8sum, actualorigin1. Exactmodular/sigma/Ramanujan combinations areintegerfootholds butq/modularparameter continuation notcoefficientindex. Next selectedRademacher/Mellin coefficientkernel includingoriginexception andlowvanishingterms, bounded unresolved; fullprimarypublications unassessed, no noveltyclaim.')
pending +=[8403];candidates +=[8405]
x=s.symbols('x');v=json.load(open(R/'ball-handlers.json'))
for n in [8417,8419,8421]:
 ls=(R/'sources'/f'A{n:06}.seq').read_text().splitlines();fs=' '.join(l[11:] for l in ls if l.startswith('%F'));f=re.findall(r'G.f.:?\s*(.*?)(?=G.f.:|$)',fs)[-1].split('. -')[0].split('. [')[0].split('. (End)')[0].split('. a(')[0].split('. E.g.f.')[0].split('. Sum')[0].split('. First')[0].rstrip('.').strip();g=s.cancel(s.sympify(f.replace('^','**'),locals={'x':x}));num,den=s.fraction(g);d=s.degree(den,x);p=s.expand(s.cancel(g*(1-x)**d));assert p.is_polynomial(x) and s.degree(p,x)<d;v[str(n)]={'d':int(d),'coefficients':[int(p.coeff(x,j)) for j in range(d)],'gf':f}
(R/'ball-handlers.json').write_text(json.dumps(v,indent=2))
for f,v in [('notes.json',notes),('pending.json',sorted(set(pending))),('candidates.json',sorted(set(candidates)))]: (R/f).write_text(json.dumps(v,indent=2))
