from pathlib import Path
import json
R=Path(__file__).parent;notes=json.load(open(R/'notes.json'));candidates=json.load(open(R/'candidates.json'));pending=json.load(open(R/'pending.json'))
def put(ns,t):
 for n in ns:notes[str(n)]=t
put([8217,8218,8233,8238],'Exact defining product of consecutive shifted floor factors with modulus4 (ceiling in8238), actualoffset0 and firstfourzeros. Finite residue splitting n=4q+r turns each factor into q+floor((r+j)/4), producing entire polynomialFourier continuation. Structuralall-indexproof from definition, empiricalGFs not proof. Routine, no intrinsicselection.')
put([8269],'Exact binomial transform of (2k)!/2^k gives integral exp(-t)*(1+t²/2)^z on positive halfline. Base>=1, entire by exponentialtail domination with all log derivatives; origin1 and everyinteger follows finite binomial expansion, routine.')
put([8270],'Source finite binomialsum equals z integral exp(-t)*(t²-t)*(1+t²/2)^(z-1) dt. Integration factorialidentity (2k+1)(2k+1)!=Gamma(2k+3)-Gamma(2k+2) provesallactualpositiveindices; base>=1 ensuresentire. n1=1 retained, routine.')
put([8273],'Exact binomialsum gives integral exp(-t)*(1+t²/2)^z dt-1-z integral exp(-t)*t*(1+t)^(z-1)dt. Both entire positivebase>=1 moments; finitebinomial and differentiatedbinomial identities proveallactualn>=1 includinga1=0. Routine.')
put([8271],'Polynomial-coefficient recurrence for Stockhausen performances and asymptotic give structural foothold; recurrence singular atsmalln and one coefficientindex continuation not selected. Next moment/incompletehypergeometric kernel with actualoffset1 a1=0,a2=2; bounded unresolved, no asymptoticidentity.')
put([8272,8274],'Stockhausen total-length exact binomial/factorial-sum relations involve auxiliaryperformance sequence or truncatedsum. Candidate integral/finite-sum continuation needs exact auxiliarynormalization, domain and smallnproof. Proofdeferred, noFi; source author/reference trail only.')
put([8275,8276,8277,8278,8279,8280,8281],'Triangle flattened by rows, signed/reflected Stirling1 or Stirling2, fallingfactorial or Entringer/boustrophedon as specified in identity. Exact bivariate recurrence/polynomial/EGF is foothold, but varying row/column selected by inverse triangular numbers has boundaries. Continuing fixed column, degree orGFvariable is not flattenedaccession index. Tried Gamma/fixedspectral templates; next selected triangular-index kernel preservingrow direction, signedness and offset/initials, bounded unresolved. No arbitrary interpolation.')
put([8261],'Quartz piecewise quadratic residue6 tail has origin2 vsactual1, and residue2 tail14 vsactuala2=12 as explicitlym>0source. Candidatefullinitialnormalization deferred, noFi; no empiricalpolynomialpatch.')
candidates +=[8272,8274,8261];pending=[n for n in pending if n!=8261]
for name,v in [('notes.json',notes),('candidates.json',sorted(set(candidates))),('pending.json',pending)]: (R/name).write_text(json.dumps(v,indent=2))
