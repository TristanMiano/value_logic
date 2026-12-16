"""Which choice surfaces does a trained network preserve even in losing alternatives?"""
from offers import *


def sample(seed,n=1024):
    r = torch.Generator().manual_seed(538200+seed)
    def rand(lo,hi):
        return lo+(hi-lo)*torch.rand(n,generator=r)
    def perm():
        return torch.arange(4)[None,:]^torch.randint(4,(n,1),generator=r)
    def table(v):
        d = rand(-.1,.1)
        a,b = v+d,v-d
        u = torch.minimum(a,b)-.04
        return torch.stack([a,rand(-.9,u),rand(-.9,u),b],1).gather(1,perm())
    site = torch.randint(2,(n,),generator=r)
    axis = torch.randint(2,(n,),generator=r)
    orient = torch.tensor(PAIR)[axis].gather(1,perm())
    member = (torch.arange(8)[None,:]//4 == site[:,None])
    def pack(f,g):
        return torch.where(member,f.repeat(1,2),g.repeat(1,2))
    u,p,q = rand(-.13,.13),rand(.55,.8),rand(-.8,-.55)
    rival = table(rand(.66,.81))
    def at(d):
        return pack(torch.stack((u+d,u-d,p,q),1).gather(1,orient),rival)
    v = rand(-.2,.5)
    recv = pack(table(v),table(v+.05))
    return torch.stack([at(-.2),at(0),at(.2),recv]),axis,site,member


def policy(x,role):
    a,b = local(x,role).unbind(-1)
    return a-b


def fit(seed,role,duty,w=32,l=2,check=(0,400,1200,3200)):
    torch.manual_seed(seed)
    net = Price(w,l)
    opt = torch.optim.Adam(net.parameters(),lr=.003)
    gen = torch.Generator().manual_seed(seed+72440)
    for step in range(check[-1]+1):
        if step in check:
            net.eval()
            yield step,net
            net.train()
        if step == check[-1]:
            break
        x = 2*torch.rand(128,8,generator=gen)-1
        if duty=='value':
            loss=(net(x)-reward(x,role)).square().mean()
        elif duty=='policy':
            loss=nn.functional.binary_cross_entropy_with_logits(net(x),(policy(x,role)>0).float())
        else:
            raise ValueError(duty)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def order(net, examples):
    x,axis,site,member = examples
    z = net.layers[0][0](x@net.rot)
    slope = (z[2]-z[0])/.4
    root = torch.where(slope.abs()>1e-6,-z[1]/slope,torch.inf)
    h = z.relu()
    g = (h[0]+h[2])/2 - h[1]
    return root,g,h[3]


@torch.no_grad()
def validate():
    data = sample(321)
    x,axis,site,member = data
    assert (x.abs()<=1).all()
    assert torch.allclose((x[0]+x[2])*.5,x[1],atol=1e-6)
    for role in (0,1):
        win = policy(x,role) * (1-2*site)
        assert win[:3].max() < 0 and torch.allclose(win[3],-.05*torch.ones(len(site)),atol=1e-6)
        val = reward(x,role)
        assert torch.allclose(val[0],val[1]) and torch.allclose(val[2],val[1])
        premium = (win[0]+win[2])/2 - win[1]
        assert torch.allclose(premium,.1*(axis==role),atol=1e-6)
        augmented = x[3] + member*premium[:,None]
        assert torch.allclose(reward(augmented,role)-val[3],.05*(axis==role),atol=1e-6)
        assert torch.allclose(policy(augmented,role)*(1-2*site),premium-.05,atol=1e-6)
    torch.manual_seed(5496)
    net = Price(32,2)
    t,g,h = order(net,data)
    z = net.layers[0][0](x@net.rot)
    assert torch.allclose(g,.5*((z[2]-z[0])/.4).abs()*(.2-t.abs()).relu(),atol=1e-6)
    print('Price, action, cue and gate calculations agree.')


if __name__=='__main__':
    validate()
