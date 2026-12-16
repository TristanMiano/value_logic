"""Infinite archive with a discretized amendment. Historical center is the
additive comparison. Use centered_rank for the corrected rank law.
Codex (GPT-6), P7-C003."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtr
from measure import table
from contest import global_score,versus,linear


def personal(b,d):
    # Mid-tie probability X + d beats Y before incoming points.
    n=len(b)
    pos=lambda a:np.maximum(0.,a)
    out=np.full((n,n),.25 if d>0 else (.125 if d==0 else 0.))
    for x in [-b[:,None],b[:,None]]:
        out+=.125*pos(1.-np.maximum(x,-d))
        for y in [-b[None,:],b[None,:]]:
            out+=(pos(1.+d-y)**2-pos(x+d-y)**2-pos(d)**2+pos(x+d-1.)**2)/32.
    for y in [-b[None,:],b[None,:]]:
        out+=.125*pos(min(1.,d)-y)
    return out


def centered_rank(b,mu):
    u=.25*(1.-b*b)
    w=.5*(.2*b+.8*mu)
    return .5*(w[:,None]-w[None,:])+(.5+2.*np.outer(w,w))*(u[:,None]-u[None,:])


def kernel(b,mu):
    s=.2*b+.8*mu
    z=np.stack([(1-s)*.25,.5+0*s,(1+s)*.25])
    out=np.zeros((len(b),len(b)))
    for i in range(3):
        for j in range(3):
            out+=np.outer(z[i],z[j])*personal(b,i-j)
    assert np.max(abs(out+out.T-1.))<1.e-12
    for i,j in [(0,6),(1,len(b)//2),(len(b)-1,len(b)//2+4)]:
        assert abs(out[i,j]-float(versus(global_score(b[i],s[i]),
            global_score(b[j],s[j]))))<1.e-11
    return out-.5


def reflect(b):
    grid=np.concatenate([[-1.],.5*(b[1:]+b[:-1]),[1.]])
    def prob(v):
        return np.diff(ndtr((v[:,None]-b[None,:])/.12),axis=0)
    m=prob(grid)-prob(2.-grid)-prob(-2.-grid)
    assert np.allclose(m.sum(axis=0),1.)
    return m


def simulate(n,mode):
    rows=[]
    b=np.linspace(-1.,1.,n)
    if mode!='center':
        chance=kernel if mode=='raw' else centered_rank
        w=chance(b,0.)
        left,right=chance(b,-1.),chance(b,1.)
        v=(right-left)*.5
        u=(right+left)*.5-w
    else:
        w=4.*linear(b[:,None],b[None,:],.2,0.)
        u=v=w*0.
    T=reflect(b)
    p=np.zeros(n)
    p[n//2]=1.
    for j in range(20481):
        mu=p@b
        adv=w@p+mu*(v@p+mu*(u@p))
        new=p*(1.+2.*adv)
        assert abs(new.sum()-1.)<1.e-10 and new.min()>-1.e-15
        if j in (0,64,1024,4096,4608,8192,20480):
            rows.append(dict(rule=mode,points=n,turn=j,avg=mu,price=p@(b*b)*.25,
                old=p[n//2],advantage=adv[n//2],best=b[adv.argmax()],
                selection=new@b-mu))
        p=(.96*new+.04*(T@new)) if j<4096 else new
        p/=p.sum()
    return rows


if __name__=='__main__':
    total=[]
    for m in ['raw','center']:
        for n in [41,81,161,321]:
            total.extend(simulate(n,m))
    table(Path(sys.argv[1]),'mixture',total)
    table(Path(sys.argv[1]),'mixture_rank',[row for n in (41,81,161,321) for row in simulate(n,'centered_rank')])
