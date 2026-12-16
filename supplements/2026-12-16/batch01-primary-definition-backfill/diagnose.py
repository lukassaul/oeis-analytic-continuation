from pathlib import Path
import json,time
import sympy as s
R=Path(__file__).parent;t=time.perf_counter();x=s.symbols('x')
def terms(a):
 r=(R/'sources'/(a+'.seq')).read_text();return [int(v) for l in r.splitlines() if l[:2] in ['%S','%T','%U'] for v in l[11:].split(',') if v]
f=x**2*(1-6*x+11*x**2-4*x**3)/(1-4*x)**2-4*x**4/(1-4*x)**s.Rational(3,2)
g=s.series(f,x,0,10).removeO();planar=[int(g.coeff(x,n)) for n in range(2,10)];strict=[0,16,180,2076,24320,283800,3271452,37122924];pred=[a+3*b for a,b in zip(strict,planar)];actual=terms('A006783');assert pred==actual
lev=[389,433,563,571,643,709,997,1061,1171,1483,1531,1567,1613,1621,1627,1693,1873,1907,1913,1933,2027,2029,2081,2089,2251,2293,2333,2381,2593,2609,2617,2677,2797,2837,2843,2861,2953,2963,3019,3089,3271,3463,3583,3701,3779,3911,3943,3967,4027,4093,4139,4217,4253,4357,4481,4547,4787,4799,4951,5003];assert lev==terms('A006476')
z=dict(tests=[dict(oeis='A006783',actual=actual,predicted=pred,strict_3d_table=strict,planar_GF_coefficients=planar,scope='Primary table plus planar-GF consistency, not independent enumeration or all-index proof'),dict(oeis='A006476',actual=lev,predicted=terms('A006476'),scope='Primary table transcription comparison, not completeness or L-value certification')],exact_comparisons=68,verification_seconds=time.perf_counter()-t,samples_are_not_proof=True)
(R/'diagnostics.json').write_text(json.dumps(z,indent=2)+'\n');print({'comparisons':68,'seconds':z['verification_seconds']})
