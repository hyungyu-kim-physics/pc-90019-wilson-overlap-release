"""Adapted RC2 finite checks. The released certificate preserves the historical inputs."""
import sympy as S
z,x=S.symbols('z x')
I=S.eye(2)
X=S.Matrix([[0,1],[1,0]])
Y=S.Matrix([[0,-S.I],[S.I,0]])
H=S.eye(8)/2
def pair(j,k,B):
 H[2*j:2*j+2,2*k:2*k+2]=B
 H[2*k:2*k+2,2*j:2*j+2]=B.conjugate().T.subs(S.conjugate(z),1/z)
for j,t in enumerate([1,1,1,z]):pair(j,(j+1)%4,-t*I/2)
A=-X*Y+X-Y
B=X*Y-X-Y
pair(0,2,(I+A+(I-A)/z)/4)
pair(1,3,(I-B+(I+B)/z)/4)
r=2-z-1/z
p=x**4-4*x**3+(4-r/2)*x**2+2*r*x-r*(36-r)/16
if S.cancel(H.charpoly(x).as_expr()-x**4*p) != 0:
    raise ArithmeticError("corner determinant")
print("PASS symbolic corner determinant")
from fractions import Fraction as F
def check(ok):
    if not ok: raise ValueError("certificate failure")
V=(1,18959,15388,51487,11721,42390,37031,81722,8221,35261,29917,70528,23529,59137,51975,100000)
directed_weights = [34393,2908,3915,34446,32372,2903,25816,4370,21978,3089,4419,4550,5437,6441,40298,36610,30510,2482,32687,26073,5121,23814,2732,35086,4971,4199,5365,24902,7212,24396,22748,3278,4926,4099,22535,5996,7180,19239,4396,5925,7194,5198,6147,7141,8261]
if len(directed_weights) != 45:
    raise ValueError("directed weight count")
def links(K,old):
    N = iter(directed_weights)
    P=[[F(0)]*4 for _ in V]
    M=[[F(0)]*4 for _ in V]
    for j in range(16):
        for i in range(4):
            k=j^(1<<i)
            w=(j>>(i+1)).bit_count()+2*((j>>i)&1)*(j%(1<<i)).bit_count()
            if not w:continue
            t=F(V[k],V[j]) if old else F(next(N),10000)
            check(t>0)
            P[j][i]=w*t
            M[k][i]=w/t
    for a,b in zip(P,M):
        d=2*K-sum(a)-sum(b)
        check(d>0 and d*d>sum((u-v)**2 for u,v in zip(a,b)))
    if not old:
        check(next(N,None) is None)
    print("PASS 16 sites",K)
links(F('10.8'),True)
links(F('10.743'),False)

# Exact endpoint comparison. h = 0 is the uniform test.
def test(e,y,K,h):
    e,y,K,h=map(F,(e,y,K,h))
    z=16*e*e
    check(0<z<1 and 0<y<F(1,6))
    poly=y**4+4*y**3+(4-z/2)*y*y-2*z*y-z*(36-z)/16
    check(poly>0)
    check(F('1.41422')**2>2)
    a=max(h*h,1-6*F('2.41422')*e)
    b=1-6*y
    d=(K*e)**2-a-b
    check(d<0 or d*d<4*a*b)
    print("PASS e, y, K, floor, gap squared, polynomial:",e,y,K,h,b,poly)
test('.05492','.16334','10.8','0')
test('.05495','.16342','10.743','0')
test('1/18','.16521','10.8','.507')
test('.056','.16652','10.743','.573')
