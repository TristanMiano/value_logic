"""Distributed neural teachers for solved, variable-size menus. P7-C013."""
import os
for var in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[var] = '1'
import numpy as np
import torch
from torch import nn
import archive as A
from field import DISC, WIN, LOST

torch.set_num_threads(1)
SCHOOLS=('win','lose','grade','repeat','pair','greedy','random','cover','reverse','blank')
NUM=len(SCHOOLS)-1
ALL=10
BLANK=NUM


def syllabus(orders):
    return [A.reward(o) for o in orders]


def curricula(greedy, random):
    a,b=A.reward(A.ASC), A.reward(A.DESC)
    return np.array([[WIN]*10, [LOST]*10, [a]*10, [a]*10, [a,b]*5,
                     syllabus(greedy)*2, syllabus(random), syllabus(A.RING),
                     syllabus(A.flip(A.RING,range(10)))], np.float32)


def labels(bits, courselist):
    v=A.scores(bits, courselist.reshape(-1,5))
    return np.moveaxis(v.reshape(*bits.shape, NUM, ALL),-2,0)


class Teaching(nn.Module):
    """One active output per board. Shared initial weights across curricula."""
    def __init__(self,p,w,init,slope):
        super().__init__()
        gen=np.random.default_rng(init)
        self.slope=slope
        self.mat=nn.ParameterList()
        self.intercept=nn.ParameterList()
        for a,b in [(p,w),(w,w),(w,ALL)]:
            t=gen.normal(0,(.4/a)**.5,(1,a,b)).astype(np.float32)
            self.mat.append(nn.Parameter(torch.tensor(np.repeat(t,NUM+1,0))))
            self.intercept.append(nn.Parameter(torch.zeros(NUM+1,1,b)))

    def forward(self,x):
        h=[]
        for i,(m,b) in enumerate(zip(self.mat,self.intercept)):
            x=x @ m+b
            if i!=2:
                x=nn.functional.leaky_relu(x,self.slope)
            h.append(x)
        return h


class Trained:
    def __init__(self,x,bits,courses,init,order,width,steps=384,batch=64,slope=.75):
        assert len(bits)%10==0
        self.net=Teaching(x.shape[-1],width,init,slope)
        rng=np.random.default_rng(order)
        valid=bits!=0
        self.mu=x[valid].mean(0)
        self.sd=x[valid].std(0).clip(.01)
        xx=torch.tensor((x-self.mu)/self.sd)
        use=np.tile(rng.permutation(len(bits))%10,(NUM,1))
        use[:3]=0
        which=torch.tensor(use[:,:,None,None],dtype=torch.int64)
        y=torch.tensor(labels(bits,courses)).gather(-1,which.expand(-1,-1,bits.shape[-1],1))
        target=(2*y.squeeze(-1)-1)
        w=torch.tensor(valid/valid.sum(1,keepdims=True),dtype=torch.float32)
        opt=torch.optim.Adam(self.net.parameters(),lr=.003)
        chosen=rng.integers(len(bits),size=(steps,batch))
        for j,rows in enumerate(chosen):
            pred=self.net(xx[rows].view(1,-1,x.shape[-1]))[-1][:NUM]
            head=which[:,rows].expand(-1,-1,bits.shape[1],1)
            v=pred.view(NUM,len(rows),bits.shape[1],ALL).gather(-1,head).squeeze(-1)
            delta=v-target[:,rows]
            mean=(delta*w[rows]).sum(-1,keepdims=True)
            loss=(((delta-mean).square()*2+delta.square())*w[rows]).sum(-1).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
        assert np.isfinite(loss.item())
        # The last network is unused and shares its initialization with all others.
        for m in self.net.intercept:
            assert m[-1].abs().max()==0

    def read(self,x):
        t=torch.tensor((x-self.mu)/self.sd)
        with torch.no_grad():
            h=self.net(t.view(1,-1,x.shape[-1]))
        return [z.numpy().reshape(NUM+1,*x.shape[:2],-1) for z in h]


def blocks(bits):
    """Aggregation weights for legal actions on each board."""
    m=(bits!=0).astype(np.float32)
    return m/m.sum(-1,keepdims=True)


def centered(h,p):
    return (h-(h*p[...,None]).sum(-2,keepdims=True))*np.sqrt(p[...,None])


def ridge(h,bits,y,probe=.02):
    """Batched, centered within menus. Penalize the coefficient norm."""
    p=blocks(bits)
    d=centered(h,p).reshape(*h.shape[:-3],-1,h.shape[-1]).astype(np.float64)
    z=centered(y,p).reshape(-1,y.shape[-1]).astype(np.float64)
    g=np.swapaxes(d,-2,-1)
    m=g @ d
    reg=(probe*np.trace(m,axis1=-2,axis2=-1))[...,None,None]
    return np.linalg.solve(m+reg*np.eye(m.shape[-1]),g@z)


def choose(v,bits):
    return np.argmax(np.where((bits!=0)[...,None],v,-np.inf),axis=-2)


def play(a,y):
    """y: board,move,job or teacher,board,move,job."""
    return np.take_along_axis(np.broadcast_to(y,(*a.shape[:-2],*y.shape[-3:])),
                              a[...,None,:],axis=-2).squeeze(-2)


def benefit(a,y,bits):
    game=play(a,y)
    random=(y*blocks(bits)[...,None]).sum(-2)
    best=y.max(-2)
    g=(game-random).sum(-2,dtype=np.float64)
    p=(best-random).sum(-2,dtype=np.float64)
    return g,p


def total(a,y,bits):
    g,p=benefit(a,y,bits)
    return g.sum(-1)/p.sum(-1)


def geometry(x,y):
    """U-centering, off-diagonal. Batched in schools."""
    x=x.astype(float)
    y=y.astype(float)
    n=x.shape[-2]
    x-=x.mean(-2,keepdims=True)
    y-=y.mean(-2,keepdims=True)
    def u(x,y):
        xx=(x*x).sum(-1)
        yy=(y*y).sum(-1)
        # Off-diagonal row sums are -xx, -yy for centered data.
        c=np.swapaxes(x,-2,-1)@y
        return ((c*c).sum((-1,-2)) - (1+2/(n-2))*(xx*yy).sum(-1)
                +xx.sum(-1)*yy.sum(-1)/((n-1)*(n-2)))
    return u(x,y)/np.sqrt(u(x,x)*u(y,y))


def stable(h0,h1,a0,a1,word,y):
    """Compare two independently fitted encoders with matched pupils."""
    p=blocks(word)
    mean=lambda h:(h*p[...,None]).sum(-2)
    compare=lambda h:h[:,:,0]-h[:,:,1]
    top=y.max(-2)
    vary=top-np.where((word!=0)[...,None],y,np.inf).min(-2)
    g0,b=benefit(a0,y,word)
    g1,b1=benefit(a1,y,word)
    assert np.array_equal(b,b1)
    pair=play(a0,y)-play(a1,y)
    return dict(board=geometry(mean(h0),mean(h1)),move=geometry(compare(h0),compare(h1)),
                agree=(a0==a1).mean((-1,-2)),
                exposed=((a0!=a1)*vary).sum((-1,-2))/vary.sum(),
                realized=np.abs(pair).sum((-1,-2))/vary.sum(),
                change=np.abs(g0-g1).sum(-1)/b.sum())


def own(o0,o1,word,courses):
    """Competence and agreement on the teachers' assigned tasks."""
    s=labels(word,courses)
    alpha,beta=choose(o0[:NUM],word),choose(o1[:NUM],word)
    alpha[:3]=alpha[:3,:,:1]
    beta[:3]=beta[:3,:,:1]
    value=(total(alpha,s,word)+total(beta,s,word))/2
    return value,(alpha==beta).mean((-1,-2))
