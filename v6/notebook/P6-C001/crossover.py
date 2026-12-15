"""Crossover portfolio. Each pair shares a complete prefix, and the two
last messages have identical standalone economic consequences.
"""
from reports import rng,signal,np,train,FEES,prob,checking,Model
from purchase_test import twins,test

NAMES=("buy_edge","buy_center","direct_edge","direct_center",
       "buy_plain","direct_plain","buy_cal","direct_cal","add")
LINEAR=("buy_cal","direct_cal")

def targeted(g,block,batch):
    # Force balance of the label even in the market where swapping the
    # continuation is worthless. Each selected pair has the same prefix.
    pairs=batch//16
    half=2*pairs  # two- and three-message cases
    m=(block,half)
    alt=g.choice([-1.,1.],size=m)
    lo=g.uniform(.45,.95,size=m)
    hi=g.uniform(1.25,1.78,size=m)
    large=np.arange(half)%2==1
    e=np.where(large,hi,lo)
    rho=e+g.uniform(.22,1.7,size=m)
    d=np.arctanh(np.tanh(e)/np.tanh(rho))
    sign=np.array([1.,-1.])
    prefix=alt[...,None]*rho[...,None]*sign+g.normal(scale=1.3,size=(*m,1))
    offset=alt[...,None]*d[...,None]*sign
    logs=lambda z:np.logaddexp(z[...,0],z[...,1])
    a,b=logs(prefix+offset),logs(prefix-offset)
    base=-.5*(a+b)
    t=g.uniform(.33,.80,size=m)
    wage=(e+t)*np.where((np.arange(half)//2)%2,1.,-1.)
    assert np.max(abs((a-b)/2-e))<1.e-11
    plus=np.stack((base[...,None]+offset,base[...,None]-offset),axis=2)
    two=g.normal(scale=.97,size=(*m,2))
    first=prefix*.5+two
    last=prefix-first
    other=g.normal(scale=1.6,size=(*m,2))
    def bundles(end):
        x=np.zeros((block,half,2,3,2))
        x[:,:pairs,:,0]=prefix[:,:pairs,None,:]
        x[:,:pairs,:,1]=end[:,:pairs]
        x[:,:pairs,:,2]=other[:,:pairs,None,:]
        x[:,pairs:,:,0]=first[:,pairs:,None,:]
        x[:,pairs:,:,1]=last[:,pairs:,None,:]
        x[:,pairs:,:,2]=end[:,pairs:]
        return x.reshape(block,2*half,3,2)
    return bundles(plus),bundles(plus+wage[...,None,None])

def make(seed,num,block,batch,names=NAMES):
    assert batch%64==0
    g=rng(seed,700+num)
    v=g.normal(scale=1.6,size=(block,batch,3,2))
    center,edge=targeted(g,block,batch)
    selected=batch//4
    times=np.ones((block,batch),dtype=int)
    times[:,batch//4:5*batch//8]=2
    times[:,5*batch//8:]=3
    place=slice(batch//2,3*batch//4)
    z=v.copy()
    w=v.copy()
    z[:,place]=center
    w[:,place]=edge
    use=(np.arange(3)[None,None,:,None]<times[:,:,None,None])
    r=[]
    for key in names:
        if key.endswith("plain"):
            y=v
        elif key.endswith("center") or key=="direct_cal":
            y=z
        else:
            y=w
        order=times
        state=(y*use).sum(2)
        label=prob(state)>.5 if key.startswith("direct") else checking(state)>.25
        if not key.endswith("plain"):
            choice=label[:,place].reshape(block,selected//2,2)
            assert np.all((choice[:,:,0]!=choice[:,:,1])==(key not in ("direct_edge","buy_center")))
            assert np.all(choice.sum((1,2))*2==selected)
        data=signal(y,seed)
        if key=="add":
            data[:,:,0]=signal(state,seed)
            order=np.ones_like(times)
        r.append((data,order,label,np.zeros_like(label),np.zeros_like(label)))
    return [np.stack(parts,axis=1) for parts in zip(*r)]

def fit(seed,width=2,steps=2048,names=NAMES):
    return train(seed,names,width=width,steps=steps,batch=128,make_data=make,style=LINEAR)

def pilot(seed,width=2,steps=2048):
    print(seed,"width",width,"accuracy 1 2 3 5 9; both 2 5; expected old loss 2 3; matched old loss 2 5")
    for name,net in zip(NAMES,fit(seed,width,steps)):
        r=test(seed,net,name if not name.startswith("direct") else "direct")
        print("%14s"%name,*["%.3f"%r[k] for k in "a1 a2 a3 a5 a9 b2 b5 r2 r3 h2 h5".split()])

if __name__=="__main__":
    import sys
    pilot(*map(int,sys.argv[1:]))
