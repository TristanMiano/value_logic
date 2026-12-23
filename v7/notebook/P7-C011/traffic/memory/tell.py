"""An observable consequence of obsolete competition, after assistance counts for nothing."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reserve'))
from trace import *

def tests(L,b,n=4096,seed=401808):
    # A comparison in a neutral economy. Left contract has at most a small advantage.
    g=np.random.default_rng(seed)
    u=g.random((n*8,4))
    p=.251+.498*u[:,0]
    v=.251+.498*u[:,1]
    r=.031+.188*u[:,2]
    x=field(r,p)
    y=field(v*0,v)
    # Randomize the direction of the small advantage.
    delta=.0005*(2.*(u[:,3]>.5)-1.)
    s=(formula(x,L,b,0.)+delta-formula(y,L,b,0.))/np.maximum(1.-L*(1.-v)/v,.01)
    k=(s>.031)&(s<.219)&(1.-L*(1.-v)/v>.05)
    h=np.stack([x[k],field(s[k],v[k])],axis=1)[:n]
    assert len(h)==n
    assert np.allclose(abs(diff(formula(h,L,b,0.))),.0005)
    return h


def pick(g,items=4096):
    cases=[]
    for ix,(L,b) in enumerate(TYPES):
        x=tests(L,b,items)
        z=shift(g[2*ix:2*ix+2],0.)
        a=diff(functions(z.reshape(-1,52),x))
        u=a.reshape(2,-1,len(x))
        rate=(u>0.).mean(1)
        gap=rate[1]-rate[0]
        m=np.abs(gap).argmax()
        # Orient the menu so rising selection of option 1 predicts the ordinary history.
        cases.append(x[m] if gap[m]>0 else x[m,::-1])
    return np.array(cases)


def recognize(g,cases):
    w=shift(g,0.)
    return np.array([diff(functions(ws,cases[j//2]))>0. for j,ws in enumerate(w)])
