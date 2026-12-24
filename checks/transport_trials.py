"""New independent diagnostics. No imports from the proof certificates."""
from itertools import permutations, combinations
from fractions import Fraction
from collections import Counter
import numpy as np

def must(ok,what):
    if not ok: raise ArithmeticError(what)
orders=list(permutations(range(4)))
def dist(a,b):
    return sum(b.index(i)>b.index(j) for i,j in combinations(a,2))
for k in range(5):
    restricted=[tuple(i for i in p if i<k) for p in orders]
    hist=Counter(dist(a,b) for a in restricted for b in restricted)
    m=Fraction(sum(j*j*v for j,v in hist.items()),576)
    must(m==[0,0,Fraction(1,2),Fraction(19,6),Fraction(67,6)][k],"moment")
    print('restricted',k,'pairs',sum(hist.values()),'second moment',m)
rng=np.random.default_rng(90019)
I=np.eye(2)
X,Y,Z=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
gamma=[np.kron(Z,g) for g in [X,Y,Z]]+[np.kron(X,I)]
ch=gamma[0]@gamma[1]@gamma[2]@gamma[3]
J=np.eye(4)
sites=np.arange(16)
bits=(sites[:,None]>>np.arange(4))&1
P=np.array([[int(i.bit_count()==j) for j in range(4)] for i in range(8)])
P=P/np.linalg.norm(P,axis=0)
def adj(A):return A.conj().swapaxes(-1,-2)
def su(v):
    w=np.linalg.norm(v,axis=-1)
    return np.cos(w)[...,None,None]*I+1j*np.sinc(w/np.pi)[...,None,None]*np.einsum('...k,kij->...ij',v,[X,Y,Z])
def rep(A):
    cube=np.einsum('...ab,...cd,...ef->...acebdf',A,A,A).reshape(A.shape[:-2]+(8,8))
    return P.T@cube@P
def kernel(U,sign):
    D=3*np.eye(256,dtype=complex)
    for i,g in enumerate(gamma):
        T=np.zeros((16,4,16,4),complex)
        T[sites,:,sites^(1<<i),:]=U[:,i]*np.where(bits[:,i],sign[i],1)[:,None,None]
        T=T.reshape(64,64)
        D-=np.kron(T,(J-g)/2)+np.kron(adj(T),(J+g)/2)
    return (D.reshape(64,4,256).transpose(0,2,1)@ch.T).transpose(0,2,1).reshape(256,256)
def norm(A):return np.linalg.svd(A,compute_uv=False)[...,0]
def run(n):
    # Commuting background, independently perturbed links, random gauge.
    a=np.zeros((16,4,3))
    a[:,:,2]=bits*rng.uniform(-np.pi,np.pi,4)
    U=rep(su(a)@su(rng.normal(size=a.shape)*[.0001,.0006,.0013,.0018][n%4]))
    K=rep(su(rng.normal(size=(16,3))))
    Kg=K[:,None]@U@adj(K[sites[:,None]^(1<<np.arange(4))])
    def paths(V):
        # Dynamic programming in order of increasing Hamming support.
        G=np.empty((24,16,4,4),complex)
        G[:,0]=J
        for x in range(1,16):
            i=last[x]
            y=x^(1<<i)
            G[:,x]=G[np.arange(24),y]@V[y,i]
        return G
    G=paths(U)
    M=G.mean(axis=0)
    must(np.max(abs(paths(Kg).mean(axis=0)-K[0]@M@adj(K)))<2e-12,"covariance")
    d=max(norm(U[:,i]@U[sites^(1<<i),j]-U[:,j]@U[sites^(1<<j),i]).max() for i,j in combinations(range(4),2))
    must(0<d<.059,"admitted defect")
    mn=np.linalg.svd(M,compute_uv=False).min()
    must(mn*mn>=1-67*d*d/12-2e-12,"singular value")
    W=U[0]@U[1<<np.arange(4),np.arange(4)]
    must(max(norm(W[i]@W[j]-W[j]@W[i]) for i,j in combinations(range(4),2))<=4*d+1e-12,"wrap")
    S=np.where(bits[...,None,None],W,J)
    sign=1-2*bits[n%16]
    A=kernel(Kg,sign)
    B=kernel(K[0]@S@adj(K[0]),sign)
    must(max(np.max(abs(H-adj(H))) for H in (A,B))<1e-12,"Hermiticity")
    L=np.zeros((16,4,16,4),complex)
    L[sites,:,sites,:]=K[0]@M@adj(K)
    L=np.kron(L.reshape(64,64),J)
    ratio=norm(B@L-L@A)/d
    must(ratio<10.113458,"defect comparison")
    ga,gb=[np.min(abs(np.linalg.eigvalsh(H))) for H in (A,B)]
    must(ga*ga>=1-12*d-1e-10 and gb*gb>=1-4.218*.236-1e-10,"gap")
    return d,mn,ratio,ga,gb
last={x:np.array([next(i for i in reversed(p) if bits[x,i]) for p in orders]) for x in range(1,16)}
results=np.array([run(n) for n in range(1200)])
print('PASS 1200 numerical trials, 75 per spin sign, seed 90019')
for label,col in zip(['defect','sigma_min','residual/defect','original gap','seam gap'],results.T):
    print(label,'range %.8f %.8f'%(min(col),max(col)))
