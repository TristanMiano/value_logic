"""Read the amount of a change without the objective, and intervene with selected units."""
from offers import *
from halfturn import twist


def gifts(seed,n=768):
    g = torch.Generator().manual_seed(seed+340900)
    def u(a,b):
        return a + (b-a)*torch.rand(n,generator=g)
    def cat(*a):
        return torch.stack(a,-1)
    m0,m3 = u(-.1,.1),u(-.1,.1)
    h,l = u(.56,.82),u(-.82,-.56)
    sign = torch.randint(2,(n,),generator=g)*2-1
    inc = sign*u(.06,.16)  # signed row-price change. Column price change is the negative.
    perm = torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=g)
    site = torch.randint(2,(n,),generator=g)
    ix = perm + 4*site[:,None]
    # The rival wins both donor comparisons. No exact diagonal tie required.
    b = (h+torch.maximum(m0,m3)+abs(inc))/2 + u(.03,.16)
    noise = u(-.17,.17)
    bound = b-abs(noise)-.02
    rival = cat(b+noise,u(-.95,bound),u(-.92,bound),b-noise).gather(1,
                    torch.arange(4)[None,:]^torch.randint(4,(n,1),generator=g))
    def donor(z):
        good = cat(m0+z,l,h,m3-z).gather(1,perm)
        return torch.where((torch.arange(8)[None,:]//4 == site[:,None]),
                           good.repeat(1,2),rival.repeat(1,2))
    s,t = donor(-inc),donor(inc)
    recv = torch.rand(n,8,generator=g)*1.64-.82
    return torch.stack((s,t,twist(s,site),twist(t,site),recv)),inc,site,ix


def dollars(offer,site,inc):
    return offer+inc[...,None]*(torch.arange(8)[None,:]//4 == site[:,None])


def directions(net,ix):
    # Pre-activation weights in original coordinates, ignoring all downstream parameters.
    weight = net.rot @ net.layers[0][0].weight.T
    a,b,c,d = weight[ix].unbind(1)
    norm = weight.norm(dim=0).clamp(min=1e-9)
    alpha = a-d
    beta = c-b
    joint = (alpha*beta)/norm.square()
    return joint,alpha,beta,norm


def mask(score,k):
    return torch.zeros_like(score).scatter(1,score.topk(k,1).indices,1.)


def unit_read(net,x,ix):
    pair = net.paths(x)[1]
    move = ((pair[1]-pair[0])+(pair[3]-pair[2]))*.5
    joint,alpha,beta,norm = directions(net,ix)
    rank = joint.abs()
    one = mask(rank,1)
    q = move/alpha.abs().clamp(min=1e-9)
    return (q*one).sum(1), joint, move, pair[4], q, alpha, norm


@torch.no_grad()
def effects(net,role,ex):
    x,inc,site,ix = ex
    receiver = x[4]
    u,joint,move,h,q,alpha,norm = unit_read(net,x,ix)
    true = inc*(1-2*role)
    amount = abs(inc)
    gold = (reward(dollars(receiver,site,true),role)-reward(receiver,role))/amount
    base = net(receiver)
    def transfer(part):
        return (net.price(h+part,1)-base)/amount
    ranks = joint.abs()
    focus = mask(ranks,4)
    rare = mask((alpha/norm).abs(),4)
    selected = mask(ranks,1)
    other = mask((move/norm).abs(),4)
    masses = torch.stack([move*selected,move*focus,move*(1-focus),
                          move*rare,move*other,move,move*0])
    # Match amount of intervention even in a positive rescaling of the hidden units.
    g = torch.Generator().manual_seed(48900+role)
    un = move*focus/norm
    idx = torch.rand(un.shape,generator=g).argsort(dim=1)
    shuffled = un.gather(1,idx)*norm
    sign = (torch.randint(2,un.shape,generator=g)*2-1)
    flipped = move*focus*sign
    raw = transfer(torch.cat([masses,shuffled[None],flipped[None]],0))
    controls = (net(dollars(receiver,site,torch.stack([u,true])).clamp(-1,1))-base)/amount
    forecasts = torch.cat([raw,controls],0)
    loss = (forecasts.clip(-1,1)-gold).square()*25*amount
    active = (gold.abs()>.5)
    # A response also available from a single large gate if presented the paired donors.
    wrong = (u*true<=0)
    scaled = u/true
    results = [joint.mul(selected).sum(1).sign().mul(1-2*role).gt(0).float().mean(),
               (scaled-.0).mean(),(scaled-1).square().mean().sqrt(),wrong.float().mean(),
               ((scaled-1).abs()<.1).float().mean(),(scaled.abs()<1e-4).float().mean(),
               (q.mul(selected).sum(1)-true).abs().mean()]
    return loss.mean(1).numpy(),torch.stack(results).numpy(),(forecasts[:,active]*gold[active]).mean(1).numpy()


def test():
    x,inc,site,ix = gifts(323)
    assert x.abs().max()<=1
    assert torch.allclose(x[1]-x[0],x[2]-x[3],atol=1e-7)
    assert torch.allclose((x[1]-x[0]).gather(1,ix)[:,0],2*inc,atol=1e-7)
    torch.manual_seed(9088)
    net=Price(32,2)
    for role in [0,1]:
        for i in (0,2):
            assert torch.allclose(reward(x[i],role),reward(x[i+1],role))
            y = local(x[i+1],role)-local(x[i],role)
            assert torch.allclose(y.sum(1),inc*(1-2*role),atol=1e-6)
        assert torch.isfinite(torch.tensor(effects(net,role,(x,inc,site,ix))[0])).all()
    with torch.no_grad():
        _,_,delta,_,_,alpha,norm = unit_read(net,x,ix)
        raw = net.rot @ net.layers[0][0].weight.T
        dx = .5*(x[0]+x[1]-x[2]-x[3])@raw
        assert (delta*(inc[:,None]*alpha*dx).sign() >= -4e-7).all()
        assert ((delta.abs()-inc.abs()[:,None]*alpha.abs()) < 5e-7).all()
    print('Donors, signed local changes, gate identities and lawful endpoints checked.')


if __name__=='__main__':
    test()
