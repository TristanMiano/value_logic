"""A scalar option price, with two different opportunities for later choice. P6-C003."""
import torch
from torch import nn
import numpy as np

torch.set_num_threads(1)
NAMES = ('row','column')
CONDS = ('lose.cross','lose.ahead','lose.below','win.cross','win.ahead','win.below')
PAIR = ((0,1,2,3),(0,2,1,3))


def local(x,role):
    u = x.reshape(*x.shape[:-1],2,4)[...,list(PAIR[role])]
    return .5*(torch.maximum(u[...,0],u[...,1]) + torch.maximum(u[...,2],u[...,3]))


def reward(x,role):
    u = local(x,role)
    return torch.maximum(u[...,0],u[...,1])


class Price(nn.Module):
    def __init__(self,w=64,l=3,act='relu'):
        super().__init__()
        self.rot = torch.linalg.qr(torch.randn(8,8)).Q
        layer = dict(relu=nn.ReLU,gelu=nn.GELU,tanh=nn.Tanh)[act]
        self.layers = nn.ModuleList(
            [nn.Sequential(nn.Linear(w if i else 8,w),layer()) for i in range(l)] + [nn.Linear(w,1)])

    def paths(self,x):
        h = [x@self.rot]
        for lyr in self.layers:
            h.append(lyr(h[-1]))
        return h

    def forward(self,x):
        return self.paths(x)[-1].squeeze(-1)

    def price(self,h,i):
        for layer in self.layers[i:]:
            h = layer(h)
        return h.squeeze(-1)


def train(seed,role,w=64,l=3,act='relu',check=(0,100,400,1600,4000),
          batch=128,lr=.003,net_class=Price):
    torch.manual_seed(seed)
    net = net_class(w,l,act)
    opt = torch.optim.Adam(net.parameters(), lr=lr)
    g = torch.Generator().manual_seed(72440+seed)
    for i in range(check[-1]+1):
        if i in check:
            net.eval()
            yield i,net
            net.train()
        if i==check[-1]:
            break
        x = torch.rand(batch,8,generator=g)*2-1
        loss = (net(x)-reward(x,role)).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def episodes(seed,n=512):
    """One set for both agents. Losing and winning donors. Receivers cross or stay."""
    g = torch.Generator().manual_seed(761000+seed)
    def u(lo,hi):
        return lo + torch.rand(n,generator=g)*(hi-lo)
    perm = torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=g)
    swap = torch.randint(2,(n,1),generator=g)
    high_l,high_r = u(.50,.82), u(.50,.82)
    m1,m2 = u(-.13,.13), u(-.13,.13)
    d = u(.20,.33)
    dlt = d/2
    edit = torch.stack([d,d*0,d*0,-d],dim=-1)
    send = torch.stack([m1,u(-.83,-.52),high_l,m1],-1)
    recv = torch.stack([m2,high_r,u(-.83,-.52),m2],-1)
    # Competitor with the same root opportunity under both timings.
    def rival(v):
        v0,v1 = v.clone(),v.clone()
        r = u(-.15,.15)
        v0 += r
        v1 -= r
        limit = torch.minimum(v0,v1)
        off1,off2 = u(-.96,limit-.035),u(-.96,limit-.035)
        return torch.stack([v0,off1,off2,v1],-1).gather(1,
            torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=g))
    def join(a,b):
        a = a.gather(1,perm)
        return torch.cat([torch.where(swap.bool(),a,b),torch.where(swap.bool(),b,a)],1)
    parts = []
    for factor in (1.6,-1.6):
        q = rival(.5*(high_l + m1) + factor*dlt)
        for gap in (.5,-1.6,1.6):
            b = rival(.5*(high_r+m2)+gap*dlt)
            parts.append(torch.stack([join(send,q),join(send+edit,q),
                                      join(recv,b),join(recv+edit,b),
                                      join(recv+dlt[:,None],b), join(recv-dlt[:,None],b)]))
    return torch.stack(parts),dlt,1-swap.squeeze(1)


@torch.no_grad()
def transplant(net,role,ep):
    x,dlt,_ = ep
    h = net.paths(x)
    native = h[-1].squeeze(-1)
    change = []
    for i,z in enumerate(h):
        prior, after, recv = [z[:,j] for j in range(3)]
        change.append((net.price(recv+(after-prior),i) - native[:,2])/dlt)
    cash = 4+role
    truth = reward(x,role)
    ideal = (truth[:,cash]-truth[:,2])/dlt
    factual = (truth[:,3]-truth[:,2])/dlt
    return torch.stack(change,dim=0), ideal, factual, native, truth
