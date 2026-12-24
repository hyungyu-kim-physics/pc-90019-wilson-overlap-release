# Selected commands with line breaks restored

These 19 views repeat original excerpts. They add no records. An empty block is an empty recorded output. See [limitations](limitations.md) for missing terminal results.

## young 2 · shell sample

[2026-12-24T09:16:17,756771728+00:00](original/young.jsonl#L2)

~~~~text
cat > young_opt.py <<'PY'
import numpy as np
from scipy.optimize import minimize
for sym in (False,True):
 edges=[]
 for x in range(16):
  for i in range(4):
   y=x^(1<<i);l=(x%(1<<i)).bit_count();r=(x>>(i+1)).bit_count()
   if sym:l=r=(l+r)/2
   w=r+2*((x>>i)&1)*l
   if w:edges.append((x,i,y,w))
 X,I,Y,W=map(np.array,zip(*edges));j=np.arange(len(X))
 def ph(t):
  A=np.zeros((16,4));B=A.copy()
  A[X,I]=W*np.exp(t[:-1]);B[Y,I]=W*np.exp(-t[:-1])
  return A,B
 def f(t):
  A,B=ph(t)
  return t[-1]-.5*((A+B).sum(1)+np.linalg.norm(A-B,axis=1))
 def df(t):
  A,B=ph(t);C=(A-B)/np.maximum(1e-16,np.linalg.norm(A-B,axis=1)[:,None]);g=np.zeros((16,len(t)));g[:,-1]=1
  g[X,j]=-.5*(A*(1+C))[X,I];g[Y,j]=.5*(B*(1-C))[Y,I]
  return g
 t=minimize(lambda t:t[-1],np.r_[np.zeros(len(X)),15],jac=lambda t:np.r_[np.zeros(len(X)),1],constraints={'type':'ineq','fun':f,'jac':df},method='SLSQP',options={'ftol':1e-13,'maxiter':200})
 print(t.success,t.fun,f(t.x));print(list(np.round(np.exp(t.x[:-1])*1e8).astype(int).tolist()))
 print(list(np.round(t.multipliers*1e8).astype(int).tolist()))
 print(np.round(np.exp(t.x[:-1]),5))
PY
OPENBLAS_NUM_THREADS=1 python young_opt.py
~~~~

Recorded output

~~~~text
2026-12-24T09:16:17,756771728+00:00
False 10.74168720737812 [ 1.07416872e+01  0.00000000e+00 -1.77635684e-15  0.00000000e+00
  0.00000000e+00  0.00000000e+00  0.00000000e+00 -3.55271368e-15
 -2.41584530e-13  0.00000000e+00  0.00000000e+00 -3.55271368e-15
 -1.77635684e-15  0.00000000e+00  0.00000000e+00  1.77635684e-15]
[343931300, 29075574, 39150089, 344454400, 323724391, 29031419, 258163951, 43699422, 219776591, 30890474, 44193196, 45500751, 54365959, 64413435, 402976958, 366095510, 305096252, 24815315, 326869164, 260729211, 51211634, 238139290, 27315276, 350865270, 49706973, 41992231, 53645688, 249024829, 72121482, 243957798, 227475986, 32776542, 49262306, 40990696, 225352175, 59960040, 71800069, 192391018, 43960684, 59249417, 71937092, 51977478, 61470504, 71409758, 82614585]
[0, 606238, 503643, 5957527, 371630, 4409344, 3894587, 18811536, 164516, 2671577, 2204937, 12504267, 1531373, 9114030, 7924141, 29330655]
[3.43931 0.29076 0.3915  3.44454 3.23724 0.29031 2.58164 0.43699 2.19777
 0.3089  0.44193 0.45501 0.54366 0.64413 4.02977 3.66096 3.05096 0.24815
 3.26869 2.60729 0.51212 2.38139 0.27315 3.50865 0.49707 0.41992 0.53646
 2.49025 0.72121 2.43958 2.27476 0.32777 0.49262 0.40991 2.25352 0.5996
 0.718   1.92391 0.43961 0.59249 0.71937 0.51977 0.61471 0.7141  0.82615]
True 10.113457356298419 [ 1.01134574e+01 -1.77635684e-15  0.00000000e+00 -1.77635684e-15
 -3.55271368e-15  0.00000000e+00 -1.77635684e-15 -1.77635684e-15
  0.00000000e+00 -1.77635684e-15 -1.77635684e-15 -1.77635684e-15
 -3.55271368e-15  1.77635684e-15  0.00000000e+00 -1.77635684e-15]
[414789228, 414789228, 414789228, 414789228, 414789228, 414789228, 40336266, 40336266, 267109309, 267109309, 414789228, 414789228, 414789228, 40336266, 267109309, 40336266, 267109309, 267109309, 40336266, 40336266, 267109309, 59754737, 59754737, 59754737, 229474108, 414789228, 414789228, 414789228, 40336266, 267109309, 267109309, 40336266, 267109309, 40336266, 267109309, 40336266, 59754737, 59754737, 229474108, 59754737, 267109309, 267109309, 40336266, 40336266, 59754737, 229474108, 59754737, 59754737, 229474108, 59754737, 59754737, 59754737, 70072510, 70072510, 70072510, 70072510]
[0, 411040, 411040, 3486943, 411040, 3486943, 3486943, 12088960, 411040, 3486943, 3486943, 12088960, 3486943, 12088960, 12088960, 29078343]
[4.14789 4.14789 4.14789 4.14789 4.14789 4.14789 0.40336 0.40336 2.67109
 2.67109 4.14789 4.14789 4.14789 0.40336 2.67109 0.40336 2.67109 2.67109
 0.40336 0.40336 2.67109 0.59755 0.59755 0.59755 2.29474 4.14789 4.14789
 4.14789 0.40336 2.67109 2.67109 0.40336 2.67109 0.40336 2.67109 0.40336
 0.59755 0.59755 2.29474 0.59755 2.67109 2.67109 0.40336 0.40336 0.59755
 2.29474 0.59755 0.59755 2.29474 0.59755 0.59755 0.59755 0.70073 0.70073
 0.70073 0.70073]

~~~~

## young 3 · shell sample

[2026-12-24T09:16:47,904950456+00:00](original/young.jsonl#L3)

~~~~text
sed -i '/ print(np.round(np.exp/a\ if not sym:\n  A,B=ph(t.x);C=(A-B)/np.maximum(1e-16,np.linalg.norm(A-B,axis=1)[:,None]);mu=t.multipliers\n  for j0 in np.nonzero(X==8)[0]:\n   i,y=I[j0],Y[j0];C[8,i]=mu[y]*(1-C[y,i])/mu[8]/np.exp(2*t.x[j0])-1\n  print(C,np.linalg.norm(C,axis=1));print((C*1e8).astype(int).tolist());print(sum(W*np.sqrt(mu[X]*mu[Y]*(1+C[X,I])*(1-C[Y,I]))))' young_opt.py
OPENBLAS_NUM_THREADS=1 python young_opt.py | sed -n '13,33p'
~~~~

Recorded output

~~~~text
2026-12-24T09:16:47,904950456+00:00
 [ 0.00000000e+00 -6.47245542e-01 -5.79863971e-01 -4.94803984e-01]
 [ 0.00000000e+00  0.00000000e+00 -7.47340482e-01 -6.64441272e-01]
 [ 0.00000000e+00  9.36293778e-02 -7.42562352e-01 -6.63200342e-01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00 -1.00000000e+00]
 [ 0.00000000e+00 -4.61866919e-01  1.37464221e-01 -8.76232011e-01]
 [ 4.73255678e-16  0.00000000e+00  1.56985583e-01 -9.87600894e-01]
 [ 8.53379060e-17  1.59320258e-01  3.30078282e-01 -9.30411405e-01]
 [ 3.72195008e-09 -1.07652757e-08  9.01232733e-09  0.00000000e+00]
 [-3.42644610e-15 -6.65533066e-01 -6.86294434e-01  2.93369541e-01]
 [ 4.33172269e-15  1.35366334e-15 -8.42483179e-01  5.38722650e-01]
 [ 2.61872133e-16  2.36497213e-01 -8.18588984e-01  5.23432082e-01]
 [ 0.00000000e+00 -2.70443621e-15  4.28202400e-15  1.00000000e+00]
 [-2.94085300e-17 -5.29814703e-01  3.74886486e-01  7.60760477e-01]
 [ 2.74001438e-16 -1.37000719e-16  4.60425171e-01  8.87698520e-01]
 [ 3.64636615e-17  2.58038676e-01  5.20393108e-01  8.14006791e-01]] [0.00000000e+00 1.00000000e+00 1.00000000e+00 1.00000000e+00
 1.00000000e+00 1.00000000e+00 1.00000000e+00 1.00000000e+00
 1.45246727e-08 1.00000000e+00 1.00000000e+00 1.00000000e+00
 1.00000000e+00 1.00000000e+00 1.00000000e+00 1.00000000e+00]
[[0, 0, 0, 0], [0, -64724554, -57986397, -49480398], [0, 0, -74734048, -66444127], [0, 9362937, -74256235, -66320034], [0, 0, 0, -100000000], [0, -46186691, 13746422, -87623201], [0, 0, 15698558, -98760089], [0, 15932025, 33007828, -93041140], [0, -1, 0, 0], [0, -66553306, -68629443, 29336954], [0, 0, -84248317, 53872264], [0, 23649721, -81858898, 52343208], [0, 0, 0, 100000000], [0, -52981470, 37488648, 76076047], [0, 0, 46042517, 88769851], [0, 25803867, 52039310, 81400679]]
10.741687207378131
True 10.113457356298419 [ 1.01134574e+01 -1.77635684e-15  0.00000000e+00 -1.77635684e-15

~~~~

## revision 1 · s0 · shell

[2026-12-24T09:16:58.515Z](original/revision.jsonl#L1)

~~~~text
cat > explore.py <<'PY'
import numpy as np
from scipy.optimize import minimize_scalar
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);I=np.eye(2)
def mat(u):
 z=np.exp(2j*np.arcsin(u/2));M=np.eye(8,dtype=complex)/4;D=np.zeros_like(M)
 for i,(s,t) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  a=slice(2*i,2*i+2);j=(i+1)%4;b=slice(2*j,2*j+2)
  M[a,b]=-I*(z if i==3 else 1)/2
  D[a,a]=s*X+t*Y
  if i<2:
   A=-s*t*X@Y+s*X-t*Y
   M[a,2*i+4:2*i+6]=((1+1/z)*I+(-1)**i*(1-1/z)*A)/4
 return M+M.conj().T,D
for u in [.00001,.1,2/9,.3]:
 M,D=mat(u)
 f=lambda d:-np.linalg.eigvalsh(M/u+d*D)[0]+abs(d)
 r=minimize_scalar(f);print(u,f(0),r.x,r.fun)
PY
python explore.py; ls -la |head -25
~~~~

Recorded output

~~~~text
1e-05 0.7499996875116575 0.1616126504134282 0.7133878599384729
0.1 0.7469507659595989 0.16490046838443878 0.7085749179136263
0.2222222222222222 0.7434164902525688 0.16886116049481736 0.702847075210474
0.3 0.741268431587869 0.1713561186164505 0.6992781027692899
[inventory removed]
~~~~

## young 4 · shell sample

[2026-12-24T09:17:17,218558243+00:00](original/young.jsonl#L4)

~~~~text
cat > young.py <<'PY'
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
PY
python -I -B young.py
~~~~

Recorded output

~~~~text
2026-12-24T09:17:17,218558243+00:00
PASS ordered gauge: 64 directed links, 45 weights, 16 site tests, five negative controls
Directed Young optimum strictly inside (10.741687,10.741688)

~~~~

## revision 2 · s1 · shell

[2026-12-24T09:17:18.274Z](original/revision.jsonl#L2)

~~~~text
head -42 corner.py; cat young_opt.py; python - <<'PY'
exec(open('explore.py').read().split('for u in')[0])
for d in [.16,.17,.2,.24,.25,.27,.3,.32,.35,.375,.4]:
 print(d,[-np.linalg.eigvalsh(mat(u)[0]/u+d*mat(u)[1])[0] for u in [1e-6,.25,1,2]])
PY
~~~~

Recorded output

~~~~text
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
import numpy as np
from scipy.optimize import minimize
for sym in (False,True):
 edges=[]
 for x in range(16):
  for i in range(4):
   y=x^(1<<i);l=(x%(1<<i)).bit_count();r=(x>>(i+1)).bit_count()
   if sym:l=r=(l+r)/2
   w=r+2*((x>>i)&1)*l
   if w:edges.append((x,i,y,w))
 X,I,Y,W=map(np.array,zip(*edges));j=np.arange(len(X))
 def ph(t):
  A=np.zeros((16,4));B=A.copy()
  A[X,I]=W*np.exp(t[:-1]);B[Y,I]=W*np.exp(-t[:-1])
  return A,B
 def f(t):
  A,B=ph(t)
  return t[-1]-.5*((A+B).sum(1)+np.linalg.norm(A-B,axis=1))
 def df(t):
  A,B=ph(t);C=(A-B)/np.maximum(1e-16,np.linalg.norm(A-B,axis=1)[:,None]);g=np.zeros((16,len(t)));g[:,-1]=1
  g[X,j]=-.5*(A*(1+C))[X,I];g[Y,j]=.5*(B*(1-C))[Y,I]
  return g
 t=minimize(lambda t:t[-1],np.r_[np.zeros(len(X)),15],jac=lambda t:np.r_[np.zeros(len(X)),1],constraints={'type':'ineq','fun':f,'jac':df},method='SLSQP',options={'ftol':1e-13,'maxiter':200})
 print(t.success,t.fun,f(t.x));print(list(np.round(np.exp(t.x[:-1])*1e8).astype(int).tolist()))
 print(list(np.round(t.multipliers*1e8).astype(int).tolist()))
 print(np.round(np.exp(t.x[:-1]),5))
 if not sym:
  A,B=ph(t.x);C=(A-B)/np.maximum(1e-16,np.linalg.norm(A-B,axis=1)[:,None]);mu=t.multipliers
  for j0 in np.nonzero(X==8)[0]:
   i,y=I[j0],Y[j0];C[8,i]=mu[y]*(1-C[y,i])/mu[8]/np.exp(2*t.x[j0])-1
  print(C,np.linalg.norm(C,axis=1));print((C*1e8).astype(int).tolist());print(sum(W*np.sqrt(mu[X]*mu[Y]*(1+C[X,I])*(1-C[Y,I]))))
0.16 [np.float64(0.5533955792485911), np.float64(0.5418454078207392), np.float64(0.5124183691698572), np.float64(0.4808326112068523)]
0.17 [np.float64(0.5435971026935729), np.float64(0.5315663966818681), np.float64(0.5006250383913777), np.float64(0.46669047558312143)]
0.2 [np.float64(0.5186140096293549), np.float64(0.505031964375677), np.float64(0.46873869985930977), np.float64(0.4242640687119283)]
0.24 [np.float64(0.5007973941116157), np.float64(0.48568291410285336), np.float64(0.4430804411977444), np.float64(0.3676955262170047)]
0.25 [np.float64(0.499999937410278), np.float64(0.48480513347111415), np.float64(0.44183174699474), np.float64(0.3535533905932739)]
0.27 [np.float64(0.5031599946817294), np.float64(0.48827673518169507), np.float64(0.4467156758049028), np.float64(0.381837661840736)]
0.3 [np.float64(0.5186140097603794), np.float64(0.505031964375676), np.float64(0.46873869985930994), np.float64(0.4242640687119286)]
0.32 [np.float64(0.5344521348249492), np.float64(0.5219151560242522), np.float64(0.48931250877007126), np.float64(0.4525483399593903)]
0.35 [np.float64(0.5637458140902092), np.float64(0.5526454591428154), np.float64(0.5245876697279371), np.float64(0.49497474683058323)]
0.375 [np.float64(0.591506308216523), np.float64(0.5813888979442784), np.float64(0.5561862178478972), np.float64(0.5303300858899105)]
0.4 [np.float64(0.6212214055982085), np.float64(0.611900470630128), np.float64(0.5888978915547394), np.float64(0.565685424949238)]

~~~~

## young 5 · shell sample

[2026-12-24T09:17:46,356256398+00:00](original/young.jsonl#L5)

~~~~text
cat > young.md <<'EOF'
# Binary path comparison and a dual obstruction

Take coordinate 0 as the least significant bit. Let p(x) list the occupied bits increasingly, viewed as a path from the origin. Write y=x xor 2^i. In the gauge given by these transports, compare the word p(x)i to p(y) for x_i=0 and to ii p(y) for x_i=1. Commuting the new letter i through the later occupied directions, then the doubled i through all earlier occupied directions on a wrap, requires

    w_xi = sum_{j>i} x_j + 2 x_i sum_{j<i} x_j

adjacent swaps. Each costs at most the represented plaquette defect δ by multiplication on both sides by unitaries. On wrapping, the origin's ii loop is exactly the seam holonomy. The common scalar spin sign does not affect the estimate. young.py explicitly transforms the 64 words, checks the count on each and uses the 45 positive entries in increasing (x,i) order.

The directed positive link contributes the forward block −γ₅Π_i^- Δ_xi and its adjoint, with Π_i^±=(1±γ_i)/2. The two positive links across one binary edge are distinct. Since γ₅ swaps projections and the link difference commutes with spin, the absolute quadratic form for this term is at most

    δ w_xi [ r_xi ||Π_i^+ ψ_x||² + ||Π_i^- ψ_y||²/r_xi ].

Each positive r_xi is independent. For zero cost use r=1. Define A_xi=w_xi r_xi and B_yi=w_xi/r_xi. At site x the Clifford sum has upper eigenvalue

    F_x(r) = [ Σ_i(A_xi+B_xi) + ||A_x−B_x||₂ ] / 2.

This follows by squaring the traceless part. The norm estimate follows from Hermiticity. The 45 integers R in young.py divided by S=10^8 give max F_x < 10.741688 by exact squaring after checking signs.

For a lower certificate on the best such scalar Young estimate, use μ=M/sum M and c_x=C_x/S from young.py. Each c_x has norm at most one. Replace the norm by c_x·(A_x−B_x), average using μ and apply AM–GM to each directed link. Thus for all r,

    max F_x(r) >= Σ_{x,i} w_xi sqrt(μ_x μ_y (1+c_xi)(1−c_yi)) > 10.741687.

Integer square-root floors certify the strict lower inequality. This brackets the infimum within 10^−6 and rules out substantial improvement by scalar directed weights for these particular envelopes. Every global permutation of the coordinate order simply relabels the same problem. The dual estimate places no lower bound on the physical operator norm. It does not address a different gauge construction, matrix-valued weights or constraints correlating the color blocks.

The independent computation uses a new certificate. The originally named RC2 addendum and checker were unavailable in the initial workspace scan. The verification is independent of their precise contents. Floating-point SLSQP in logarithmic weights was used for witness discovery. The second, symmetrized surrogate in young_opt.py tests order averaging heuristically only. Its optimum is not an ordered-gauge estimate. All final primal and dual checks in young.py are independent of SciPy.
EOF
python -I -B young.py > young-output.txt; cat young-output.txt
~~~~

Recorded output

~~~~text
2026-12-24T09:17:46,356256398+00:00
PASS ordered gauge: 64 directed links, 45 weights, 16 site tests, five negative controls
Directed Young optimum strictly inside (10.741687,10.741688)

~~~~

## young 8 · shell sample

[2026-12-24T09:18:42,225216686+00:00](original/young.jsonl#L8)

~~~~text
cat > symm.py <<'PY'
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
PY
python3 -I -B symm.py
~~~~

Recorded output

~~~~text
2026-12-24T09:18:42,225216686+00:00
k = 0 mean squared inversions = 0
k = 1 mean squared inversions = 0
k = 2 mean squared inversions = 1/2
k = 3 mean squared inversions = 19/6
k = 4 mean squared inversions = 67/6
PASS order-averaged comparison < 10.113458 per unit of defect (nonzero defect).

~~~~

## young 9 · shell sample

[2026-12-24T09:19:09,684317594+00:00](original/young.jsonl#L9)

~~~~text
cat > symm.md <<'EOF'
# Order averaging as a real spectral comparison

Let A be the original Wilson kernel and B the seam kernel using the four positive coordinate loops based at the origin. For each of the 24 global coordinate orders π let Gπ be the diagonal unitary of path gauge transports. It is real with respect to the common antiunitary involution. B is independent of π. Set M=average Gπ. This is a continuous real matrix, with no unitarity assumed.

At a site with k occupied bits, two independent orders restrict to independent uniform orders on those bits. Their path transports differ in norm by at most δ times the inversion count of the relative permutation, by adjacent plaquette swaps. The variance identity for vectors Gπ v gives

    ||M v||² = ||v||² − (1/2) E ||(Gπ−Gτ)v||² ≥ (1−67 δ²/12) ||v||².

Indeed mean squared inversion counts for k=0 through 4 are respectively 0,0,1/2,19/6,67/6. The identity first applies sitewise and then sums over all sites.

Put D=BM−MA. For the forward-block part of each directed positive link x→y in B Gπ−Gπ A, factor (B−Gπ A Gπ*)Gπ. Both the forward block and the adjoint-link block carry the same previous error envelope wπ(x,i)δ, with extra unitary factors on their right. Spin projections are unchanged because Gπ acts only in color. Averaging gives the envelope W(x,i)δ with W=(k−a)(1+2a)/2 and a=x_i. Although D need not be Hermitian, its Hermitian dilation with off-diagonal blocks D and D* is. For each link its two contributions now join x in copy one to y in copy two and x in copy two to y in copy one. Each carries the positive spin projection at x and negative at y after using chirality. Apply the same Young weight r_xi to both. Each site in each copy then has precisely the previous site formula with w replaced by W. symm.py verifies ||D||≤10.113458 δ, with r denominators 10^8. For a=0 and k=1,2,3 the numerators are 414789228,267109309,229474108. For a=1 and k=2,3,4 they are 40336266,59754737,70072510. Unlisted weights multiply zero.

Let P_A^± and P_B^± be sign projections, with gaps g_A,g_B>0. For X=P_B^- M P_A^+ one has B_- X−X A_+=P_B^- D P_A^+. Integrate the derivative of exp(t B_-) X exp(−t A_+) on t≥0. Exponential decay gives ||X||≤||D||/(g_A+g_B). The analogous opposite comparison follows by negating both kernels. Hence if

    10.113458 δ < (g_A+g_B) sqrt(1−67 δ²/12),    1−67 δ²/12>0,

the same-sign maps P_B^± M restricted to the corresponding A-subspaces are injective. Since both sign dimensions sum to the ambient dimension, the two maps are isomorphisms. They vary continuously and commute with the real structure, so pullback of the seam orientation gives a continuous orientation on the original real positive subbundle. Averaging alone does not provide a gauge transformation, and none is required. The connected gauge group preserves the resulting orientation by continuity along each gauge path.
EOF
python3 -I -B symm.py > symm-output.txt; cat symm-output.txt
~~~~

Recorded output

~~~~text
2026-12-24T09:19:09,684317594+00:00
k = 0 mean squared inversions = 0
k = 1 mean squared inversions = 0
k = 2 mean squared inversions = 1/2
k = 3 mean squared inversions = 19/6
k = 4 mean squared inversions = 67/6
PASS order-averaged comparison < 10.113458 per unit of defect (nonzero defect).

~~~~

## revision 9 · s9 · shell

[2026-12-24T09:19:22.157Z](original/revision.jsonl#L9)

~~~~text
cp young.py corner.py symm.py pub/
sed 's/(534,169,s.Rational(235,1000))/(534,169,s.Rational(235,1000)),(534,169,s.Rational(236,1000)),(534,169,s.Rational(237,1000))/' collective.py > pub/collective.py
python pub/collective.py|grep PASS; python - <<'PY'
for e in [.059,.05925]:
 print(e,1-6*.703*4*e,(1-12*e)**.5,(1-6*.703*4*e)**.5,10.113458*e/(1-67/12*e*e)**.5)
PY
echo '\documentclass{article}\begin{document}Test\end{document}' > test.tex; tectonic --only-cached test.tex 2>&1|tail; cat symm.md
~~~~

Recorded output

~~~~text
PASS 500 250 u 23 positive coefficients
PASS 550 170 u 24 positive coefficients
PASS 534 169 47/200 21 positive coefficients
PASS 534 169 59/250 21 positive coefficients
PASS 534 169 237/1000 21 positive coefficients
PASS cutoff 47/800 with 10.743
0.059 0.0045520000000001115 0.5403702434442519 0.06746851117373283 0.6025784864866937
0.05925 0.0003340000000000565 0.5375872022286245 0.018275666882498612 0.6051827221611226
note: using only cached resource files
note: Running TeX ...
note: Rerunning TeX because "test.aux" changed ...
note: Running xdvipdfmx ...
note: Writing `test.pdf` (2.5595703125 KiB)
note: Skipped writing 1 intermediate files (use --keep-intermediates to keep them)
# Order averaging as a real spectral comparison

Let A be the original Wilson kernel and B the seam kernel using the four positive coordinate loops based at the origin. For each of the 24 global coordinate orders π let Gπ be the diagonal unitary of path gauge transports. It is real with respect to the common antiunitary involution. B is independent of π. Set M=average Gπ. This is a continuous real matrix, with no unitarity assumed.

At a site with k occupied bits, two independent orders restrict to independent uniform orders on those bits. Their path transports differ in norm by at most δ times the inversion count of the relative permutation, by adjacent plaquette swaps. The variance identity for vectors Gπ v gives

    ||M v||² = ||v||² − (1/2) E ||(Gπ−Gτ)v||² ≥ (1−67 δ²/12) ||v||².

Indeed mean squared inversion counts for k=0 through 4 are respectively 0,0,1/2,19/6,67/6. The identity first applies sitewise and then sums over all sites.

Put D=BM−MA. For the forward-block part of each directed positive link x→y in B Gπ−Gπ A, factor (B−Gπ A Gπ*)Gπ. Both the forward block and the adjoint-link block carry the same previous error envelope wπ(x,i)δ, with extra unitary factors on their right. Spin projections are unchanged because Gπ acts only in color. Averaging gives the envelope W(x,i)δ with W=(k−a)(1+2a)/2 and a=x_i. Although D need not be Hermitian, its Hermitian dilation with off-diagonal blocks D and D* is. For each link its two contributions now join x in copy one to y in copy two and x in copy two to y in copy one. Each carries the positive spin projection at x and negative at y after using chirality. Apply the same Young weight r_xi to both. Each site in each copy then has precisely the previous site formula with w replaced by W. symm.py verifies ||D||≤10.113458 δ, with r denominators 10^8. For a=0 and k=1,2,3 the numerators are 414789228,267109309,229474108. For a=1 and k=2,3,4 they are 40336266,59754737,70072510. Unlisted weights multiply zero.

Let P_A^± and P_B^± be sign projections, with gaps g_A,g_B>0. For X=P_B^- M P_A^+ one has B_- X−X A_+=P_B^- D P_A^+. Integrate the derivative of exp(t B_-) X exp(−t A_+) on t≥0. Exponential decay gives ||X||≤||D||/(g_A+g_B). The analogous opposite comparison follows by negating both kernels. Hence if

    10.113458 δ < (g_A+g_B) sqrt(1−67 δ²/12),    1−67 δ²/12>0,

the same-sign maps P_B^± M restricted to the corresponding A-subspaces are injective. Since both sign dimensions sum to the ambient dimension, the two maps are isomorphisms. They vary continuously and commute with the real structure, so pullback of the seam orientation gives a continuous orientation on the original real positive subbundle. Averaging alone does not provide a gauge transformation, and none is required. The connected gauge group preserves the resulting orientation by continuity along each gauge path.

~~~~

## revision 12 · s12 · shell

[2026-12-24T09:20:56.879Z](original/revision.jsonl#L12)

~~~~text
cat > pub/paper.tex <<'EOF'
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm,booktabs}
\usepackage[hidelinks]{hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}{Lemma}
\newcommand{\de}{\delta}
\newcommand{\ga}{\gamma}
\newcommand{\norm}[1]{\lVert #1\rVert}
\newcommand{\tr}{\operatorname{tr}}
\setlength{\emergencystretch}{2em}
\title{Spin cancellation and averaged path transport for isospin-$3/2$ overlap measures}
\author{}
\date{}
\begin{document}
\maketitle
\begin{abstract}
For the Wilson kernel at unit mass and Wilson parameter one we prove a squared gap bound $1-12\delta$ on rectangular four-tori, where $\delta$ is the maximum operator norm of a represented plaquette minus the identity. A signed spin correction to the four-corner form cancels upon summation. For curvature concentrated on wrapping seams, the same construction gives a positive gap through commutator defect $0.237$ on tori of side lengths at least two. On the binary four-torus we compare real spectral subspaces using the average of 24 path transports. For the symmetric cube of the fundamental representation of $SU(2)$ the zero measure current works below defect $0.059$ at every prescribed gap floor in $(0,1)$.
\end{abstract}
\section{Setting and results}
Let $T_i$ be unitary forward covariant shifts on a periodic rectangular four-torus with integer lengths $L_i\ge1$, including a fixed sign on each wrapping direction. Write $\Pi_i^\pm=(1\pm\gamma_i)/2$ for Hermitian Euclidean Clifford generators and $\gamma_5$ for their ordered product. We use
\[
 H=\gamma_5\left(3I-\sum_{i=1}^4(\Pi_i^-T_i+\Pi_i^+T_i^*)\right),\quad
 g=\min|\operatorname{spec} H|,\qquad \delta=\max_p\norm{I-U_p}.
\]
All link and face matrices in these formulas act in the fermion representation. For the measure problem \cite{problem} it is $\rho=\operatorname{Sym}^3(\mathbb C^2)$ of $SU(2)$. The threshold $\epsilon_*(h)$ is the supremum of cutoffs $e$ admitting a smooth local gauge-invariant measure current on every component of $\{\delta<e,\ g>h\}$. We use the Ward and closed-loop conditions of Yuan \cite[Sec.~2]{yuan}. The field with identity links has $g\ge1$ by joint Fourier diagonalization.

\begin{theorem}
For arbitrary unitary link matrices, $H^2\ge(1-12\delta)I$. For links equal to the identity except for a constant holonomy on each wrapping seam, assume $L_i\ge2$. If every represented commutator defect is at most $U$, then
\[
 H^2\ge (1-4.218U)I,\qquad U\in\{0.235,0.236,0.237\}.
\]
For arbitrary $U\in[0,2]$ one has $H^2\ge(1-4.32U)I$.
\end{theorem}
\begin{theorem}
On $2^4$ with the above isospin, all spin signs and $0<h<1$, the zero current works at the following cutoffs and every smaller positive cutoff:
\[
 e=0.059\quad\text{for all }h,\qquad
 e=0.05925\quad\text{for }h\ge0.587 .
\]
On any rectangular four-torus it works through $e=1.21/A$, where
$A=\sum_{i<j}\max(2,L_i)\max(2,L_j)$.
\end{theorem}
All terminating decimals are rational. Zhang and Cui \cite{zc} obtained $75/(64A)$ and a stronger gap-dependent test by transporting the orientation of Chen \cite{chen} through noncommuting seams. We retain this strategy. The new steps are the signed local estimate and a comparison using an average of gauges. Neither theorem determines the sharp threshold. The upper obstruction of Ma \cite{ma} still leaves a wide interval.

\section{A signed four-corner estimate}
Put $h_i=(T_i+T_i^*)/2$, $P_i=I-h_i$, $a_i=\gamma_i(T_i-T_i^*)/2$. In $H^2$ the one-direction terms cancel since $(P_i-a_i)(P_i+a_i)=2P_i$. Expanding the mixed products gives $H^2=I+\sum_{i<j}K_{ij}$ with
\[
 K_{ij}=\{P_i,P_j\}+\tfrac14\sum_{s,t=\pm1}
 A_{st}[T_i^s,T_j^t],\qquad A_{st}=-st\gamma_i\gamma_j+s\gamma_i-t\gamma_j.
\]
For each based square take four slots in cyclic order $00,10,11,01$. Let $E_p$ copy the site vector into these slots, retaining repetitions. In the corner form $Q_p$ put $I/2$ on each diagonal and $-1/2$ times transport on each side. For the opposite slot let $(s,t)$ be its signed displacement from the row slot and let $F,G$ be the two transports in $i$-first and $j$-first order. The block is
\[
 \tfrac14\{F+G+A_{st}(F-G)\}.
\]
The sum of $E_p^*Q_pE_p$ in this plane is $K_{ij}$, as in \cite[Sec.~3]{zc}. The diagonal gives $2I$, every side occurs twice, and each ordered diagonal path occurs with its prescribed signed coefficient. This counts oriented steps even when their endpoints agree.

Change slot frames along three successive sides, diagonalize the last unitary, and decompose the two Clifford generators into Pauli pairs $X,Y$ by pairing opposite eigenspaces. For phase $z$ on the remaining side write $u=|1-z|$. The resulting matrix $Q$ has size eight. Define the diagonal spin matrix $B$ with block $sX+tY$ at each slot, using the same signs as above.
\begin{lemma}
The matrix $Q+v(cI+dB)$ is positive semidefinite for each row of the table.
\[
\begin{array}{cccc}
v&c&d&\text{range}\\ \hline
u&.500&.250&0\le u\le2\\
u&.550&.170&0\le u\le2\\
U&.534&.169&0\le u\le U,\quad U=.235,.236,.237
\end{array}
\]
\end{lemma}
\begin{proof}
Here are explicit finite polynomial tests for the lemma. Use oriented links $00\to10$, $10\to11$, $01\to11$, $00\to01$ with values $1,z,1,1$ and reversed links given by reciprocals. Form
$D(x)=\det(xI+Q+v(cI+dB))$. For example in the first row the coefficients in ascending powers of $x$ are
\begin{align*}
 &u^7(u+16)/4096,\quad u^5(u+1)(u+8)/128,\quad u^4(u+3)(3u+10)/32,\\
 &u^3(9u^2+51u+80)/16,\quad u^2(65u^2+328u+376)/32,\\
 &u(u+3)(9u+8)/2,\quad 2(u+2)(3u+1),\quad4(u+1),\quad1.
\end{align*}
For reproducibility the following algorithm specifies the remaining calculations over the rationals with $i^2=-1$. Reduce $z^4D$ and $z^4$ modulo $z^2+(u^2-2)z+1$ to remainders $r$ and $q$. Take $P=r(0)/q(0)$ in the variable $z$, cancel and verify $r=qP$ identically. Thus $D=P$ even at specializations where the intermediate quotient was undefined. For fixed $U$ replace $u^2$ by $U^2-t$. The numbers of nonzero coefficients in the bivariate polynomials in $(x,u)$ or $(x,t)$ are respectively $23,24,21,21,21$, all positive. The exact operations and sign checks are supplied in \texttt{collective.py}. Consequently $D(x)>0$ for $x>0$, excluding every negative eigenvalue.
\end{proof}
Since $c>\sqrt2 d$, the first two rows allow replacement of $u$ by any common upper bound. Use $\delta$ in row one. At each site and in each plane the four signed spin blocks sum to zero, even for repeated slots. The scalar cost is $4c\delta$ per plane. This gives $12\delta$ in four dimensions.

For seams, flat squares are positive by the first row. Each site meets at most one doubly wrapping square per plane. Add the missing positive loadings for absent planes, assigning each direction its wrap sign of displacement ($+$ at $L_i-1$, $-$ at zero, arbitrary elsewhere). The completed sum of spin blocks is $3\sum_i s_i\gamma_i$ of norm six. The total cost is therefore at most $6v(c+d)$ with common cap $v=U$. Rows two and three prove the other claims of Theorem 1.

For comparison, the uncorrected determinant $\det(xI-Q)$ is $x^4$ times
\[
 x^4-4x^3+(4-u^2/2)x^2+2u^2x-u^2(36-u^2)/16.
\]
At $x=-y$, $u>0$, the coefficient signs give exactly one positive root in $y$. At fixed $y\ge0$ the derivative in $u^2$ is negative on $[0,4]$, so this root increases. Substitution at $u=2/9$ brackets it between $.165203$ and $.165204$. The bound $y\le3u/4$ follows by substitution, giving $u^3(25u+48)/256$. This scalar argument alone gives a squared seam gap of at least $.008776$ at $2/9$. The signed estimate gives $.04$ there.
EOF
~~~~

Recorded output

~~~~text

~~~~

## revision 13 · s13 · shell

[2026-12-24T09:21:54.018Z](original/revision.jsonl#L13)

~~~~text
cat >> pub/paper.tex <<'EOF'

\section{Comparing spectral subspaces on the binary torus}
Let $A_0$ denote the original kernel and $B_0$ its seam representative with the four positive origin holonomies. Use bit positions $i=0,\ldots,3$ here. In the path gauge $G_\pi$ transport from each site to the origin using the positive path ordered by $\pi$. This is a block diagonal unitary acting in color. For $y=x\mathbin{\mathrm{xor}}2^i$, appending an $i$ step and moving it past the later occupied directions costs one plaquette per swap. On a wrap, move the resulting double step past the earlier occupied directions. The represented link difference is bounded by $\delta w_{xi}$ with
\[
 w_{xi}=\sum_{j\ {\rm later}}x_j+2x_i\sum_{j\ {\rm earlier}}x_j.
\]
The spin sign is common to both transports. Commuting two full coordinate loops costs four swaps, so the seam defect is at most $4\delta$.

For a fixed order a positive link gives a block $-\gamma_5\Pi_i^-\Delta_{xi}$ and its adjoint. The reverse positive link is a separate term. Chirality exchanges the projections. For any $r_{xi}>0$, Young's inequality bounds the absolute quadratic contribution by
\[
 \delta w_{xi}\left(r_{xi}\norm{\Pi_i^+\psi_x}^2+
 r_{xi}^{-1}\norm{\Pi_i^-\psi_y}^2\right).
\]
Set $a_{xi}=w_{xi}r_{xi}$ and $b_{yi}=w_{xi}/r_{xi}$. The Clifford relations give the following site bound after summation:
\[
 F_x=\tfrac12\left(\sum_i(a_{xi}+b_{xi})+\norm{a_x-b_x}_2\right).
\]
The 45 nonzero weights in \texttt{young.py} verify $\max F_x<10.741688$ by rational squaring. For the same ordered envelopes the infimum exceeds $10.741687$. Indeed choose probability weights $\mu_x$ and real unit-ball vectors $c_x$ as in that certificate. Minorize the norm by $c_x\cdot(a_x-b_x)$, average and use arithmetic--geometric mean on each link to obtain the lower bound
\[
 \sum_{x,i} w_{xi}\sqrt{\mu_x\mu_y(1+c_{xi})(1-c_{yi})}.
\]
This bounds the optimization of the estimate only.

\subsection{Averaging before spectral comparison}
Set $M=\mathbb E_\pi G_\pi$ over all 24 orders. For independent orders, the relative inversion count on $k$ occupied bits bounds the number of swaps between paths. Its second moments for $k=0,\ldots,4$ are $0,0,1/2,19/6,67/6$. The variance identity applied pointwise gives
\[
 \norm{Mv}^2=\norm v^2-\tfrac12\mathbb E_{\pi,\tau}
 \norm{(G_\pi-G_\tau)v}^2\ge(1-67\delta^2/12)\norm v^2 .
\]
Write $D=B_0M-MA_0$. For each order factor the difference as
$(B_0-G_\pi A_0G_\pi^*)G_\pi$. The extra right factor preserves the spin projections. Thus both blocks on each directed link have average error bounded by $\delta W_{xi}$, where $W_{xi}=(k-x_i)(1+2x_i)/2$. In the Hermitian dilation with off-diagonal blocks $D,D^*$, the two terms join site $x$ in either copy to site $y$ in the other. Each uses the plus projection at $x$ and minus at $y$. The preceding Young estimate applies to both copies with $W$ replacing $w$. For $x_i=0$ and $k=1,2,3$ use numerators
$414789228,267109309,229474108$ over $10^8$. For $x_i=1$ and $k=2,3,4$ use $40336266,59754737,70072510$ over the same denominator. The remaining costs vanish. The sixteen site tests give $\norm D\le10.113458\delta$.

Let $P_A^\pm,P_B^\pm$ be the sign projections with gaps $g_A,g_B>0$. For $X=P_B^-MP_A^+$, integrate the derivative of
$e^{tB_-}Xe^{-tA_+}$ from zero to infinity. Its middle factor is $P_B^-DP_A^+$, so $\norm X\le\norm D/(g_A+g_B)$. Negating both operators gives the other cross estimate. If this bound is smaller than the least singular value of $M$, each same-sign projected map is injective. The two dimension inequalities must both be equalities. Thus the maps are continuous real bundle isomorphisms in the real structure below.

For $U=.236,.237$ respectively one may take any $0<e\le U/4$ satisfying
\[
 10.113458e\le\sqrt{1-67e^2/12}
 \left(\max\{h,\sqrt{1-12e}\}+\sqrt{1-4.218U}\right).
\]
The field test is strict, so equality suffices. At $e=.059$ the two gaps exceed $.540$ and $.067$ and the singular value exceeds $.990$. At $.05925$ and $h\ge.587$ use $.587,.01827,.9901$ respectively. Direct squaring verifies the comparisons.

\section{General periods}
Put $B'=\sum_{i<j}(L_iL_j-1)\le A-6$. The ordered path comparison of \cite[Sec.~4]{zc} costs at most $B'\delta$: in direction $i$ one moves the last step past the later runs and a completed run of length $L_i$ past earlier runs. For each pair this costs $(L_j-1)+L_j(L_i-1)$. The two shift terms in a direction have complementary projections. Seam commutators cost at most $L_iL_j\delta$. Each site has at most two incidences in a direction of length one and at most one otherwise. The scalar corner estimate thus gives $g_B^2\ge1-3A\delta/4$.
For $r=1.21$, $y=1/A\in(0,1/24]$,
\[
 \sqrt{1-12ry}+\sqrt{1-3r/4}>r(1-6y).
\]
The difference is concave and positive at both endpoints. Hence for $\delta<r/A$ the norm distance is less than the sum of gaps. An interior zero on the straight segment would force opposite endpoint images of a unit vector and contradict this inequality. The real positive bundles are therefore isomorphic.

\section{Real orientation and the current}
We give details of the extension of the argument in \cite{chen,zc} beyond its previous numerical range. Write fundamental holonomies as $a_i I+i v_i\cdot\sigma$. The fundamental defect is bounded by the represented one by the weights $\pm1,\pm3$. Consequently $2|v_i\times v_j|\le4\delta$ in the binary case. For general lengths we need a refinement. At $\delta\le1.21/24$ the fundamental angle satisfies $\theta\le2\arcsin(\delta/2)$ and hence $3\theta<\pi$. The weight three then gives $\theta\le(2/3)\arcsin(\delta/2)\le1.01\delta/3$ by the derivative bound. Thus $|v_i\times v_j|\le1.01L_iL_j\delta/6<1/4$ in the rectangular result as well.

For $b=\max|v_i|>2/3$ the leading line of $\sum_i v_iv_i^T$ has a continuous orthogonal projector $E$. Indeed the sum of the smaller eigenvalues is bounded by the sum of squares perpendicular to a longest vector, below $3(3/8)^2<4/9$, whereas the top eigenvalue exceeds $4/9$. Let $f$ increase linearly from zero at $2/3$ to one at $.7$, extended constantly. Define $F=f(b)E$ above $2/3$ and zero otherwise. This is continuous. Apply $(1-t)I+tF$ to the vector parts, retain the scalars and normalize. Before normalization each squared length is at least $1-(2t-t^2)/2$, using $b^2\le.49$ for $b\le.7$ and the perpendicular bound otherwise. The exterior square has norm at most $1-t$. Thus normalization cannot raise cross products above their initial values. For $q=|v_i\times v_j|\le1/4$ the represented commutator defect $2\sin(3\arcsin q)$ increases with $q$. All gap estimates for the seams persist to the commuting endpoint.

Take $\gamma_j=\sigma_1\otimes\sigma_j$ for $1\le j\le3$, $\gamma_4=-\sigma_2\otimes I$.
With conjugation $K$ in the real symmetric tensor basis,
$\Theta=(\gamma_2\gamma_4\otimes\rho(i\sigma_2))K$ is an involution commuting with $H$ and the gauge actions. Both real factors square to $-I$ and intertwine the conjugates. At commuting holonomies choose an oriented common axis. The positive spectral part $W$ in weights $1,3$ has complex dimension $4V$ for $V$ sites. Each joint shift phase gives a traceless spin block with square $1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j)$ and two positive states. The real map $w\mapsto w+\Theta w$ transfers complex orientation to the occupied real space. Axis reversal changes the sign by $(-1)^{4V}=1$. At central tuples all axes agree by connectedness. Continuity on the compact parameter space of axes and angles gives continuity on its Hausdorff quotient. Transport this orientation along the gapped deformation and the comparisons above.

The connected site gauge group preserves the orientation by continuity, including at stabilizers. Smooth local oriented real orthonormal frames define a smooth unit determinant section. In a real basis gauge generators are skew and the projector is symmetric, so their trace pairing vanishes. This gives the Ward identity. Kato transport generated by $[\dot P,P]$ is real orthogonal and preserves the selected orientation along every piecewise smooth loop. Its return determinant is one, as required for the zero current. The current and all its derivatives vanish uniformly for every locality exponent. This applies separately to every component without a choice of gauge on the quotient.
\bibliographystyle{plain}
\bibliography{refs}
\end{document}
EOF
python - <<'PY'
print(.9901*(.587+.01827),10.113458*.05925, (1-67/12*.05925**2)**.5)
PY
~~~~

Recorded output

~~~~text
0.599277827 0.5992223864999999 0.9901511800603987

~~~~

## revision 14 · s25 · shell

[2026-12-24T09:25:26.294Z](original/revision.jsonl#L14)

~~~~text
cat >pub/cyclic.py <<'PY'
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
PY
cd pub; python cyclic.py
~~~~

Recorded output

~~~~text
PASS cyclic phase, real spin pair, Laurent recurrence, paper table and deleted-spin control

~~~~

## revision 15 · s26 · shell

[2026-12-24T09:26:07.549Z](original/revision.jsonl#L15)

~~~~text
cat >pub/verify.py <<'PY'
"""Run from any directory, using an environment with sympy and numpy."""
import sys,os,subprocess
from fractions import Fraction as R
from pathlib import Path
import numpy,sympy
def check(p):
    if not p: raise ArithmeticError("endpoint")
def endpoints():
    for e,h,a,b,m in [('0.059','0','.540','.067','.990'),('.05925','.587','.587','.01827','.9901')]:
        e,h,a,b,m=map(R,(e,h,a,b,m))
        check(a*a<=max(h*h,1-12*e))
        check(b*b<=1-R('4.218')*4*e)
        check(m*m<=1-R(67,12)*e*e)
        slack=m*(a+b)-R('10.113458')*e
        check(slack>0)
        print('PASS cutoff',e,'floor',h,'certified slack',slack)
    check(1-R('4.32')*R(2,9)==R(1,25)>R(437,50000))
    r=R('1.21')
    for y,a in [(R(0),R(1)),(R(1,24),R('.628'))]:
        b=R('.304')
        check(a*a<=1-12*r*y and b*b<=1-3*r/4 and a+b>r*(1-6*y))
    # Published condition (2), root on low-floor branch.
    for e,sgn in [('0.04900404367298',1),('0.04900404367299',-1)]:
        e=R(e)
        z=R('1.41421356237309504880')
        w=z+R(1,10**20)
        check(z*z<2<w*w)
        A=1-6*(1+(w if sgn>0 else z))*e
        B=1-18*e
        D=(18*e)**2-A-B
        check(min(A,B,D)>0 and sgn*(4*A*B-D**2)>0)
    print("PASS primary, rectangular and prior-root comparisons")
if __name__=='__main__':
    print('Python',sys.version.split()[0],'NumPy',numpy.__version__,'SymPy',sympy.__version__)
    endpoints()
    for file in ['young.py','symm.py','cyclic.py','collective.py','corner.py']:
        print(file,flush=True)
        subprocess.run([sys.executable,'-I',str(Path(__file__).with_name(file))],
            env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1'),check=True)
    print("PASS all checks. Numerical samples are diagnostic only.")
PY
cd pub; python verify.py >check_output.txt; tail check_output.txt
~~~~

Recorded output

~~~~text
Traceback (most recent call last):
  File "[workdir]/pub/verify.py", line 35, in <module>
    endpoints()
  File "[workdir]/pub/verify.py", line 31, in endpoints
    check(min(A,B,D)>0 and sgn*(4*A*B-D**2)>0)
  File "[workdir]/pub/verify.py", line 7, in check
    if not p: raise ArithmeticError("endpoint")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ArithmeticError: endpoint
Python 3.12.16 NumPy 2.3.5 SymPy 1.14.0
PASS cutoff 59/1000 floor 0 certified slack 2117989/500000000
PASS cutoff 237/4000 floor 587/1000 certified slack 110881/2000000000

~~~~

## revision 16 · s27 · shell

[2026-12-24T09:26:16.915Z](original/revision.jsonl#L16)

~~~~text
python - <<'PY'
import mpmath as m
m.mp.dps=55
print(m.findroot(lambda e:18*e-m.sqrt(1-6*(1+m.sqrt(2))*e)-m.sqrt(1-18*e),(.045,.05)))
PY
~~~~

Recorded output

~~~~text
0.0490040436729934571453980837026234858187835949798537862
~~~~

## revision 17 · s28 · deferred

[2026-12-24T09:26:22.359Z](original/revision.jsonl#L17)

~~~~text
cd pub; sed -i 's/04900404367298/0490040436729934/; s/04900404367299\x27/0490040436729935\x27/' verify.py; python verify.py >check_output.txt; tail check_output.txt
~~~~

Recorded output

~~~~text

~~~~

## revision 18 · s29 · shell

[2026-12-24T09:26:46.550Z](original/revision.jsonl#L18)

~~~~text
cat pub/check_output.txt|head -15
~~~~

Recorded output

~~~~text
Python 3.12.16 NumPy 2.3.5 SymPy 1.14.0
PASS cutoff 59/1000 floor 0 certified slack 2117989/500000000
PASS cutoff 237/4000 floor 587/1000 certified slack 110881/2000000000
PASS primary, rectangular and prior-root comparisons
young.py
PASS ordered gauge: 64 directed links, 45 weights, 16 site tests, five negative controls
Directed Young optimum strictly inside (10.741687,10.741688)
symm.py
k = 0 mean squared inversions = 0
k = 1 mean squared inversions = 0
k = 2 mean squared inversions = 1/2
k = 3 mean squared inversions = 19/6
k = 4 mean squared inversions = 67/6
PASS order-averaged comparison < 10.113458 per unit of defect (nonzero defect).
cyclic.py
~~~~

## revision 19 · s30 · deferred

[2026-12-24T09:27:05.745Z](original/revision.jsonl#L19)

~~~~text
tail -12 pub/check_output.txt; cat >extra <<'EOF'
\section{Comparison with the previous sufficient condition}
On the binary torus condition (2) of \cite{zc} is
\[
 18e\le \max\{h,\sqrt{1-6(1+\sqrt2)e}\}+\sqrt{1-18e},
 \qquad 0<e\le1/18 .
\]
On the branch independent of $h$ the largest value $e_0$ lies in
$(.0490040436729934,.0490040436729935)$. The difference of the right and left sides on this branch decreases strictly. To check the bracket, set $a=1-6(1+\sqrt2)e$, $b=1-18e$ and $d=(18e)^2-a-b$. At the endpoints $d>0$ and $4ab-d^2$ changes from positive to negative. On the other branch put $t=\sqrt{1-18e}$. The inequality becomes $t^2+t+h-1\ge0$, so the best cutoff from that condition is
\[
 \max\left\{e_0,\ \frac{1-((\sqrt{5-4h}-1)/2)^2}{18}\right\}.
\]
Thus the improvement at small $h$ persists after optimizing the old sufficient condition. Its ceiling arises from a seam estimate and has no known interpretation as a physical transition. For example, at $0<h\le .015$ the current bounds on the binary torus still allow
$.059\le\epsilon_*(h)\le .787293$ by \cite{ma}.

The new spectral estimate controls a different quantity from orientability. Even a gap throughout a family need not trivialize its real determinant line. Here the comparison maps provide the extra information. Under a gauge transformation $k$, all path transports transform as $G_\pi\mapsto k(0)G_\pi k^{-1}$, where $k(0)$ acts at every site. Accordingly $M$ has the same transformation law, and the seam kernel transforms by constant conjugation. This also explains why averaging is performed on the intertwiners before projecting, without taking a logarithm of a holonomy or choosing a gauge for a leading eigenvector.

The universal bound also implies a direct estimate at a different kernel mass $m$. Since the perturbation is $(1-m)\gamma_5$, the least singular value is at least $\sqrt{1-12\delta}-|1-m|$ for $\delta\le1/12$. Extending the measure comparison to other masses would additionally require controlling the reference family there.
EOF
sed -i '/^\\bibliographystyle/e cat extra' pub/paper.tex
cp pub/paper.tex tex; cd tex; bash build > log 2>&1 && cp paper.pdf ../pub/; grep -E 'Overfull|undefined|Output written' paper.log; cd ../pub; pandoc paper.tex -f latex -t gfm+tex_math_dollars --citeproc --bibliography=refs.bib --wrap=none -o proof.md; tail -20 proof.md
~~~~

Recorded output

~~~~text
3154956561*(5764801000000000000000000000000*t**2 + 4081472996608603390482000000000000*t + 553746809146150562366416939281)/62500000000000000000000000000000000000000000000
PASS cutoff 47/800 with 10.743
corner.py
PASS exact 8x8 Laurent determinant, flat rank, deleted-edge negative control
y = 16521/100000 quartic = 6485676307431675841/656100000000000000000000 mass-squared candidate = 437/50000
y = 41301/250000 quartic = 13415782550105423761/25628906250000000000000000 mass-squared candidate = 1097/125000
y = 165203/1000000 quartic = -6802332313723970970959/6561000000000000000000000000 mass-squared candidate = 4391/500000
Numerical family 0 16 spin signs, max defect 0.000000000 min gap squared 1.000000000
Numerical family 1 16 spin signs, max defect 0.222222218 min gap squared 0.878807191
Numerical family 2 16 spin signs, max defect 0.084830186 min gap squared 1.222256964
Numerical family 3 16 spin signs, max defect 0.194127902 min gap squared 0.915033816
PASS all checks. Numerical samples are diagnostic only.

~~~~

## revision 20 · s36 · deferred

[2026-12-24T09:28:35.671Z](original/revision.jsonl#L20)

~~~~text
cat > insert <<'EOF'

In fact the cancellation is plane by plane. Using the maximum defect in each plane as its own cap gives
\[
 H^2\ge\left(1-2\sum_{i<j}\norm{[T_i,T_j]}\right)I.
\]
Here the commutator norm equals the maximum face defect by factoring out a unitary shift. This improves the coefficients $2+\sqrt2$ in Neuberger \cite[pp.~11--12]{neu} and $1+\sqrt2$ in \cite[Sec.~2]{zc}. Taking all periods one realizes arbitrary four finite-dimensional unitary matrices on a common color space. In particular the inequality for such matrices requires no lattice geometry.
EOF
sed -i '/This gives .*in four dimensions/e true' pub/paper.tex
sed -i '/This gives .*in four dimensions/r insert' pub/paper.tex
cat >>pub/refs.bib <<'EOF'
@article{neu,author={Herbert Neuberger},title={Bounds on the {Wilson Dirac} operator},journal={Phys. Rev. D},volume={61},pages={085015},year={2000},note={\url{https://arxiv.org/abs/hep-lat/9911004}}}
EOF
cp pub/{paper.tex,refs.bib} tex; cd tex; bash build >log 2>&1 && cp paper.pdf ../pub; grep -E 'Overfull|undefined|Output written' paper.log; cd ../pub
pandoc paper.tex -f latex -t gfm+tex_math_dollars --citeproc --bibliography=refs.bib --wrap=none -o proof.md
python - <<'PY'
import re
p=open('proof.md').read()
p=re.sub(r'<div id="refs".*?>','# References',p)
p=re.sub(r'</?div.*?>','',p)
p=re.sub(r'(\*\*.*?\*\*\. )\*(.*?)\*(?=\n\n)',r'\1\2',p,flags=re.S)
p=re.sub(r'\$\$(.*?)\$\$',lambda m:'\n\n$$\n'+m[1]+'\n$$\n\n',p,flags=re.S)
open('proof.md','w').write(re.sub(r'\n{3,}','\n\n',p))
PY
pdftoppm -scale-to 420 -png paper.pdf ../finalpg; montage ../finalpg-*.png -tile 3x -geometry +1+1 ../final.jpg
~~~~

Recorded output

~~~~text
Output written on paper.pdf (6 pages, 227412 bytes).

~~~~

## revision 21 · s37 · shell

[2026-12-24T09:28:53.436Z](original/revision.jsonl#L21)

~~~~text
grep -nE 'Theorem|Lemma|Neuberger' pub/proof.md |cut -c1-220
~~~~

Recorded output

~~~~text
12:**Theorem 1**. For arbitrary unitary link matrices, $H^2\ge(1-12\delta)I$. For links equal to the identity except for a constant holonomy on each wrapping seam, assume $L_i\ge2$. If every represented commutator defect
20:**Theorem 2**. On $2^4$ with the above isospin, all spin signs and $0<h<1$, the zero current works at the following cutoffs and every smaller positive cutoff: 
50:**Lemma 1**. The matrix $Q+v(cI+dB)$ is positive semidefinite for each row of the table. 
81: Here the commutator norm equals the maximum face defect by factoring out a unitary shift. This improves the coefficients $2+\sqrt2$ in Neuberger (Neuberger 2000, 11–12) and $1+\sqrt2$ in (Zhang and Cui 2026, sec. 2
83:For seams, flat squares are positive by the first row. Each site meets at most one doubly wrapping square per plane. Add the missing positive loadings for absent planes, assigning each direction its wrap sign of displ
~~~~
