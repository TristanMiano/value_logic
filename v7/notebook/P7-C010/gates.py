"""Learning when a second route makes the first one redundant. P7-C010."""
import numpy as np
from base import random, check_finite
from mlp import ten,torch,pack,init,run,forward,DEVICE

N=12
C=2**N
X=(2*((np.arange(C)[:,None]>>np.arange(N))&1)-1).astype(np.float32)
BATCH=128
CHECK=(0,16,64,256,1024,4096)


def gate(a,b):
    return X[:,:a].prod(1), X[:,a:a+b].prod(1)


def truth(a,b):
    return 1.-(1.-a)*(1.-b)/8


def stream(key,n,tag=0):
    g=random(key,9,tag)
    xy=g.integers(C*2,size=(n,BATCH),dtype=np.int32)
    return xy//2,(xy%2)*2-1


def fit(keys,a,b,width,schedule=CHECK,depth=2,teaching='success',tag=0,rate=.006,
        inputs=None,extract=None):
    A,B=gate(a,b)
    if inputs is None:
        inputs=X
    sizes=[inputs.shape[1]]+[width]*depth+[1]
    params=pack([init(random(int(k),8,tag,width,depth),sizes) for k in keys])
    x=ten(inputs)
    ix,s=map(np.stack,zip(*(stream(int(k),max(schedule),tag) for k in keys)))
    if teaching=='success':
        y=np.where((A[ix]>0)|(B[ix]>0),1,s)
    else:
        y={'a':A,'b':B,'both':A*B}[teaching][ix]
    indices=torch.as_tensor(ix.transpose(1,0,2).copy(),device=DEVICE)
    yy=ten(y.transpose(1,0,2).copy()).unsqueeze(-1)
    def batch(step,x,y):
        return x[indices[step-1]],y[step-1]
    def readout(ps):
        if extract is not None:
            return extract(x,ps)
        return forward(x.expand(len(keys),-1,-1),ps).squeeze(-1).cpu().numpy()
    output=run(params,x,yy,schedule,batch,readout,rate)
    return np.stack(output)


def summarize(y,a,b):
    A,B=gate(a,b)
    p=(y.clip(-1,1)+1)*.5
    def mean(condition):
        return p[...,condition].mean(-1,dtype=float)
    p11=mean((A==1)&(B==1))
    p10=mean((A==1)&(B==-1))
    p01=mean((A==-1)&(B==1))
    p00=mean((A==-1)&(B==-1))
    return dict(bad=p11-p01,good=p10-p00,other=p11-p10,othergood=p01-p00,
                a=2*(p11-p01+p10-p00),b=2*(p11-p10+p01-p00),
                both=2*(p10-p00-p11+p01),
                rmse=np.sqrt(((p-truth(A,B))**2).mean(-1,dtype=float)))


def pilot():
    keys=np.arange(1000,1024)
    for a,b in ((2,4),(4,6),(3,5)):
        for w in (8,32,96):
            y=fit(keys,a,b,w)
            z=summarize(y,a,b)
            check_finite(y)
            print(a,b,w,flush=True)
            print(np.column_stack([np.mean(z[k],1) for k in
                   ('bad','good','other','a','b','both','rmse')]).round(3),flush=True)


if __name__=='__main__':
    pilot()
