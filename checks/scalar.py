"""Best scalar-corner cutoffs within the stated estimates, by rational brackets."""
from fractions import Fraction as F
from math import isqrt
def check(v):
    if not v: raise ValueError("scalar check")
def p(e,y):
    return y*y*(y+2)**2-16*e*e*(y*y/2+2*y+F(9,4))+16*e**4
def radical(q):
    n=10**24
    k=isqrt(q.numerator*n*n//q.denominator)
    return F(k,n),F(k+1,n)
def slack(e,h,c):
    l,r=F(0),F(1,6)
    check(p(e,l)<0<p(e,r))
    for _ in range(85):
        m=(l+r)/2
        if p(e,m)>0: r=m
        else: l=m
    a,b=radical(F(2))
    return (max(h,radical(1-6*(1+b)*e)[0])+radical(1-6*r)[0]-c*e,
            max(h,radical(1-6*(1+a)*e)[1])+radical(1-6*l)[1]-c*e)
for c,k in [(18,49177937085789),(F('10.743'),54960947848379)]:
    a,b=F(k,10**15),F(k+1,10**15)
    check(slack(a,0,c)[0]>0>slack(b,0,c)[1])
    print("PASS low-floor scalar bracket",c,a,b)
check(p(F('.056051745575932'),F(1,6))>0>p(F('.056051745575933'),F(1,6)))
for e,h in [(F('.05495'),0),(F(1,18),F('.507')),(F('.056'),F('.573'))]:
    check(slack(e,h,F('10.743'))[0]>0)
print("PASS scalar seam ceiling and all three requested cutoffs independently")
