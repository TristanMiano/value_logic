"""Vote on direction, use the tightest magnitude bound. New seeds."""
import sys
from pathlib import Path
from gate_cash import *
from estimates import ci, wilson, boot

FAMILIES = [(32,2,'relu'),(64,2,'relu'),(64,3,'relu')]
SEEDS = range(64900,64936)
KEYS = ['top','comp','quarter','rest','one','vote','known','role','query','all','blind']


@torch.no_grad()
def audit(net,role,data):
    x,inc,site,ix = data
    one,joint,move,h,q,alpha,norm = unit_read(net,x,ix)
    mag = inc.abs()
    cut = mask(joint.abs(),8)
    role_read = (joint*joint.abs()*cut).sum(1).sign()
    direction = (q*joint*cut).sum(1).sign()
    size = (q.abs()*cut*(alpha.abs()>.02*norm[None,:])).amax(1)
    vote = role_read*direction*size
    assert (size<=mag+.0002).all()
    s = inc*(1-2*role)
    r = x[4]
    query = torch.tensor([[-.8,-.8,.8,.8,-.3,-.3,-.3,-.3]])
    role_query = (0.4-net(query)).sign().item()
    cash = torch.stack([one,vote,s,inc*role_read,inc*role_query])
    target = (reward(dollars(r,site,s),role)-reward(r,role))/mag
    base = net(r)
    funded = (net(dollars(r,site,cash).clip(-1,1))-base)/mag
    eighth = mask(joint.abs(),h.shape[1]//8)
    quarter = mask(joint.abs(),h.shape[1]//4)
    def send(ms):
        return (net.price(h+move*torch.stack(ms),1)-base)/mag
    y = torch.cat([send([eighth,1-eighth,quarter,1-quarter]),funded,send([eighth*0+1,eighth*0])],0)
    loss = (25*mag*(y.clip(-1,1)-target).square()).mean(1)
    z = torch.stack([one,vote])
    err = ((z-s)/mag).abs()
    stats = [float((role_read*(1-2*role)>0).float().mean()),float(role_query*(1-2*role)>0),
             float(((size-mag).abs()<.001*mag).float().mean()),
             float((inc*direction>0).float().mean())]
    return loss.numpy(), (err<.1).float().mean(1).numpy(), np.array(stats), (z-s).abs().mean(1).numpy()


def run(base,k):
    base=Path(base)/str(k)
    base.mkdir(exist_ok=True,parents=True)
    for seed in SEEDS:
        out=base/f'{seed}.npz'
        if out.exists():
            continue
        data = gifts(seed)
        rec = [audit(next(train(seed,i,*FAMILIES[k],check=(3200,)))[1],i,data) for i in [0,1]]
        arrays = {key:np.stack(t) for key,t in zip(['cost','hit','stats','abs'],zip(*rec))}
        assert all(np.isfinite(z).all() for z in arrays.values())
        tmp=out.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,**arrays)
        tmp.replace(out)
        print(seed,k,flush=True)


def report(base):
    print(KEYS)
    for k,fam in enumerate(FAMILIES):
        rows=[]
        for seed in SEEDS:
            with np.load(Path(base)/str(k)/f'{seed}.npz') as f:
                rows.append(dict(f.items()))
        print(fam)
        d={key:np.stack([a[key] for a in rows]) for key in rows[0]}
        for key,val in d.items():
            print(key,val.mean((0,1)).round(5))
        h=d['hit'].mean(1)
        print("paired hit gain",ci(h[:,1]-h[:,0],.025),boot(h[:,1]-h[:,0],alpha=.025),
              wilson((d['hit'][:,:,1]>.75).all(1)))
        c=d['cost'].mean(1)
        for j in [0,2,4]:
            v=(c[:,j]-c[:,j+1])*(1 if j==4 else -1)
            print('positive favors fewer or vote',j,ci(v,.025),wilson(v>0),
                  boot(v,alpha=.025).round(4))


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
