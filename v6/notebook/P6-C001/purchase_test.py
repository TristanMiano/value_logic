"""Development test for deliberately matched old valuations."""
from reports import np,NAMES,rng,prob,checking,Model,train

def twins(seed,k,n=500,noise=1.):
    g=rng(seed,501+k)
    tau=g.uniform(.7,.9,n)
    total=g.uniform(.85,1.15,n)
    target=np.log(total[:,None]*np.stack((tau,1.-tau),axis=1))
    base=g.normal(scale=noise,size=(n,k,2))
    val=target[:,None,:]/k+base-base.mean(1,keepdims=True)
    z=np.vstack((val,val[:,:,::-1]))
    truth=np.repeat([True,False],n)
    right=(total/(1.+total))*(2*tau-1)
    return z,truth,np.tile(right,2)

def test(seed,net,key,n=500):
    model=Model(net,key,seed)
    out={}
    def old(z):
        answer=model.score(z)>0.
        p=prob(z.sum(1))
        delta=2*p-1 if key=="direct" else np.minimum(p,1.-p)-.25
        return np.mean(abs(delta)*(answer!=(delta>0)))
    for k in (1,2,3,5,9):
        z,truth,m=twins(seed,k,n)
        agree=model.task(z)
        flip=model.task(z,True)
        out["a"+str(k)]=np.mean(agree==truth)
        out["b"+str(k)]=np.mean((agree==truth)&(flip!=truth))
        out["edge"+str(k)]=1.-np.mean(m*(agree!=truth))/(.5*m.mean())
        out["h"+str(k)]=old(z)
        g=rng(seed,301+k)
        ordinary=g.normal(scale=1.6,size=(2*n,k,2))
        out["r"+str(k)]=old(ordinary)
    return out

def brief(seed,**kw):
    names=kw.get("names",NAMES)
    nets=train(seed,**kw)
    print("kind","acc 1 2 3 5 9     both 2 5    risk 1 2 3 5    matched 2 5")
    for name,net in zip(names,nets):
        result=test(seed,net,name)
        print("%10s"%name,*["%.3f"%result[k] for k in "a1 a2 a3 a5 a9 b2 b5 r1 r2 r3 r5 h2 h5".split()])

if __name__=="__main__":
    import sys
    brief(int(sys.argv[1]),steps=int(sys.argv[2]) if len(sys.argv)>2 else 2048)
