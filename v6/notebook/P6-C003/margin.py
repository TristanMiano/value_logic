"""Exploratory geometry by rival price and training duty. P6-C003."""
from latent import *
MARGINS = torch.tensor([-.30,-.20,-.10,-.05,0.,.025,.05,.075,.10,.15,.20,.30])
OFFSET = .2


def probes(seed,role,n=768,margins=MARGINS):
    r = torch.Generator().manual_seed(seed+69300)
    def u(lo,hi):
        return torch.rand(n,generator=r)*(hi-lo)+lo
    v,p,q = u(-.13,.13),u(.55,.8),u(-.8,-.55)
    k = (v+p)/2
    d = u(-.10,.10)
    # Use the same rival throughout the path, plus a uniform price shift.
    rival = torch.stack([k+d,k-u(.14,.52),k-u(.14,.52),k-d],1)
    perm = torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=r)
    rival = rival.gather(1,perm)
    site = torch.randint(2,(n,),generator=r)
    take = (torch.arange(8)[None,:]//4 == site[:,None])
    flip = torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=r)
    def point(s):
        x = torch.stack((v+s,v-s,p,q),-1)[:,PAIR[role]].gather(1,flip)
        return torch.where(take[None],x.repeat(1,2),(rival[None]+margins[:,None,None]).repeat(1,1,2))
    return torch.stack([point(-OFFSET),point(0),point(OFFSET)]),site


@torch.no_grad()
def look(net,seed,role,n=768,margins=MARGINS):
    x,site = probes(seed,role,n,margins)
    pre = net.layers[0][0](x@net.rot)
    beta = (pre[2]-pre[0])/(2*OFFSET)
    mid = pre[1]
    roots = torch.where(beta.abs()>1e-6,-mid/beta,torch.inf)
    # With other coordinates fixed, every root is affine in the outside price.
    alpha = (mid[-1]-mid[0])/(margins[-1]-margins[0])
    drift = -alpha/beta[0]
    assert x.abs().max()<=1
    y = policy(x,role)*(1-2*site)
    assert torch.allclose(y[1],-margins[:,None],atol=1e-6)
    assert torch.allclose(y[0],.1-margins[:,None],atol=1e-6)
    assert torch.allclose(y[2],y[0],atol=1e-6)
    return roots, beta, drift


def details(t,b,s):
    zero = (MARGINS==0).nonzero().item()
    # first-layer incoming slope Euclidean normalization and up-to-half-unit histogram.
    edges = torch.arange(0, .401, .04)
    u = t.abs().unsqueeze(-1)
    hist = ((u>=edges[:-1])&(u<edges[1:])).float().sum(2).mean(1)
    core = (t.abs()<=.02).float().sum(2).mean(1)
    flank = ((t.abs()>=.08)&(t.abs()<=.12)).float().sum(2).mean(1)/2
    gain = .5*(.2-t.abs()).relu()*b.abs()
    at = gain[zero]
    w = (at/at.sum().clamp(min=1e-9)).flatten()
    return hist.numpy(),(core-flank).numpy(),gain.sum(2).mean(1).numpy(),torch.stack([
        (w*(s.abs().flatten()>.2)).sum(),
        (w*(s.abs().flatten()>1)).sum(),
        (w*(s.abs().flatten().clip(max=2))).sum(),
    ]).numpy()


if __name__=='__main__':
    for duty in ['value','policy']:
        rows = []
        for seed in range(70,76):
            net = next(fit(seed,0,duty,check=(3200,)))[1]
            rows.append(details(*look(net,seed,0)))
        means = [np.mean(v,axis=0).round(3) for v in zip(*rows)]
        print(duty,'margin',MARGINS.numpy())
        print('hist',means[0][:,:5])
        print('contrast, Jensen gap and drift',*means[1:])
