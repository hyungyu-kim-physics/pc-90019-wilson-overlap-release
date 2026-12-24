"""Exact order averaging and directed Young tests on the binary torus."""
from fractions import Fraction as Q
from itertools import permutations
def require(p):
    if not p: raise ValueError("order certificate failed")
def main():
    orders=list(permutations(range(4)))
    ratios=[[0,414789228,267109309,229474108,0],[0,0,40336266,59754737,70072510]]
    A=[[Q(0)]*4 for _ in range(16)]
    B=[[Q(0)]*4 for _ in range(16)]
    for x in range(16):
        k=x.bit_count()
        for i in range(4):
            y=x^(1<<i)
            a=x>>i&1
            W=Q((k-a)*(1+2*a),2)
            def count(o):
                return sum((x>>j&1)*(1 if o.index(j)>o.index(i) else 2*a) for j in o if j!=i)
            require(sum(map(count,orders))==24*W)
            if W:
                r=Q(ratios[a][k],10**8)
                require(r>0)
                A[x][i]=W*r
                B[y][i]=W/r
    for a,b in zip(A,B):
        s=2*Q(10113458,1000000)-sum(a)-sum(b)
        require(s>0 and s*s>sum((u-v)**2 for u,v in zip(a,b)))
    for k in range(5):
        q=Q(sum(sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))**2 for p in orders),24)
        require(q<=Q(67,6))
        print('k =',k,'mean squared inversions =',q)
    print("PASS order-averaged comparison < 10.113458 per unit of defect (nonzero defect).")
if __name__=='__main__':main()
