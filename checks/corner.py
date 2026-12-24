"""Symbolic square and independent finite-lattice regression tests. Python 3, NumPy, SymPy."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
import numpy as np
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
    for a,(i,j) in enumerate(V):
        b=V.index((1-i,j)); c=V.index((i,1-j)); d=V.index((1-i,1-j))
        S,T=1-2*i,1-2*j
        A=-S*T*X*Y+S*X-T*Y
        f=link[a,b]*link[b,d]; g=link[a,c]*link[c,d]
        for k,Q in [(a,I/2),(b,-I*link[a,b]/2),(c,-I*link[a,c]/2),
                    (d,(I*(f+g)+A*(f-g))/4)]:
            M[2*a:2*a+2,2*k:2*k+2]=Q
    u2=2-z-1/z
    target=x**4*(x**4-4*x**3+(4-u2/2)*x**2+2*u2*x-u2*(36-u2)/16)
    poly=M.charpoly(x).as_expr()
    require(s.cancel(poly-target)==0,"square determinant")
    require(M.subs(z,1).rank()==2,"flat square rank")
    bad=M.copy()
    bad[0,2]=bad[2,0]=0
    require(bad.subs(z,1).charpoly(x).as_expr()!=s.expand(target.subs(z,1)),"deleted edge")
    print("PASS exact 8x8 Laurent determinant, flat rank, deleted-edge negative control")
    for zz in [1,-1,s.I,(3+4*s.I)/5]:
        mat=np.array(M.subs(z,zz)).astype(complex)
        require(np.max(abs(mat-mat.conj().T))<1e-13,"Hermitian")
        vals=np.linalg.eigvalsh(mat)
        require(np.count_nonzero(vals < -1e-9)==int(zz!=1),"negative count")

def q(y,u):
    return y*y*(y+2)**2-u*u*(y*y/2+2*y+F(9,4))+u**4/16

def certify():
    u=F(2,9)
    for k,sign in [(165210,1),(165204,1),(165203,-1)]:
        y=F(k,10**6)
        require(q(y,u)*sign>0,"bracket")
        print("y =",y,"quartic =",q(y,u),"mass-squared candidate =",1-6*y)
    require(1-6*F(165210,10**6)==F(437,50000),"RC2")
    require(q(F(1,6),F(224,1000))>0,"0.224 compatibility")

def experiments():
    # Symmetric tensor cube in the Hamming-weight basis.
    I=np.eye(2,dtype=complex)
    X,Y,Z=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    gamma=[np.kron(X,G) for G in (X,Y,Z)]+[-np.kron(Y,I)]
    g5=gamma[0]@gamma[1]@gamma[2]@gamma[3]
    W=np.array([[int(j==k.bit_count()) for j in range(4)] for k in range(8)],float)
    W=W/np.linalg.norm(W,axis=0)
    def rep(U): return W.T@np.kron(U,np.kron(U,U))@W
    def rotation(v):
        return np.sqrt(max(0,1-v@v))*I+1j*sum(t*G for t,G in zip(v,[X,Y,Z]))
    tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
    # Near saturation of all six pairwise commutator constraints.
    r=sqrt(np.sin(np.arcsin((2/9)/2)/3)/(2*sqrt(2)/3))*(1-1e-8)
    tests=[np.zeros((4,3)),r*tet,
           np.array([[1,0,0],[.97,.01,0],[.95,0,.01],[.99,.01,.01]]),
           np.eye(4,3)*.18]
    for a,vs in enumerate(tests):
        links=[rep(rotation(v)) for v in vs]
        u=max(np.linalg.norm(A@B-B@A,2) for A,B in combinations(links,2))
        require(u<=2/9,"outside seam bound")
        least=100
        for signs in product([-1,1],repeat=4):
            D=3*np.eye(256,dtype=complex)
            for i,(G,A) in enumerate(zip(gamma,links)):
                T=np.zeros((64,64),complex)
                for x in range(16):
                    y=x^(1<<i)
                    T[4*x:4*x+4,4*y:4*y+4]=signs[i]*A if (x>>i)&1 else np.eye(4)
                D-=np.kron((np.eye(4)-G)/2,T)+np.kron((np.eye(4)+G)/2,T.conj().T)
            H=np.einsum('ij,jkl->ikl',g5,D.reshape(4,64,256)).reshape(256,256)
            require(np.max(abs(H-H.conj().T))<1e-12,"Hermitian full Wilson matrix")
            least=min(least,np.min(abs(np.linalg.eigvalsh(H)))**2)
        require(least>=437/50000-1e-9,"numerical gap failure")
        print("Numerical family",a,"16 spin signs, max defect %.9f min gap squared %.9f"%(u,least))

if __name__=='__main__':
    square()
    certify()
    experiments()
