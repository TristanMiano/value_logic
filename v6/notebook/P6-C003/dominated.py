"""Changing options the agent never takes. Cue remains at issue but the donor always loses."""
from latent import *
from latent_run import measure

DUTIES = ('policy','value','gap','soft')
ARMS = ('base','losers','mean','winners','raise','whole')


def panel(seed,n=512):
    r = torch.Generator().manual_seed(976300+seed)
    def u(lo,hi):
        return lo+torch.rand(n,generator=r)*(hi-lo)
    x,axis,site,member=sample(seed,n)
    m=x[1]
    price=local(m,0).gather(1,site[:,None])[:,0]
    # A second random ordering of the high rival outcomes independent of local options.
    perm = torch.arange(4)[None,:] ^ torch.randint(4,(n,1),generator=r)
    jitter,flip = u(-.045,.045),u(-.045,.045)
    def arm(a,b,shift=0):
        w = price+.17+a
        l = price+.01+b
        v = torch.stack([w+jitter,l+flip,l-flip,w-jitter],1).gather(1,perm)
        y = torch.where(member,x[:3],v.repeat(1,2))+shift
        return torch.cat((y,x[3:]),0)
    cases = [arm(0,0),arm(0,-1),arm(.2,-.2),arm(.2,0),arm(.1,.1),arm(0,0,.1)]
    return [(z,axis,site,member) for z in cases]


def check():
    bounded = panel(322)
    base = bounded[0][0]
    for i,(x,axis,site,member) in enumerate(bounded):
        assert x.abs().max()<=1
        if i==2:
            assert torch.allclose(x[:3].sum(-1),base[:3].sum(-1),atol=1e-6)
        for r in [0,1]:
            v = policy(x[:3],r)*(1-2*site)
            assert (v<0).all()
            z = reward(x[:3],r)
            assert torch.allclose(z,z[1:2],atol=1e-6)
            assert torch.allclose(z-reward(base[:3],r),torch.tensor(
                [0.,0.,.2,.2,.1,.1][i]),atol=1e-6)
            if i in [1,5]:
                assert torch.allclose(v,policy(base[:3],r)*(1-2*site),atol=1e-6)
            gain = .5*(v[0]+v[2])-v[1]
            assert torch.allclose(gain,.1*(r==axis),atol=1e-6)
    print("Dominance, cue value, price change and mean checks passed.")


def broaden(seed,role,duty):
    if duty in ('value','policy'):
        return next(fit(seed,role,duty,check=(3200,)))[1]
    torch.manual_seed(seed)
    net = Price(32,2)
    opt = torch.optim.Adam(net.parameters(),lr=.003)
    gen = torch.Generator().manual_seed(seed+72440)
    for step in range(3200):
        x = 2*torch.rand(128,8,generator=gen)-1
        y = policy(x,role)
        if duty=='gap':
            loss=(net(x)-y).square().mean()
        elif duty=='soft':
            loss=nn.functional.binary_cross_entropy_with_logits(net(x),torch.sigmoid(y/.12))
        else:
            raise ValueError(duty)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return net.eval()


@torch.no_grad()
def inspect(seed,duty,role):
    data = panel(seed)
    with torch.enable_grad():
        net = broaden(seed,role,duty)
    r=torch.Generator().manual_seed(seed+661000)
    ordinary=2*torch.rand(4096,8,generator=r)-1
    behavior='value' if duty=='value' else 'policy'
    outcomes = [measure(net,role,behavior,ex,ordinary) for ex in data]
    # Unlabeled changes in responses in both stages, behavior on original inputs.
    detail=[]
    root, g, _ = order(net,data[0])
    raw=net(data[0][0][:3])
    initial=raw[1]-.5*(raw[0]+raw[2])
    for i,(v,ex) in enumerate(zip(outcomes,data)):
        cost,rates,geom,quality=v
        other,z,_ = order(net,ex)
        y=net(ex[0][:3])
        new=y[1]-.5*(y[0]+y[2])
        seen = ex[1]==role
        weights = g[seen].abs()
        extent = (weights*torch.nan_to_num(
            (other-root)[seen].abs(),nan=0.).clip(max=1.)).sum()/weights.sum().clamp(min=1e-9)
        reactivity = (z[seen]-g[seen]).norm(dim=1)
        relative = (reactivity.mean()/g[seen].norm(dim=1).mean().clamp(min=1e-9))
        detail.append([*quality,cost[0],*rates[0],geom[0,0]-geom[0,1],geom[1,0]-geom[1,1],
                       float(extent),float(relative),float((new-initial)[seen].abs().mean()),
                       geom[0,-1],geom[1,-1],cost[4]])
    return np.asarray(detail)


if __name__=='__main__':
    check()
