"""Opening choices in two independent matches on the same board."""
from dataclasses import dataclass
import numpy as np
import torch
from torch import nn

torch.set_num_threads(1)
N = 7
JOBS = np.arange(1,32,2)
SCHOOLS = ('win','points','lose','four','turn','repeat','copy','blank')
T = len(SCHOOLS)-1
# The final treatment is an untrained network. See plan.md for the other rewards.
# Convention: x,y scores. Angle index k corresponds to 2 pi k/32.


def board(key,n):
    return np.random.default_rng(key).integers(-65536,65537,(n,N,2))/65536


def bids(x,directions):
    """Exact thrower gets first pick and maximizes margin against resistance."""
    a=np.pi/16*np.asarray(directions)
    # Dyadic lot and exchange units preserve exact strategic ties.
    v=x@(np.rint(4096*np.stack([np.cos(a),np.sin(a)]))/4096)
    # difference from perspective of mover when interval (i,i+size) remains
    d=v
    for size in range(2,N):
        d=np.maximum(v[:,:N+1-size]-d[:,1:],v[:,size-1:]-d[:,:-1])
    return np.stack([v[:,0]-d[:,1],v[:,-1]-d[:,0]],axis=-1) # game,task,action


def offers(key,n):
    x=board(key,n)
    y=bids(x,JOBS)
    return x,y[...,0]-y[...,1]


def both(x):
    return np.stack([x,x[:,::-1]],1).reshape(len(x),2,-1).astype(np.float32)


def course(key,n):
    x=board(key,n)
    margins=bids(x,[0,8,16,24])
    turn=np.arange(n)%4
    varied=margins[np.arange(n),turn]
    labels=np.stack([np.sign(margins[:,0]),margins[:,0],np.sign(margins[:,2]),varied,
                     np.sign(varied),margins[:,0],np.sign(margins[:,0])],0)
    scale=labels.std(axis=(1,2),keepdims=True)
    norm=labels/scale
    return both(x),norm,turn,scale


class School(nn.Module):
    """One endpoint value with shared orientation. One active output per training board."""
    def __init__(self,w,reps):
        super().__init__()
        rng=np.random.default_rng(reps)
        self.weights=nn.ParameterList()
        self.bias=nn.ParameterList()
        for p,q in [(N*2,w),(w,w),(w,4)]:
            arr=rng.normal(0,(2/p)**.5,(1,p,q)).astype(np.float32)
            self.weights.append(nn.Parameter(torch.tensor(np.repeat(arr,T,axis=0))))
            self.bias.append(nn.Parameter(torch.zeros(T,1,q)))

    def forward(self,x):
        layers=[]
        for w,b in zip(self.weights,self.bias):
            x=x@w+b
            layers.append(x)
            x=x.relu()
        return layers[0].relu(), layers[1].relu(), layers[2]


@dataclass
class Fit:
    network: School
    blank: School
    scale: np.ndarray

    def read(self,x):
        z=both(x).reshape(1,-1,N*2)
        with torch.no_grad():
            z=torch.tensor(z)
            a,b,out=self.network(z)
            untrained=self.blank(z)
            feats=[]
            for h,h0 in zip((a,b),untrained):
                rep=torch.cat([h,h0[:1]],axis=0).numpy().astype(float).reshape(len(SCHOOLS),len(x),2,-1)
                feats.append(rep)
            y=out.numpy().reshape(T,len(x),2,-1)*self.scale[:,:,:,None]
        return feats,y


def school(data,init,w=32,steps=512,batch=128):
    net=School(w,init)
    opt=torch.optim.Adam(net.parameters(),lr=.004)
    x,label,turn,scale=course(data,steps*batch)
    x=torch.tensor(x)
    y=torch.tensor(label,dtype=torch.float32)
    out_idx=np.zeros((T,batch,2,1),dtype=int)
    out_idx[3:,:,:,0]=turn[:batch,None]
    index=torch.tensor(out_idx,dtype=torch.int64)
    assert batch%4==0
    for j in range(steps):
        rows=slice(j*batch,(j+1)*batch)
        q=net(x[rows].reshape(1,-1,N*2))[-1].view(T,batch,2,4)
        loss=((q.gather(-1,index).squeeze(-1)-y[:,rows])**2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return Fit(net,School(w,init),scale)


def ridge(h,delta,l=0.05):
    """Array of schools, observations, features."""
    g=h.transpose(0,2,1)@h
    p=np.trace(g,axis1=1,axis2=2)
    return np.linalg.solve(g+l*p[:,None,None]*np.eye(h.shape[-1]),h.transpose(0,2,1)@delta)


def contrasts(teacher,x,layer=-1):
    f=teacher.read(x)[0][layer]
    return f[:,:,0]-f[:,:,1]


def combos(teachers,key,n=256,m=4096,layer=-1):
    x,delta=offers(key,m)
    h=np.stack([contrasts(fit,x,layer) for fit in teachers])
    pred=[]
    for client in range(2):
        z,t=offers(key+client+1,n)
        arms=[]
        for fit,test in zip(teachers,h):
            train=contrasts(fit,z,layer)
            arms.append((test@ridge(train,t))>0)
        pred.append(np.stack(arms))
    return np.stack(pred),delta


def correct(pred,delta):
    return ((pred==(delta>0))|(delta==0)).astype(float)


def cov(correct):
    left,right=correct
    da=left[0]-left[1]
    db=right[0]-right[1]
    return (da.transpose(0,2,1)@db)/(da.shape[1]*2)


def runpilot(key):
    ts=[school(key*100+j,key*100+j+5) for j in range(2)]
    pred,t=combos(ts,key*100+10)
    c=correct(pred,t)
    v=cov(c)
    gain=((2*c-1)*np.abs(t)).sum(-2)/np.abs(t).sum(0)
    print("school   task gain, accuracy, reversal odd jobs, covariance of success")
    for i,s in enumerate(SCHOOLS):
        print(s, np.round(gain[:,:,i].mean(),4),np.round(c[:,:,i].mean(),4),
              np.round(gain[:,:,i].mean((0,1)),3),np.round([np.trace(v[i][:,(np.arange(16)+j)%16])/16 for j in range(9)],4))


if __name__=='__main__':
    runpilot(10)
