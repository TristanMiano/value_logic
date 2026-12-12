"""Follow-up checks, specified after seeing the first archive contrasts."""
from label_value import load,readers,evaluate,panels,update
import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
import sys


def temperature(z,y):
    a=np.arctanh(z)
    fit=minimize_scalar(lambda b: np.mean(np.logaddexp(0,-2*b*y*a)),
                        bounds=(0,10),method='bounded')
    assert fit.success
    return float(fit.x)


def check(z,v,y,p,pick,d):
    a=p[np.arange(len(p)),pick]
    def other(x):
        return (x.sum()-x[p].sum(1))/(len(x)-p.shape[1])
    yz=other(y*z)
    zz=other(z*z)
    delta=np.zeros(len(a))
    for sign,prob in [(1,(1+d)/2),(-1,(1-d)/2)]:
        post=update(v[a],sign*y[a],d)
        delta+=prob*(2*sign*(post-d)*yz-(post**2-d*d)*zz)/8
    return delta


def robust(z,y,p,pick,d):
    # Mean gain, blending the single signed answer with the prior.
    a=p[np.arange(len(p)),pick]
    g=y*z
    v=z*z
    g=(g.sum()-g[p].sum(1))/(len(z)-p.shape[1])
    v=(v.sum()-v[p].sum(1))/(len(z)-p.shape[1])
    t=y[a]*np.sign(z[a])
    return np.mean((g-d*d*v)*t+d*d*(v-g)),np.mean(v*(1+d*d-2*d*d*t))


def main(path):
    data={}
    for name in ["RTE","TEMP"]:
        x,y=load(Path(path),name)
        z=readers(x)
        data[name]=(z["coin"],z["vote"],y)
    for name,other in [("RTE","TEMP"),("TEMP","RTE")]:
        z,vote,y=data[name]
        zp,_,yp=data[other]
        b=temperature(zp,yp)
        a=np.tanh(b*np.arctanh(z))
        p=panels(len(z))
        print(name,"training on",other,"multiplier",b)
        print("mean squares, mean products",np.round([(np.mean(w*w),np.mean(w*y))
                                                    for w in [z,vote,a]],6))
        for d in [.8]:
            for reader,orig in [("coin",z),("calibrated",a)]:
                now,fut,_,_,base1,base2=evaluate(orig,y,p,d)
                print("unchanged base",reader,"current",base1.mean(),"future",16*base2.mean())
                for label,pick in [("low",abs(z[p]).argmin(1)),("high",abs(z[p]).argmax(1))]:
                    q=now[np.arange(len(p)),pick]
                    k,l=robust(orig,y,p,pick,d)
                    print(label,"ideal hindsight blend",min(max(k/l,0),1),"k,l",k,l)
                    for upd,value in [("none",np.zeros_like(z)),("coin",z),
                                      ("vote",vote),("calib",a)]:
                        w=check(orig,value,y,p,pick,d)
                        if value is orig:
                            assert np.max(abs(w-fut[np.arange(len(p)),pick]))<1e-10
                        gain=q+16*w
                        print(label,upd,"per later, extra, total",
                              np.round([w.mean(),gain.mean(),(base1+16*base2+gain).mean()],6))


if __name__=="__main__":
    main(sys.argv[1])
