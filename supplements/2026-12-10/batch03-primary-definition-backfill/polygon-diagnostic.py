from fractions import Fraction as Q
import sympy as s
A=[0,0,-24,864,-14368,146672,-1030216,5289512,-20587766,62176564,-147946110,280112802,-424512212,516373058,-504068274,393649476,-244279626,119050550,-44773540,12722814,-2660520,378184,-22560,-3200,512]
B=[0,0,-24,456,-3592,15264,-38200,57792,-52832,28872,-8968,1248,128]
x=s.symbols('x');den=s.Poly((1-x)**7*(1-2*x)*(1-3*x+x*x)**3*(1-4*x)**4,x);d=[den.nth(i) for i in range(den.degree()+1)];c=[]
for n in range(25):c.append((A[n] if n<len(A) else 0)-sum(d[j]*c[n-j] for j in range(1,min(n,len(d)-1)+1)))
v=[Q(1)]
for n in range(1,25):v.append(v[-1]*(Q(7,2)+n-1)*4/n)
w=[sum(Q((j+1)*(j+2),2)*v[n-j] for j in range(n+1)) for n in range(25)];e=[sum(B[j]*w[n-j] for j in range(min(n,len(B)-1)+1)) for n in range(25)]
literal=[int(c[i]+e[i]) for i in range(25)];corrected=[int(-c[i]+e[i]) for i in range(25)]
