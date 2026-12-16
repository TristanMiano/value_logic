"""Spare-choice cue experiment. Fresh inputs, value-only or policy-only training."""
from pathlib import Path
import sys
from latent import *
from estimates import ci, boot, wilson

SEEDS = range(65300,65340)
CHECKS = (0,400,1200,3200)
DUTIES = ['value','policy']
FAMILIES = [(32,2),(64,3)]
TREATMENTS = ['native','center','outskirts','shifted','terminal','blank','cash']
GEOMETRY = ['central','flank','near','share','curvature','rel']


@torch.no_grad()
def measure(net, role, duty, ex, fresh):
    x,axis,site,member = ex
    paid = axis==role
    signed = (1-2*site)
    t,g,h = order(net,ex)
    center = t.abs()<=.02
    flank = ((t.abs()>=.08)&(t.abs()<=.12))
    hbase = net(x)
    native = net.price(h+g,1)
    # Curvature of the losing sender in final price or logit.
    curv = .5*(hbase[0]+hbase[2])-hbase[1]
    cash = net(x[3]+(.1*paid[:,None]*member))
    pred = torch.stack([native,net.price(h+center*g,1),net.price(h+(~center)*g,1),
                        net.price(h+g.roll(1,1),1),hbase[3]+curv,hbase[3],cash])
    if duty=='value':
        # Buy the extra right for .025. It raises the whole site's best price by .05 or zero.
        yes = pred-hbase[3]>.025
        cost = 2.5
        original = float((net(fresh)-reward(fresh,role)).square().mean().sqrt())
        correct = float((hbase[:3]-reward(x[:3],role)).square().mean().sqrt())
    else:
        # Use the upgraded site instead of the rival. The winning margin is .05 either way.
        yes = signed*pred>0
        cost = 5.
        choice = net(fresh)>0
        advantage = policy(fresh,role)
        original = float((100*advantage.abs()*(choice!=(advantage>0))).mean())
        correct = float((signed*hbase[:3]>0).float().mean())
    rates = torch.stack([yes[:,m].float().mean(1) for m in (paid,~paid)],1)
    # Equal-weight orientations within agent, then equal-weight paired agents.
    regret = .5*cost*(1-rates[:,0]+rates[:,1])
    geom = torch.stack([center.sum(1),flank.sum(1)*.5,center.any(1),
                        (center*g.abs()).sum(1)/g.abs().sum(1).clamp(min=1e-8),
                        curv.abs(),g.norm(dim=1)],1)
    return (regret.numpy(),rates.numpy(),torch.stack(
        [geom[m].mean(0) for m in (paid,~paid)]).numpy(),np.asarray([original,correct]))


def run(base,family,duty):
    path = Path(base)/str(family)/duty
    path.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        to = path/f"{seed}.npz"
        if to.exists():
            continue
        ex = sample(seed)
        fresh = 2*torch.rand(4096,8,generator=torch.Generator().manual_seed(seed+765000))-1
        data = [[measure(net,role,duty,ex,fresh) for i,net in
                 fit(seed,role,duty,*FAMILIES[family],check=CHECKS)] for role in [0,1]]
        arrays = {key:np.array([[j[t] for j in row] for row in data])
                  for t,key in enumerate(['cost','rates','geometry','quality'])}
        assert all(np.isfinite(z).all() for z in arrays.values())
        tmp = to.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,**arrays)
        tmp.replace(to)
        print(family,duty,seed,flush=True)


def get(base,f,d):
    rows = []
    for s in SEEDS:
        with np.load(Path(base)/str(f)/d/f'{s}.npz') as z:
            rows.append(dict(z.items()))
    return {k:np.stack([a[k] for a in rows]).mean(1) for k in rows[0]}


def study(base):
    print(TREATMENTS, GEOMETRY)
    for f in range(2):
        for d in DUTIES:
            z = get(base,f,d)
            c = z['cost'][:,-1]
            g = z['geometry'][:,-1]
            print(f,d,'losses',c.mean(0).round(4),'success rates',z['rates'][:,-1].mean(0).round(4))
            print('geometry',g.mean(0).round(4),'ordinary', z['quality'].mean(0).round(4))
            print('trajectory', np.column_stack([z['cost'].mean(0)[:,:3],
                    z['geometry'].mean(0)[:,:,0]]).round(4))
            for name,gain in [('alignment',(g[:,0,0]-g[:,0,1])-(g[:,1,0]-g[:,1,1])),
                              ('native',c[:,4]-c[:,0]), ('central vs off',c[:,2]-c[:,1]),
                              ('better than blank',c[:,5]-c[:,0])]:
                print(name,ci(gain,.0125,4),boot(gain,alpha=.0125).round(4),wilson(gain>0))


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]),sys.argv[3])
    else:
        study(sys.argv[1])
