"""Exact primal and dual certificates for the ordered directed Young estimate."""
from fractions import Fraction as Q
from math import isqrt

S=100000000
R=[343931300,29075574,39150089,344454400,323724391,29031419,258163951,43699422,219776591,30890474,44193196,45500751,54365959,64413435,402976958,366095510,305096252,24815315,326869164,260729211,51211634,238139290,27315276,350865270,49706973,41992231,53645688,249024829,72121482,243957798,227475986,32776542,49262306,40990696,225352175,59960040,71800069,192391018,43960684,59249417,71937092,51977478,61470504,71409758,82614585]
M=[0,606238,503643,5957527,371630,4409344,3894587,18811536,164516,2671577,2204937,12504267,1531373,9114030,7924141,29330655]
C=[[0,0,0,0],[0,-64724554,-57986397,-49480398],[0,0,-74734048,-66444127],[0,9362937,-74256235,-66320034],[0,0,0,-100000000],[0,-46186691,13746422,-87623201],[0,0,15698558,-98760089],[0,15932025,33007828,-93041140],[0,-1,0,0],[0,-66553306,-68629443,29336954],[0,0,-84248317,53872264],[0,23649721,-81858898,52343208],[0,0,0,100000000],[0,-52981470,37488648,76076047],[0,0,46042517,88769851],[0,25803867,52039310,81400679]]
def require(b):
    if not b: raise ValueError("certificate rejected")

def paths():
    for x in range(16):
        for i in range(4):
            y=x^(1<<i)
            p=[j for j in range(4) if x&(1<<j)]+[i]
            q=([i,i] if x&(1<<i) else [])+[j for j in range(4) if y&(1<<j)]
            w=0
            for j,t in enumerate(q):
                k=p.index(t,j)
                while k>j:
                    require(p[k-1]!=p[k])
                    p[k],p[k-1]=p[k-1],p[k]
                    k-=1
                    w+=1
            require(p==q and w==(x>>(i+1)).bit_count()+2*((x>>i)&1)*(x%(1<<i)).bit_count())
            yield x,i,y,w
edges=list(paths())
def primal(weights,cap):
    require(len(edges)==64 and len(weights)==45 and min(weights)>0)
    z=iter(weights)
    A=[[Q(0)]*4 for _ in range(16)]
    B=[[Q(0)]*4 for _ in range(16)]
    for x,i,y,w in edges:
        if w:
            t=Q(next(z),S)
            A[x][i]+=w*t
            B[y][i]+=w/t
    require(next(z,None) is None)
    for a,b in zip(A,B):
        gap=2*cap-sum(a)-sum(b)
        require(gap>0 and gap**2>sum((s-t)**2 for s,t in zip(a,b)))
def dual(m,c):
    require(len(m)==len(c)==16 and min(m)>=0 and sum(m)>0)
    require(all(len(row)==4 and sum(n*n for n in row)<=S*S for row in c))
    v=sum(w*isqrt(m[x]*m[y]*(S+c[x][i])*(S-c[y][i])) for x,i,y,w in edges)
    require(Q(v,sum(m)*S)>Q(10741687,10**6))
def main():
    hi=Q(10741688,10**6)
    primal(R,hi)
    dual(M,C)
    for f,args in [(primal,(R[:-1],hi)),(primal,([0]+R[1:],hi)),(primal,([S]*45,hi)),(primal,(R,10)),(dual,(M,[[S]*4]+C[1:]))]:
        try: f(*args)
        except ValueError: continue
        raise ValueError("negative control missed")
    print("PASS ordered gauge: 64 directed links, 45 weights, 16 site tests, five negative controls")
    print("Directed Young optimum strictly inside (10.741687,10.741688)")
if __name__=='__main__': main()
