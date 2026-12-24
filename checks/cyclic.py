"""Alternate gauge and spin basis. Exact Laurent pairing via Chebyshev recurrence."""
import sympy as s
z,u,x,t=s.symbols("z u x t")
X=s.diag(1,-1)
Y=s.Matrix([[0,1],[1,0]])
I=s.eye(2)
M=s.zeros(8)
B=s.zeros(8)
for i,(a,b) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
    j=(i+1)%4
    r=slice(2*i,2*i+2)
    q=slice(2*j,2*j+2)
    M[r,r]=I/2
    B[r,r]=a*X+b*Y
    M[r,q]=-I*(z if i==3 else 1)/2
    M[q,r]=M[r,q].subs(z,1/z)
    if i<2:
        A=-a*b*X*Y+a*X-b*Y
        h=slice(2*i+4,2*i+6)
        M[r,h]=((1+1/z)*I+(-1)**i*(1-1/z)*A)/4
        M[h,r]=M[r,h].T.subs(z,1/z)
def test(c,d,v):
    P=(-M-v*(c*s.eye(8)+d*B)/1000).charpoly(x).as_expr().expand()
    Q=P.coeff(z,0)
    a,b=2,2-u**2
    residual=P-Q
    for j in range(1,9):
        L=P.coeff(z,j)
        residual-=L*(z**j+z**(-j))
        Q+=L*b
        a,b=b,s.expand((2-u**2)*b-a)
    if s.expand(residual)!=0: raise ArithmeticError("asymmetric Laurent terms")
    Q=Q.expand()
    if v!=u: Q=Q.subs(u**2,v*v-t)
    if v==u and c==500 and d==250:
        target=[u**7*(u+16)/4096,u**5*(u+1)*(u+8)/128,u**4*(u+3)*(3*u+10)/32,
          u**3*(9*u**2+51*u+80)/16,u**2*(65*u**2+328*u+376)/32,u*(u+3)*(9*u+8)/2,2*(u+2)*(3*u+1),4*(u+1),1]
        if s.expand(Q-sum(r*x**j for j,r in enumerate(target)))!=0: raise ArithmeticError("table")
    return all(q>0 for q in s.Poly(Q,x,u if v==u else t,domain=s.QQ).coeffs())
for c,d,v in [(500,250,u),(550,170,u)]+[(534,169,s.Rational(i,1000)) for i in (235,236,237)]:
    if not test(c,d,v): raise ArithmeticError((c,d,v))
if test(500,0,u): raise ArithmeticError("missing spin control")
print("PASS cyclic phase, real spin pair, Laurent recurrence, paper table and deleted-spin control")
