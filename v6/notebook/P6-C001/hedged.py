"""Learning to price the third-order risk retained after hedging simpler ones."""
from dataclasses import dataclass
import numpy as np
from jobs import (Arm, Network, initial, record, rand, frame, first_order)
from twins import options

R=.20


@dataclass
class Hedged(Network):
    normalize:bool=False

    def __call__(self,u,v):
        u,v=np.broadcast_arrays(u,v)
        out=first_order(u,v)
        a,b=u[...,1:]/R,v[...,1:]/R
        if self.normalize:
            sa=np.linalg.norm(a,axis=-1,keepdims=True)
            sb=np.linalg.norm(b,axis=-1,keepdims=True)
            change=sa*sb*super().__call__(a/np.maximum(sa,1.e-12),b/np.maximum(sb,1.e-12))
        else:
            change=super().__call__(a,b)
        out[...,1:]+=R*R*change
        return out


def signs(g,n,unit):
    x=g.normal(size=(n,3))
    x/=np.linalg.norm(x,axis=1,keepdims=True)
    if not unit:
        x*=g.uniform(.3,1.34,size=(n,1))
    return x


def teaching(arm,stream,n,unit=False):
    # Subtracting the earlier mean is a trade in the sure job.
    # Rates .5 + 2R*x @ O[1:] stay in [0,1] for each profile.
    o=frame(arm.seed) if arm.tied and arm.training!="varied" else arm.o
    g=rand(arm.seed,2000+stream)
    v=record(arm.test,frame(arm.seed))[1:]/R
    a,b,c=[signs(g,n,unit) for _ in range(3)]
    test=np.broadcast_to(v,a.shape)
    z=c if arm.training=="varied" else test
    # The one paid scalar is the centered triple product. It can
    # equivalently be obtained by subtracting known pair and single terms.
    target=(2*a@o[1:])*(2*b@o[1:])*(2*z@o[1:])
    return a,b,c,test,target.mean(1,keepdims=True)


def train_centered(arms, widths=(48,), steps=2048, batch=64, peak=.006, activation="relu",
                   factor3=1.,factor4=1., keep=(),block=128,device="cpu",normalize=False):
    """The network sees vectors of earlier price contrasts under a fixed size convention."""
    import torch
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32=False
    assert steps%block==0
    def arr(seq):
        return torch.as_tensor(np.stack(seq),dtype=torch.float32,device=device)
    shape=(6,)+tuple(widths)+(3,)
    ps=[arr(x).requires_grad_() for x in zip(*(initial(a,shape) for a in arms))]
    opt=torch.optim.Adam(ps,lr=peak,fused=device=="cuda")
    activate={"relu":torch.relu,"tanh":torch.tanh,"silu":torch.nn.functional.silu}[activation]
    def mlp(x):
        for j in range(0,len(ps)-2,2):
            x=activate(torch.bmm(x,ps[j])+ps[j+1][:,None,:])
        return torch.bmm(x,ps[-2])+ps[-1][:,None,:]
    def combine(u,v):
        if normalize:
            su,sv=u.norm(dim=2,keepdim=True),v.norm(dim=2,keepdim=True)
            u,v=u/su,v/sv
        left,right=mlp(torch.cat([torch.cat([u,v],2),torch.cat([v,u],2)],1)).chunk(2,1)
        return (left+right)*(su*sv/2 if normalize else .5)
    def score(a,b):
        return (a*b).sum(-1)
    use_pivot=arr([a.training!="varied" for a in arms])[:,None]
    use_tri=arr([a.training in ("three","four","varied") for a in arms])[:,None]
    use_four=arr([a.training=="four" for a in arms])[:,None]
    for n in range(steps//block):
        tasks=[teaching(a,n,batch*block,normalize) for a in arms]
        data=[arr(seq).reshape(len(arms),block,batch,-1) for seq in zip(*tasks)]
        opt.param_groups[0]["lr"]=peak*(.02+.98*np.cos(max(0.,2*(n+1)*block/steps-1)*np.pi/2)**2)
        for j in range(block):
            x,y,z,b,t=[d[:,j] for d in data]
            target=t[:,:,0]
            opt.zero_grad(set_to_none=True)
            xy,xz,yb,zb=combine(torch.cat([x,x,y,z],1),torch.cat([y,z,b,b],1)).chunk(4,dim=1)
            label=((score(xy,b)-target).square()+(score(yb,x)-target).square())/2
            actual=(score(xy,z)-target).square()
            third=score(xy,z)-score(xz,y)
            fourth=score(xy,zb)+score(x,y)*score(z,b)-score(xz,yb)-score(x,z)*score(y,b)
            loss=use_pivot*label+(1-use_pivot)*actual
            loss=loss+factor3*use_tri*third.square()+factor4*use_four*fourth.square()
            loss.mean(1).sum().backward()
            opt.step()
        tick=(n+1)*block
        if tick in keep or tick==steps:
            weights=[p.detach().cpu().double().numpy() for p in ps]
            yield tick,[Hedged(a,list(w),activation,normalize) for a,w in zip(arms,zip(*weights))]


if __name__=="__main__":
    from jobs_pilot import pilot
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--activation", default="relu")
    p.add_argument("--width",type=int,default=32)
    p.add_argument("--steps",type=int,default=2048)
    p.add_argument("--n",type=int,default=1)
    p.add_argument("--normalize",action="store_true")
    p.add_argument("--arms",nargs="+",default=["paid","three","four","four_tied","varied"])
    a=p.parse_args()
    arms=[Arm(i,name.split("_")[0],name.endswith("_tied"),twin)
          for name in a.arms for i in range(401,401+a.n) for twin in (False,True)]
    print("Arm | mean margin, challenge score, normalized loss, soft rms, Boolean AND, parity")
    for step,models in train_centered(arms,steps=a.steps,widths=[a.width],activation=a.activation,
                                      batch=64,keep=(a.steps//2,),normalize=a.normalize):
        for name in a.arms:
            ds=[np.r_[np.array(options(f,f.arm))[[0,1,3]],pilot(f,f.arm)[[3,6,8]]]
                for f in models if f.arm.name==name]
            print(step,name,np.mean(ds,0).round(5),flush=True)
