"""Compose opposed answers with additive or common assignment rights."""
import sys
from pathlib import Path
import numpy as np
from dispatcher import SEEDS,Pairs,file,A,B,U,rng,save,ALL
from dispatch_scope import location

SERVICES=("A","reverse","both","query","error","adapt","values","rounded","direct")
FEES={"A":.01,"reverse":.01,"both":.03,"query":.015,
      "error":.015,"adapt":.03,"values":.04,"rounded":.04,"direct":.01}
MENUS={
    "supplement":("A","both","adapt","values"),
    "request":("A","reverse","both","query","values"),
    "cheap":("A","reverse","both","query","values","direct")
}


def mask(p,seed,stage,k):
    order=rng(seed,7600+stage).permuted(np.tile(np.arange(8),(len(p.l),1)),axis=1)
    return order<k


def ask(p,m,x):
    u=m@np.left_shift(3,2*np.arange(8))
    left=((65535^p.l)&u)|(p.r&(65535^u))
    right=((65535^p.r)&u)|(p.l&(65535^u))
    return x[left]-x[right],U[left,0]-U[right,0]


def task(seed,stage,n):
    p=Pairs(seed,8100+stage,n)
    t=rng(seed,9100+stage)
    p.coins=t.choice((-1,1),size=(7,n))
    return p


def evaluate(p,seed,stage,k,shared,x,y):
    m=mask(p,seed,stage,k)
    v,c=ask(p,m,x)
    wrong,_=ask(p,np.roll(m,2,axis=1),x)
    assert ((v*c>0)|(c==0)).all()
    def service(i):
        return np.where(m,B[i],-A[i]).sum(1)
    np.testing.assert_array_equal(service(p.l)-service(p.r),c)

    def capped(a):
        return np.minimum(a[ALL^65535],2*k-a)
    def difference(a):
        return a[p.l]-a[p.r]
    def sign(j,a):
        return np.where(a==0,p.coins[j],np.sign(a)).astype(int)

    d=difference(capped(U[:,0])) if shared else c
    vote=sign(0,difference(x))
    alt=sign(1,difference(x[ALL^65535]))
    base=sign(2,v)
    error=sign(3,wrong)
    if shared:
        binned=difference(capped(np.round(x*4).clip(-4,4)*2))
        recovered=difference(capped(np.round(y*4)*2))
        assert (recovered==d).all()
    else:
        binned=base
        recovered=base
    bonus=sign(4,recovered)
    raw=sign(5,binned)
    oracle=sign(6,d)
    return d/16,dict(A=(vote,),reverse=(alt,),both=(vote,alt),
           query=(base,),error=(error,),adapt=(vote,base),values=(vote,bonus),
           rounded=(vote,raw),direct=(oracle,))


def customer(data):
    d,services=data
    def code(bits):return sum((s>0)*2**i for i,s in enumerate(bits))
    return {name:np.sign(np.bincount(code(bits),weights=d,minlength=2**len(bits)))
           for name,bits in services.items()}


def score(data,rules):
    d,services=data
    rows=[]
    for name,bits in services.items():
        code=sum((s>0)*2**i for i,s in enumerate(bits))
        rows.append([(rules[name][code]*d).mean(),(bits[0]*d).mean(),
                     ((bits[-1]*d<0)).mean()])
    return np.array(rows)


def record(work,seed):
    with np.load(location(work,seed)) as data:
        y=data["count"]
    x=np.load(file(work,seed,64))[-1]
    pools=[task(seed,i,n) for i,n in enumerate((4096,8192,32768))]
    results=[]
    for shared in (False,True):
        for k in (0,2,4,6,8):
            sessions=[evaluate(p,seed,i,k,shared,x,y) for i,p in enumerate(pools)]
            rule=customer(sessions[0])
            results.append([score(case,rule) for case in sessions[1:]])
    np.save(work/"dispatch"/f"compose_{seed}.npy",np.array(results))


def report(work,dest):
    data=np.stack([np.load(work/"dispatch"/f"compose_{s}.npy") for s in SEEDS])
    services=[]
    choices=[]
    for i in range(10):
        keys=dict(world="fixed" if i<5 else "shared",k=(i%5)*2)
        for j,name in enumerate(SERVICES):
            y=data[:,i,1,j]
            services.append(dict(**keys,service=name,free=y[:,0].mean(),
                se=y[:,0].std(ddof=1)/8,command=y[:,1].mean(),error=y[:,2].mean()))
        for q in (0.,.2,.5,1.):
            v=data[:,i,:,:,0]*(1-q)+q*data[:,i,:,:,1]
            for label,menu in MENUS.items():
                ids=[SERVICES.index(name) for name in menu]
                fees=np.array([FEES[name] for name in menu])
                a=np.concatenate([np.zeros(v.shape[:2]+(1,)),v[:,:,ids]-fees],axis=2)
                c=a[:,0].argmax(1)
                net=a[np.arange(len(c)),1,c]
                d={name:int(sum(c==menu.index(name)+1)) if name in menu else ""
                   for name in SERVICES}
                choices.append(dict(**keys,q=q,menu=label,earn=net.mean(),
                       regret=(a[:,1].max(1)-net).mean(),decline=sum(c==0),**d))
    save(dest/"compose.csv",services)
    save(dest/"compose_menu.csv",choices)


if __name__=="__main__":
    work=Path(sys.argv[2])
    if sys.argv[1]=="run":
        for seed in range(*map(int,sys.argv[3:5])):record(work,seed)
    elif sys.argv[1]=="report":report(work,Path(sys.argv[3]))
    else:raise ValueError(sys.argv[1])
