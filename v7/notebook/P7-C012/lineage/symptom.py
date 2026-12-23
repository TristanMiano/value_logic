"""What the keepers' costly errors reveal. P7-C012 · Codex (GPT-6).

A report from a keeper costs one question. Counting uses or auditing
weather can have different costs. This file compares gross information.
"""
import sys
import numpy as np
import coast as c

P_A = np.array([.5,.5])
YOUNG = .75
P = np.kron([YOUNG,1-YOUNG],P_A)
REPORTS = 64
SIZES = [256, 32768]
ARMS = {4:("four","four_rare"),12:("twelve_usual","twelve")}
PHYS = 1 - (1-np.array([2.**-4,2.**-12]))**4


def worlds(keepers, setting):
    # keepers[0] measures young colonies, [1] mature, columns normal vs rare alarm.
    if setting=="mature":
        return P_A, np.stack((keepers[1],PHYS))
    if setting=="rotate":
        return P_A, np.stack(([YOUNG,1-YOUNG]@keepers,PHYS))
    if setting=="same":
        return P,np.stack((keepers.ravel(),np.tile(PHYS,2)))
    raise ValueError("unknown age rule")


def true_market(w, signal):
    # Pair tables for AA, AB and BB
    labels=np.stack((1-signal,signal),axis=1)
    pair=np.array([(labels[a]*w)@labels[b].T for a,b in ((0,0),(0,1),(1,1))])
    # Fractions of full-information gain on an amendment depending on the sky.
    prior=signal@w
    s=np.tile([1.,-1.],len(w)//2)
    centered=signal-prior[:,None]
    r=np.divide(centered,np.sqrt((prior*(1-prior))[:,None]),
                out=np.zeros_like(centered),where=((prior>0)&(prior<1))[:,None])
    weather=(r@(s*w))**2
    gram=(r*w)@r.T
    e=np.diag([1,-1])
    anti=(r*np.sqrt(w)).T@e@(r*np.sqrt(w))
    return pair,weather,gram,max(0,-np.linalg.eigvalsh(anti)[0])


def conditional(pair):
    # pair shape (...,3,2,2). Each clerk is sampled independently of each
    # other clerk conditional on the chosen environment. Estimate the
    # response rates of fresh A and B given the first observed label.
    aa,ab,bb=np.moveaxis(pair,-3,0)
    aa=(aa+aa.swapaxes(-1,-2))/2
    bb=(bb+bb.swapaxes(-1,-2))/2
    both=np.stack((np.stack((aa,ab),axis=-1),np.stack((ab.swapaxes(-1,-2),bb),axis=-1)),axis=-4)
    sums=both.sum(axis=-2)
    prob=np.divide(both[...,1,:],sums,out=np.full_like(sums,.5),where=sums>0)
    prior=np.stack((aa[...,1,:].sum(-1),bb[...,1,:].sum(-1)),axis=-1)
    return prior,prob


def matrix(prior,prob):
    # Centered gains for zero-cost comparisons of reports for the same ticket.
    # Conditional bid = 1/2 + sum_i (prob_i - 1/2) d_i/2.
    diff=prob[...,1,:]-prob[...,0,:]
    w=prior*(1-prior)
    return np.einsum("...ij,...ik,...i,i->...jk",diff,diff,w,[-1.,1.])/8


def utility(mat,d):
    return np.einsum("...i,...ij,...j->...",d,mat,d)


def select(mat):
    # Homogeneous quadratic on a square. A positive maximum has one
    # coordinate at an endpoint. Optimize the other along that edge.
    xx,xy,yy=mat[...,0,0],mat[...,0,1],mat[...,1,1]
    u=np.ones_like(xx)
    def free(z):
        return np.clip(np.divide(-xy,z,out=np.zeros_like(z),where=z<0),-1,1)
    options=np.stack([np.stack((a,b),axis=-1) for a,b in (
        (0*u,0*u),(u,u),(u,-u),(free(xx),u),(u,free(yy)))],axis=-2)
    scores=utility(mat[...,None,:,:],options)
    return np.take_along_axis(options,np.argmax(scores,-1)[...,None,None],axis=-2)[...,0,:]


def sale(mat,prior,truth,fit,d):
    # Realized advantage vs an A buyer with exact bids. The penalty for
    # errors in B bids is half their expected square at fees uniform on [0,1].
    err=((truth[1]-fit[:,1])*d[:,None,:]).sum(-1)/2
    price_cost=(err**2)@np.array([1-prior[1],prior[1]])/2
    return utility(mat,d)-price_cost


def evaluate(rng,keepers,setting):
    w,signals=worlds(keepers,setting)
    pair,weather,gram,gap=true_market(w,signals)
    p,q=conditional(pair)
    mat=matrix(p,q)
    d=select(mat)
    out=dict(keeper=weather[0],alarm=weather[1],repeat=gram[0,0],
             worst=gap,test=utility(mat,d))
    for n in SIZES:
        # Independent cohorts and simulated pair laws via exact multinomials.
        freq=np.stack([rng.multinomial(n,P0.ravel(),REPORTS)
                       for P0 in pair],axis=1).reshape(REPORTS,3,2,2)/n
        ph,qh=conditional(freq)
        dif=qh[:,:,1,:]-qh[:,:,0,:]
        a_chosen=(dif[:,0,0]>dif[:,1,1])
        de=select(matrix(ph,qh))
        out[f"ask_{n}"]=a_chosen.mean()
        out[f"loss_{n}"]=np.mean(weather.max()-weather[1-a_chosen.astype(int)])
        y=sale(mat,p,q,qh,de)
        out[f"net_{n}"]=y.mean()
        out[f"beats_{n}"]=(y>1e-9).mean()
        direct=sale(mat,p,q,qh,np.tile([0.,1.],(REPORTS,1)))
        out[f"direct_{n}"]=direct.mean()
    return out


def physical(b):
    # Value of full count vs only the alarm on one winter night.
    laws=np.array([c.law(b,c.ARMS[label].sky,.5) for label in ARMS[b]])
    def rel(x):
        return .5*((x[0]-x[1])**2/x.sum(0)).sum()
    alarm=laws[:,0]
    return rel(laws),rel(np.stack((alarm,1-alarm),axis=1))


def data(keys,offset):
    # 16 independent histories per roster. Each roster is its own finite
    # market held fixed while record panels and decision performance vary.
    settings={a:c.ARMS[a] for names in ARMS.values() for a in names}
    _,hist=c.trials(settings,keys,block=16)
    result={}
    for b,arms in ARMS.items():
        pairs=np.array([[hist[a,t,"pays"].reshape(-1,16).mean(1)
                         for a in arms] for t in (4,256)]).transpose(2,0,1)
        for i,keepers in enumerate(pairs):
            rng=np.random.Generator(np.random.PCG64DXSM([offset,i,b]))
            for setting in ("mature","same","rotate"):
                for name,x in evaluate(rng,keepers,setting).items():
                    result.setdefault((b,setting,name),[]).append(x)
    return {k:np.array(v) for k,v in result.items()}


if __name__=="__main__":
    if sys.argv[1:]!=["pilot"]:
        raise SystemExit("Use python -B symptom.py pilot")
    z=data(np.arange(400,784),999)
    for b in ARMS:
        print("physical",b,physical(b))
        for setting in ("mature","same","rotate"):
            print(b,setting,[(n,round(v.mean(),6)) for (a,s,n),v in z.items()
                             if a==b and s==setting])
