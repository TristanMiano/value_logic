"""P6-C001. Pricing projects made of projects.

The learner sees scalar price data in equivalent coordinates. The physical
rates, rotation, and exact operations below are used only to set labels,
generate test cases and score results. Rows are jobs; column zero of a
price profile is its value. The common condition has four equally likely
values. Each task instance is fresh conditional on this shared condition.
"""
from dataclasses import dataclass
import numpy as np

UNIT = np.array([1.,0.,0.,0.])
STRONG = np.array([.2,.4,.6,.8])
TIED = .5+np.array([-1.,-1.,-1.,3.])/np.sqrt(60.)
# Matched first and second moments


def rand(seed, stream):
    return np.random.default_rng([seed,72,stream])


def frame(seed):
    """Unknown orthogonal profile coordinates; the sure job is e_0."""
    lower = rand(seed,1).normal(size=(3,4))
    q,r=np.linalg.qr(np.vstack([np.ones(4),lower]).T)
    o=(q*np.sign(r.diagonal())).T
    assert np.max(abs(o[0]-.5))<1e-12
    return o


def reflection(b):
    axis=(b-.5)/np.linalg.norm(b-.5)
    return 2*(.25*np.ones((4,4))+np.outer(axis,axis))-np.eye(4)


def record(z, o):
    # Equivalent to querying prices against the sure job and three
    # reference projects with physical rates .5 + .44 times a frame row.
    return z @ o.T / 2


def from_prices(z,o):
    a=np.vstack([np.ones(4),.5+.44*o[1:]])
    paid=z @ a.T / 4
    return np.column_stack([paid[:,0],(paid[:,1:]-.5*paid[:,:1])/.22])


def truth(u,o):
    return 2*u @ o


def profiles(g,n,anchors=False):
    """Generate a profile distribution independent of the unknown frame."""
    t=g.uniform(.10,.90,(n,1))
    rad=g.uniform(.60,.99,(n,1))*np.minimum(t,1.-t)/np.sqrt(3)
    delta=g.normal(size=(n,3))
    ordinary=np.column_stack([t,delta*rad/np.linalg.norm(delta,axis=1,keepdims=True)])
    if anchors:
        # Calibration cards with known pair prices. No labelled conditions.
        cards=np.vstack([np.zeros(4),UNIT,
                         np.column_stack([np.full(3,.5),np.eye(3)*.22])])
        idx=g.integers(0,32,n)
        mask=idx<5
        ordinary[mask]=cards[idx[mask]]
    return ordinary


def evaluate_true(u,v,o):
    return record(truth(u,o)*truth(v,o),o)


def pair(u,v):
    return (u*v).sum(-1)


@dataclass(frozen=True)
class Arm:
    seed:int
    training:str
    tied:bool=False
    twin:bool=False

    @property
    def o(self):
        return frame(self.seed) @ (np.eye(4) if not self.twin else reflection(self.test))

    @property
    def name(self):
        return self.training+("_tied" if self.tied else "")

    @property
    def test(self):
        return TIED if self.tied else STRONG


@dataclass
class Network:
    arm:Arm
    params:list
    activation:str="relu"

    def __call__(self,u,v):
        u,v=np.broadcast_arrays(u,v)
        def evaluate(x):
            for j in range(0,len(self.params)-2,2):
                x=x@self.params[j]+self.params[j+1]
                if self.activation=="relu":
                    x=np.maximum(x,0.)
                elif self.activation=="tanh":
                    x=np.tanh(x)
                elif self.activation=="silu":
                    x=x/(1+np.exp(-x))
                else:
                    raise KeyError(self.activation)
            return x@self.params[-2]+self.params[-1]
        x=np.concatenate([u,v],axis=-1)
        y=np.concatenate([v,u],axis=-1)
        return (evaluate(x)+evaluate(y))/2


def training(arm,stream,n):
    o=frame(arm.seed) if arm.tied and arm.training!="varied" else arm.o
    b=record(arm.test,frame(arm.seed))
    g=rand(arm.seed,1000+stream)
    u,v,z=[profiles(g,n,True) for _ in range(3)]
    joint=truth(u,o)*truth(v,o)
    pay=((joint*truth(z,o)).mean(1) if arm.training=="varied"
         else (joint*arm.test).mean(1))
    return u,v,z,np.broadcast_to(b,u.shape),pay[:,None]


def first_order(u,v):
    # Keep the three pair contributions but omit the interaction of
    # condition-specific deviations from the mean.
    u,v=np.broadcast_arrays(u,v)
    out=u[...,0:1]*v+v[...,0:1]*u
    out[...,0]=pair(u,v)
    return out


def initial(arm,shape):
    g=rand(arm.seed,2)
    out=[]
    for size,next_size in zip(shape,shape[1:]):
        out.extend([g.normal(size=(size,next_size))/np.sqrt(size),
                    g.normal(0.,.045,next_size)])
    return out


def train(arms, widths=(64,), steps=4096, batch=128, peak=.004, activation="relu",
          factor3=3.,factor4=15., keep=(),block=128,device="cpu"):
    """Separate Adam states and losses for each row of a model batch."""
    import torch
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32=False
    assert steps%block==0
    def arr(seq):
        return torch.as_tensor(np.stack(seq),dtype=torch.float32,device=device)
    shape=(8,)+tuple(widths)+(4,)
    ps=[arr(x).requires_grad_() for x in zip(*(initial(a,shape) for a in arms))]
    opt=torch.optim.Adam(ps,lr=peak,fused=device=="cuda")
    activate={"relu":torch.relu,"tanh":torch.tanh,"silu":torch.nn.functional.silu}[activation]
    def mlp(x):
        for j in range(0,len(ps)-2,2):
            x=activate(torch.bmm(x,ps[j])+ps[j+1][:,None,:])
        return torch.bmm(x,ps[-2])+ps[-1][:,None,:]
    def combine(u,v):
        plus=torch.cat([u,v],dim=-1)
        minus=torch.cat([v,u],dim=-1)
        a,b=mlp(torch.cat([plus,minus],dim=1)).chunk(2,dim=1)
        return (a+b)/2
    def score(a,b):
        return (a*b).sum(-1)
    use_pivot=arr([a.training!="varied" for a in arms])[:,None]
    use_tri=arr([a.training in ("three","four","varied") for a in arms])[:,None]
    use_four=arr([a.training=="four" for a in arms])[:,None]
    for n in range(steps//block):
        tasks=[training(a,n,batch*block) for a in arms]
        data=[arr(seq).reshape(len(arms),block,batch,-1) for seq in zip(*tasks)]
        opt.param_groups[0]["lr"]=peak*(.02+.98*np.cos(max(0.,2*(n+1)*block/steps-1)*np.pi/2)**2)
        for j in range(block):
            u,v,z,b,t=[d[:,j] for d in data]
            target=t[:,:,0]
            opt.zero_grad(set_to_none=True)
            uv,uz,vb,zb=combine(torch.cat([u,u,v,z],1),torch.cat([v,z,b,b],1)).chunk(4,dim=1)
            old=(uv[:,:,0]-score(u,v)).square()
            label=((score(uv,b)-target).square()+(score(vb,u)-target).square())/2
            actual=(score(uv,z)-target).square()
            third=score(uv,z)-score(uz,v)
            # Compare (u*v)*(z*b) with (u*z)*(v*b).
            fourth=score(uv,zb)-score(uz,vb)
            loss=old+factor3*(use_pivot*label+(1-use_pivot)*actual)
            loss=loss+factor3*use_tri*third.square()+factor4*use_four*fourth.square()
            loss.mean(1).sum().backward()
            opt.step()
        tick=(n+1)*block
        if tick in keep or tick==steps:
            weights=[p.detach().cpu().double().numpy() for p in ps]
            yield tick,[Network(a,list(w),activation) for a,w in zip(arms,zip(*weights))]
