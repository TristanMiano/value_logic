"""P7-C010. Fork a functioning learner. Widen or teach one route."""
import numpy as np
from base import random,check_finite
from mlp import ten,torch,pack,init,run,forward,DEVICE
from gates import X,BATCH,gate,stream

ACTS=('stay','grow','give_self','give_auto','both','sham')


def expand(ps,keys,width,tag=0):
    # Top-left smaller learner is identical, including layer biases.
    # New units are live but cannot yet change the answer.
    n=ps[0].shape[-1]
    if width==n:
        return [x.detach().clone().requires_grad_() for x in ps]
    assert width>n
    sizes=[ps[0].shape[1],width,width,1]
    pars=pack([init(random(int(k),88,tag,width),sizes) for k in keys])
    with torch.no_grad():
        for src,dst in zip(ps,pars):
            dst[:,:src.shape[1],:src.shape[2]]=src
        pars[2][:,n:,:n]=0.
        pars[4][:,n:,:]=0.
    return pars


def family(keys,a,b,start,after,large=96,small=8,tag=0,acts=ACTS,finetune=.006,
           nwire=12):
    assert a+b<=nwire-2 and X.shape[1]==nwire
    P,Q=gate(a,b)
    stages=start+max(after)
    ix,signs=map(np.stack,zip(*(stream(int(k),stages,tag) for k in keys)))
    y=np.where((P[ix]>0)|(Q[ix]>0),1,signs)
    # No change to data after forking.
    ids=torch.as_tensor(ix.transpose(1,0,2).copy(),device=DEVICE)
    target=ten(y.transpose(1,0,2).copy()).unsqueeze(-1)
    xx=ten(X)
    base=pack([init(random(int(k),8,tag,small,2),(nwire,small,small,1)) for k in keys])
    def take(i,x,y):
        return x[ids[i-1]],y[i-1]
    def read(x):
        return lambda par: forward(x.expand(len(keys),-1,-1),par).squeeze(-1).cpu().numpy()
    (old,)=run(base,xx,target,[start],take,read(xx))
    def tick(i,x,y):
        return take(start+i,x,y)
    data={}
    for move in acts:
        x=X.copy()
        if move in ('give_self','both'):
            x[:,-2]=P
        if move in ('give_auto','both'):
            x[:,-1]=Q
        if move=='sham':
            x[:,-2:]*=-1.
        params=expand(base,keys,large if move=='grow' else small,tag)
        xx=ten(x)
        z=np.stack(run(params,xx,target,after,tick,read(xx),finetune))
        if move in ('stay','grow') and after[0]==0:
            np.testing.assert_allclose(old,z[0],atol=2.e-5,rtol=1.e-5)
        check_finite(z)
        data[move]=z
    return data


if __name__=='__main__':
    from gates import summarize
    keys=np.arange(1800,1816)
    for a,b in ((2,4),(4,6),(3,5)):
        print(a,b,flush=True)
        for act,z in family(keys,a,b,128,[0,64,128,256,512]).items():
            v=summarize(z,a,b)
            print(act,'price',v['bad'].mean(1).round(3),'error',v['rmse'].mean(1).round(3),flush=True)
