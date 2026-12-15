"""Return a public message with the learner's own stated judgments.

Naive, right, left and both changes remain distinct. Actual decisions
always use the learned operator except for explicit external comparisons.
"""
from and_test import (np,ASK,TABLE,BITS,NAMES,fit,rng,Model,readout,
                      state,make_bank,and_test)
MEASURE=np.array([[1.,.08],[.08,1.]])
LOW=.09
HIGH=1.08

def apply(model,h,shift):
    # shift has the same prefix dimensions as h. It is a physical
    # message expressed in nominal log likelihood coordinates.
    return model.read(model.merge(h,model.encode(shift)))>0

def issue(bits):
    return np.log(np.where(bits,.96,.135))

def prices(model,h,steps=6):
    """Price in two directions. No fitted coefficients, outcomes or target trials."""
    b=(1. if model.key.startswith("direct") else 1./3.)
    lower=np.full((*h.shape[:-1],2),np.log(LOW*1.08))
    upper=np.full_like(lower,np.log(HIGH*1.08))
    mask=np.log(MEASURE*b)
    old=np.repeat(h[...,None,:],2,axis=-2)
    for _ in range(steps):
        mid=.5*(lower+upper)
        bit=apply(model,old,mask-mid[...,None])
        lower=np.where(bit,mid,lower)
        upper=np.where(bit,upper,mid)
    value=np.exp((lower+upper)/2)@np.linalg.inv(MEASURE)
    return np.log(np.clip(value,LOW,HIGH))

def retest(model,k=2,n=64):
    g=rng(model.seed,4100+k)
    a,b=[make_bank(g,k,n) for _ in (0,1)]
    u,v=state(model,a),state(model,b)
    left,right=readout(model,u),readout(model,v)
    x,y=issue(left),issue(right)
    s,t=prices(model,u),prices(model,v)
    data={}
    data["external"]=np.all((left[:,:,None,:]&right[:,None,:,:])==BITS,axis=-1).mean()
    for name,p,q in (("native",u,v),("left",model.encode(x),v),
                     ("right",u,model.encode(y)),("both",model.encode(x),model.encode(y)),
                     ("prices",u,model.encode(t)),("oracle",u,model.encode(b.sum(2)))):
        w=model.merge(np.repeat(p[:,:,None,:],4,2),np.repeat(q[:,None,:,:],4,1))
        good=(readout(model,w)==BITS)
        data[name]=good.all(3).mean()
        data[name+"_all"]=good.all((1,2,3)).mean()
    return data

def shadow(model,k=2,n=768,steps=6):
    g=rng(model.seed,7000+k)
    direct=model.key.startswith("direct")
    def one():
        target=g.uniform(np.log(LOW),np.log(HIGH),size=(n,2))
        noise=g.normal(size=(n,k,2))
        raw=target[:,None,:]/k+noise-noise.mean(1,keepdims=True)
        h=model.summarize(raw)
        x=prices(model,h,steps)
        small=issue(readout(model,h))
        return target,h,x,small
    a,u,x,s=one()
    b,v,y,t=one()
    # The test report is independent of the two earlier histories.
    # Many stakes, different from the old price questions.
    m=g.uniform(-.7,2.7,size=(n,2))
    def value(odds):
        p=np.exp(odds).sum(1)
        return ((p-1)/(p+1)) if direct else np.minimum(1.,p)/(1.+p)-.25
    out={}
    sign=value(a+b+m)
    def add(name,positive):
        error=positive!=(sign>0)
        out[name]=np.mean(abs(sign)*error)
        out[name+"_miss"]=np.mean(error)
    for tag,first,last in (("native",u,v),("left",model.encode(x),v),
                           ("right",u,model.encode(y)),("both",model.encode(x),model.encode(y)),
                           ("coarse",u,model.encode(t)),("fixed",u,model.encode(b)),
                           ("replace",model.encode(a),model.encode(b))):
        add(tag,apply(model,model.merge(first,last),m))
    add("external",value(x+y+m)>0)
    add("simple",value(s+t+m)>0)
    add("always",np.ones(n,bool))
    add("never",np.zeros(n,bool))
    out["rmse"]=np.mean(((np.exp(x)-np.exp(a))**2+(np.exp(y)-np.exp(b))**2)/2)**.5
    out["logrmse"]=np.mean(((x-a)**2+(y-b)**2)/2)**.5
    out["lookup"]=np.mean(((np.exp(s)-np.exp(a))**2+(np.exp(t)-np.exp(b))**2)/2)**.5
    return out

def pilot(seed):
    for name,net in zip(NAMES,fit(seed,width=4)):
        if name not in ("buy_edge","direct_center","direct_edge","buy_center"):
            continue
        model=Model(net,name,seed)
        for k in (2,):
            r=retest(model,k)
            print(name,"logic",*["%.4f"%r[v] for v in "native left right both prices oracle external native_all right_all both_all".split()])
            s=shadow(model,k)
            print(name,"work",*["%.5f"%s[v] for v in "native left right both coarse fixed replace external simple rmse lookup".split()])

if __name__=="__main__":
    import sys
    pilot(int(sys.argv[1]))
