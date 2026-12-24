"""Spin multipliers on each corner, exact PSD checks. Python 3, SymPy."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
import sympy as s

def require(test, label):
    if not test: raise ValueError(label)

def square():
    # Oriented positive links 0->1, 1->2, 3->2, 0->3.
    # Assign the final nontrivial phase to 1->2 instead of the 3->0 side.
    z,x=s.symbols('z x')
    X=s.Matrix([[0,1],[1,0]])
    Y=s.Matrix([[0,-s.I],[s.I,0]])
    I=s.eye(2)
    V=[(0,0),(1,0),(1,1),(0,1)]
    link={(0,1):1,(1,2):z,(3,2):1,(0,3):1}
    link.update({(b,a):s.S.One/w for (a,b),w in link.items()})
    M=s.zeros(8)
    B=s.zeros(8)
    for a,(i,j) in enumerate(V):
        b=V.index((1-i,j)); c=V.index((i,1-j)); d=V.index((1-i,1-j))
        S,T=1-2*i,1-2*j
        B[2*a:2*a+2,2*a:2*a+2]=S*X+T*Y
        A=-S*T*X*Y+S*X-T*Y
        f=link[a,b]*link[b,d]; g=link[a,c]*link[c,d]
        for k,Q in [(a,I/2),(b,-I*link[a,b]/2),(c,-I*link[a,c]/2),
                    (d,(I*(f+g)+A*(f-g))/4)]:
            M[2*a:2*a+2,2*k:2*k+2]=Q


    u,t=s.symbols('u t')
    for cc,dd,cap in [(500,250,u),(550,170,u),(534,169,s.Rational(235,1000)),(534,169,s.Rational(236,1000)),(534,169,s.Rational(237,1000))]:
        require(cc**2>2*dd**2,"multiplier sign")
        m=M+cap*(cc*s.eye(8)+dd*B)/1000
        p=(-m).charpoly(x).as_expr().expand()
        relation=z**2+(u**2-2)*z+1
        reduced=s.rem(s.expand(z**4*p),relation,z)
        zz=s.rem(z**4,relation,z)
        P=s.cancel(reduced.coeff(z,0)/zz.coeff(z,0))
        require(s.expand(reduced-zz*P)==0,"reduction")
        if cap!=u:
            P=P.expand().subs(u**2,cap**2-t)
            require(u not in P.free_symbols,"odd defect dependence")
        var=u if cap==u else t
        C=s.Poly(P,x,var,domain=s.QQ)
        require(all(a>0 for a in C.coeffs()),"coefficient test")
        print('PASS',cc,dd,cap,len(C.coeffs()),'positive coefficients')
        print(s.factor(P.subs(x,0)))
    require(F(543,1000)**2<1-12*F(47,800),"original gap")
    require(F(93,1000)**2<1-6*F(703,1000)*F(235,1000),"seam gap")
    require(F(636,1000)>F(10743,1000)*F(47,800),"interpolation")
    print("PASS cutoff 47/800 with 10.743")
square()
