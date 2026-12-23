"""Plan consultation groups in the limiting Gaussian experiment. Codex (GPT-6)."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from rate import intrinsic,Id,sd

def chance(r,k,vol=sd**2):
    # r = readouts per independent teacher divided by experience m.
    a=intrinsic(1)+vol/r*Id
    b=intrinsic(-1)+vol/r*Id
    lam=eigvalsh(a,b)
    log=np.log(lam).sum()
    def tail(w,c):
        def integrand(t):
            line=-.5*np.log(1-2j*t*w).sum()-1j*c*t
            return np.exp(k*line).imag/t/np.pi
        p,e=quad(integrand,0,np.inf,epsabs=1e-9)
        assert e<1e-7
        return .5+p
    return .5*(tail(lam-1,log)+tail(1/lam-1,-log))

def forecasts():
    for a in [1/16,1/8,1/4,1/2,1.,2.]:
        print('total budget / practice',a)
        print(' '.join(str((k,round(float(chance(a/k,k)),6))) for k in [1,2,4,8,16,32,64,128,256,512,1024]))
if __name__=='__main__':
    forecasts()
