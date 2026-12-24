"""Independent diagnostic. Python 3, NumPy. No input data."""
import numpy as np
from itertools import combinations,permutations
from fractions import Fraction as F
rng=np.random.default_rng(90019)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
g=[np.kron(Z,s) for s in [X,Y,Z]]+[np.kron(X,I)]
def check(c):
    if not c:raise ArithmeticError
def op(a):return np.linalg.norm(a,2)
ratios=[]
for n in [2,3,5]:
 for trial in range(400):
    mats=[]
    for i in range(4):
        A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        lam,V=np.linalg.eigh(A+A.conj().T)
        T=(V*np.exp(1j*lam*10**rng.uniform(-4,-1)))@V.conj().T
        if trial%3: T=T@np.diag(np.exp(1j*rng.uniform(-3,3,n)))
        if trial%2 and i>=2:T=np.eye(n)
        mats.append(T)
    S=sum(op(a@b-b@a) for a,b in combinations(mats,2))
    D=3*np.eye(4*n,dtype=complex)
    for G,T in zip(g,mats):
        D-=np.kron(np.eye(4),(T+T.conj().T)/2)-np.kron(G,(T-T.conj().T)/2)
    loss=1-np.linalg.svd(D,compute_uv=False)[-1]**2
    check(loss<=2*S+1e-11)
    ratios.append(loss/S)
print('1200 numerical cases. Max loss / commutator sum',max(ratios))
orders=list(permutations(range(4)))
for k in range(5):
    v=sum(sum((p.index(i)-p.index(j))*(q.index(i)-q.index(j))<0 for i,j in combinations(range(k),2))**2 for p in orders for q in orders)
    check(F(v,576)==[0,0,F(1,2),F(19,6),F(67,6)][k])
for x in range(16):
    a=b=0
    for i in range(4):
        def coefficients(j):
            bit=j>>i&1
            w=F(sum(sum(1 if p.index(l)>p.index(i) else 2*bit for l in range(4) if l!=i and (j>>l)&1) for p in orders),24)
            if not w:return 0,0
            k=j.bit_count()
            r=F(([414789228,267109309,229474108],[40336266,59754737,70072510])[bit][k-1-bit],10**8)
            return w*r,w/r
        P=coefficients(x)[0]
        M=coefficients(x^(1<<i))[1]
        a+=P+M
        b+=(P-M)**2
    d=2*F('10.113458')-a
    check(d>0 and d*d>b)
print('PASS pairwise path moments and all-site averaged transport')
