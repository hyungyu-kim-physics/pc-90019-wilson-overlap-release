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
    for e,sgn in [('0.0490040436729934',1),('0.0490040436729935',-1)]:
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
    for file in ['submission/quick_check.py','checks/cyclic.py','checks/collective.py','checks/corner.py','checks/PC90019-independent.py','checks/transport_trials.py']:
        print(file,flush=True)
        subprocess.run([sys.executable,'-I',str(Path(__file__).resolve().parent/file)],
            env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1'),check=True)
    print("PASS all checks. Numerical samples are diagnostic only.")
