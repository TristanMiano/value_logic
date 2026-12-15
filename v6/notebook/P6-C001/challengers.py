"""Teach using two sharply different interpretations of the same question."""
from reports import rng,signal,np,train,FEES,prob,checking
from purchase_test import test

NAMES=("ordinary","single_out","balanced","double","linear","selected","direct_plain","direct_linear")
LINEAR=("linear","selected","direct_linear")

def sample(seed,num,block,batch,names=NAMES):
    g=rng(seed,200+num)
    size=(block,batch)
    v=g.normal(scale=1.6,size=(*size,3,2))
    fee=g.integers(2,size=size)
    times=np.ones(size,dtype=int)
    times[:,batch//4:]=2
    times[:,batch//2:]=3
    i=np.arange(3)
    use=i[None,None,:,None]<times[:,:,None,None]
    pos=(batch//4)
    choice=np.arange(batch)%4
    active=(np.arange(batch)>=pos)&(choice<2)
    qualify=np.broadcast_to(active[None,:,None,None],use.shape)&(times[:,:,None,None]==i[None,None,:,None]+1)
    sign=g.choice([-1,1],size=(*size,1,1))*np.array([1.,-1.])
    # Independent one-cause challenges or matched orientations in
    # which the same pair of individual report values entails
    # different buying decisions under re-pairing.
    single=np.where(sign>0,g.uniform(-2,2,size=(*size,1,1)),
                    g.uniform(-6,-4,size=(*size,1,1)))
    prefix=(v*(i[None,None,:,None]+1<times[:,:,None,None])).sum(axis=2,keepdims=True)
    orientation=np.sign(prefix[:,:,:,0:1]-prefix[:,:,:,1:2])*np.array([1.,-1.])
    diff=g.uniform(.7,2.,size=(*size,1,1))
    favor=orientation*diff
    # Given this prefix, either broadly favor the already stronger
    # cause or favor the weaker. Choose the common shift to make
    # the second case enter the buying interval, the first often exit.
    strong=prefix+favor
    weak=prefix-favor
    a=np.logaddexp(strong[:,:,:,0:1],strong[:,:,:,1:2])
    b=np.logaddexp(weak[:,:,:,0:1],weak[:,:,:,1:2])
    shift=np.log(3.)-.5*(a+b)
    balanced=shift+favor*g.choice([-1,1],size=(*size,1,1))
    result=[]
    for key in names:
        y=v
        if key!="ordinary" and key!="linear":
            msg=single if key=="single_out" else balanced
            y=np.where(qualify,msg,v)
        z=(y*use).sum(2)
        ids=fee if key=="double" else np.zeros_like(fee)
        labels=(prob(z)>.5) if key.startswith("direct") else (checking(z)>FEES[ids])
        result.append([signal(y,seed),times,labels,ids,np.zeros_like(fee)])
    return [np.stack(items,axis=1) for items in zip(*result)]

def pilot(seed,width=2,steps=2048):
    nets=train(seed,NAMES,width=width,steps=steps,make_data=sample,style=LINEAR)
    print("seed",seed,width,"a1 a2 a3 a5 a9 b2 b5 r1 r2 r3 r5 h2 h5")
    for name,net in zip(NAMES,nets):
        v=test(seed,net,name if not name.startswith("direct") else "direct")
        print("%14s"%name,*["%.3f"%v[k] for k in "a1 a2 a3 a5 a9 b2 b5 r1 r2 r3 r5 h2 h5".split()])

if __name__=="__main__":
    import sys
    pilot(*map(int,sys.argv[1:]))
