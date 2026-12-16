"""Opposite edits, same option change. Ordinary fully connected scalar networks."""
from offers import *


def twist(z,site):
    """Reverse both signal and action labels in just the designated 2x2 table."""
    idx = torch.arange(8) ^ (3*(torch.arange(8)[None,:]//4 == site[:,None]).long())
    return z.gather(-1,idx.expand_as(z))


def paired_examples(ep):
    x,dlt,site = ep
    # Hold the competing site the same for both donors.
    return torch.cat([x,twist(x[:,:2],site)],1),dlt,site


@torch.no_grad()
def response(net, role, ep, how='paired', reference=None):
    x,dlt,site = paired_examples(ep)
    h = net.paths(x)
    out = h[-1].squeeze(-1)
    truth = reward(x,role)
    cash = 4+role
    ideal = (truth[:,cash]-truth[:,2])/dlt
    factual = (truth[:,3]-truth[:,2])/dlt
    expect = (out[:,cash]-out[:,2])/dlt
    alt = (out[:,3]-out[:,2])/dlt
    change = []
    for i,z in enumerate(h):
        first = z[:,1]-z[:,0]
        second = z[:,7]-z[:,6]
        if how == 'single':
            shift = first
        elif how == 'paired':
            shift = (first+second)/2
        elif how == 'pool':
            shift = reference[i][:,site]*dlt[None,:,None]
        elif how == 'other':
            shift = reference[i][:,1-site]*dlt[None,:,None]
        elif how == 'rescale':
            shift = (first+second)*reference[i][:,site,None]/2
        else:
            raise ValueError(how)
        change.append((net.price(z[:,2]+shift,i)-out[:,2])/dlt)
    return torch.stack(change), ideal, factual, expect, alt


@torch.no_grad()
def pool(net, ep):
    x,dlt,site = paired_examples(ep)
    h = net.paths(x)
    basis = []
    for z in h:
        q = .5*((z[:,1]-z[:,0])+(z[:,7]-z[:,6]))/dlt[None,:,None]
        basis.append(torch.stack([q[:,site==a].mean(1) for a in [0,1]],dim=1))
    return basis


def test():
    torch.manual_seed(441)
    net = Price()
    ep = episodes(432)
    x,s,site = paired_examples(ep)
    assert x.abs().max()<1
    assert torch.allclose(x[:,1]-x[:,0],x[:,6]-x[:,7],atol=1e-7)
    assert torch.allclose(x[:,1]-x[:,0],x[:,3]-x[:,2],atol=1e-7)
    for role in [0,1]:
        t = reward(x,role)
        assert torch.allclose(t[:,0],t[:,6]) and torch.allclose(t[:,1],t[:,7])
        assert torch.allclose(t[:3,0],t[:3,1])
        assert torch.allclose(t[3:,1]-t[3:,0],s*(1-2*role),atol=1e-6)
        for z,w in [(0,1),(6,7),(2,3)]:
            v = local(x[:,w],role)-local(x[:,z],role)
            assert torch.allclose(v.sum(-1),s*(1-2*role)*(-1 if z==2 else 1),atol=1e-6)
        q,ideal,raw,_,alt = response(net,role,ep)
        assert torch.allclose(q[0],torch.zeros_like(q[0]),atol=2e-6)
        yes = torch.tensor([[.5,1.,0.],[0.,-1.,0.]])
        assert torch.allclose(ideal,yes[role].repeat(2)[:,None],atol=1e-6)
        assert torch.allclose(raw,yes[1-role].repeat(2)[:,None],atol=1e-6)
        one = response(net,role,ep,'single')[0]
        assert torch.allclose(one[0],alt,atol=2e-6)
    print("Raw cancellation, signs, six recipient and donor conditions agree.")


if __name__=='__main__':
    test()
