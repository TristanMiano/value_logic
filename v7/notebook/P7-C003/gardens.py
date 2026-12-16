"""Learning how much a set is worth, from single receipts. P7-C003, Codex (GPT-6)."""
import numpy as np
import torch
from torch import nn
torch.set_num_threads(1)


def simplex(d):
    a=np.eye(d+1)-1./(d+1.)
    return np.linalg.qr(a[:,:-1])[0]*np.sqrt((d+1.)/d)


def world(pairs,d,seed):
    rng=np.random.default_rng([30801,seed,d])
    raw=rng.normal(size=(pairs,d,d))
    q,r=np.linalg.qr(raw)
    rotations=q*np.sign(np.diagonal(r,axis1=-2,axis2=-1))[:,None,:]
    v=simplex(d)@rotations
    return np.stack([v,-v],axis=1).reshape(pairs*2,d+1,d).astype(np.float32)


def random_menus(rng,b,n,d,rich,same=False):
    # Menus are exchangeable, usually two points. The last point is
    # discarded *before* centering in every binary example.
    m=b//2 if same else b
    v=rng.standard_normal((m,n,3,d),dtype=np.float32)
    tri=rng.random((m,n))<rich
    mask=np.ones((m,n,3),np.float32)
    mask[:,:,2]=tri
    v-=((v*mask[...,None]).sum(2)/mask.sum(2)[...,None])[:,:,None,:]
    size=np.sqrt((v*v).sum(3))
    scale=rng.uniform(.25,1.,(m,n)).astype(np.float32)/(size*mask).max(2).clip(1.e-8)
    v*=scale[...,None,None]
    v*=mask[...,None]
    if same:
        return np.repeat(v,2,axis=0),np.repeat(mask,2,axis=0)
    return v,mask


def truth(x,u,mask=None):
    p=x@u.transpose(0,2,1)[:,None]
    if mask is not None:
        p=np.where(mask[...,None]>0,p,-1.e6)
    return p.max(axis=2)


def weight(rng,b,m,k):
    return nn.Parameter(torch.from_numpy(rng.standard_normal((b,m,k),dtype=np.float32)/np.sqrt(np.float32(m))))


class Max(nn.Module):
    # Independent linear features, then max, average. Learned feature
    # directions sum to zero. There are h projections in each network.
    def __init__(self,rng,b,d,h):
        super().__init__()
        self.w=weight(rng,b,d,h)

    def forward(self,x,mask):
        b,n,k,d=x.shape
        w=self.w-self.w.mean(2,keepdim=True)
        a=torch.bmm(x.flatten(1,2),w).view(b,n,k,-1)
        return (a-1.e4*(1.-mask[...,None])).amax(2).mean(2)


class Sets(nn.Module):
    # Ordinary sum pooling with biases and two learned ReLU stages.
    def __init__(self,rng,b,d,h):
        super().__init__()
        self.w=weight(rng,b,d,h)
        self.a=weight(rng,b,h,h)
        self.v=weight(rng,b,h,1)
        self.j=nn.Parameter(torch.zeros((b,1,h)))
        self.k=nn.Parameter(torch.zeros((b,1,h)))
        self.t=nn.Parameter(torch.zeros((b,1)))

    def forward(self,x,mask):
        b,n,k,d=x.shape
        a=torch.relu(torch.bmm(x.flatten(1,2),self.w)+self.j)
        z=(a.view(b,n,k,-1)*mask[...,None]).sum(2)
        r=torch.relu(torch.bmm(z,self.a)+self.k)
        return torch.bmm(r,self.v).squeeze(2)+self.t


@torch.no_grad()
def value(model,x,mask=None):
    if mask is None:
        mask=np.ones(x.shape[:3],np.float32)
    return model(torch.from_numpy(x),torch.from_numpy(mask)).numpy().clip(0.,1.)


def train(seed,pairs,d,kind,h,rich,steps,batch=48,full=False,users=None):
    u=world(pairs,d,seed) if users is None else users
    b=len(u)
    rng=np.random.default_rng([201222,seed,h,d])
    model=(Max if kind=='max' else Sets)(rng,b,d,h)
    rng=np.random.default_rng([465783,seed,d])
    opt=torch.optim.Adam(model.parameters(),lr=.024 if kind=='max' else .006)
    for t in range(steps+1):
        yield t,u,model
        if t==steps:
            return
        x,mask=random_menus(rng,b,batch,d,rich)
        # Only the value of the eventual choice, no identity or direction.
        receipts=truth(x,u,mask)
        j=rng.integers(d+1,size=(b,batch,1))
        target=receipts.mean(2) if full else np.take_along_axis(receipts,j,2).squeeze(2)
        forecast=model(torch.from_numpy(x),torch.from_numpy(mask))
        loss=((forecast-torch.from_numpy(target))**2).mean(1).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if t+1==3*steps//4:
            opt.param_groups[0]['lr']*=.2


def displays(u):
    base=np.repeat(u[::2],2,axis=0)
    return np.stack([base,-base],axis=1)


def pilot():
    for kind,h in [('max',2),('max',3),('max',8),('sets',16)]:
        for q in [0.,.5]:
            for i,u,m in train(3808,10,2,kind,h,q,600):
                if i in [0,128,600]:
                    x=displays(u)
                    b=value(m,x)
                    c=b[:,0]-b[:,1]
                    p=c[::2]-c[1::2]
                    r=np.random.default_rng(78861)
                    def err(f):
                        a,mask=random_menus(r,len(u),256,2,f,True)
                        return np.sqrt(((value(m,a,mask)-truth(a,u,mask).mean(2))**2).mean())
                    print(kind,h,q,i,*np.round([err(0.),err(1.),b.mean(),p.mean()/2,
                        abs(c).mean(),(p>.6).mean(),(c[::2]*c[1::2]<0.).mean()],3),flush=True)


if __name__=='__main__':
    pilot()
