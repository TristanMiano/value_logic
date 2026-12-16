"""Trajectory of a transferable adjustment. CPU, fresh streams per training seed."""
from pathlib import Path
import sys
from halfturn import *
from estimates import ci, wilson, boot

SEEDS = range(64200,64248)
FAMS = [(32,2,'relu'),(64,3,'relu'),(64,4,'relu'),(48,3,'gelu'),
        (32,3,'tanh'),(64,2,'relu')]
STEPS = (0,100,400,1200,3200)
METRICS = ('rmse','cents','ahead','cross','below','spread','gap','factual','frac')


def measures(y,t,f,dlt):
    """Last indices six contexts and sampled cases, positive score for correct signed response."""
    err = (y - t).square()
    missed = 25*dlt*(y.clip(-1,1)-t).square()
    factual = (y-f).square()
    def split(u):
        return u.reshape(*u.shape[:-2],2,3,-1)
    def rms(u):
        return split(u).mean((-1,-2)).sqrt()
    def avg(u):
        return split(u).mean((-1,-2))
    m = split(y).mean(-1)
    sign = t[1,0].sign()
    active = split((t!=0).float()).sum((-1,-2))
    return torch.stack([rms(err), avg(missed), sign*m[...,1], m[...,0], m[...,2],
                        m[...,1]-m[...,2], avg(err-factual), rms(factual),
                        split(((y-t).abs() < .25).float()*(t!=0)).sum((-1,-2))/active],-1).numpy()


@torch.no_grad()
def queries(net, ep):
    """Additional access. Win counterpart forces the sender to be preferred. Ask again after cash."""
    x,dlt,site = ep
    orig = net(x)
    delta = orig[3:,1]-orig[3:,0]
    amount = delta.repeat(2,1)
    member = torch.arange(8)[None,:]//4 == site[:,None]
    after = x[:,2]+member*amount[...,None]
    # A signed additive prize on the chosen site. Clip to the price domain.
    return (net(after.clip(-1,1))-orig[:,2])/dlt, float((after.abs()>1).any(-1).float().mean())


@torch.no_grad()
def evaluate(net,role,ep,x,ref):
    _,d,_ = ep
    y,t,f,expect,alt = response(net,role,ep)
    p = pool(net,ref)
    q, clipped = queries(net,ep)
    ways = [y, response(net,role,ep,'single')[0], response(net,role,ep,'pool',p)[0],
            response(net,role,ep,'other',p)[0]]
    controls = [q,expect,alt,t*0]
    trained = float((net(x)-reward(x,role)).square().mean().sqrt())
    # Inputs for interchanges are held out from the standard stream.
    v = ep[0]
    edit_error = float((net(v)-reward(v,role)).square().mean().sqrt())
    return (measures(torch.stack(ways),t,f,d), measures(torch.stack(controls),t,f,d),
            np.array([trained,edit_error,clipped]))


def one(seed,spec):
    ep,ref = episodes(seed,384), episodes(seed+132000,384)
    x = 2*torch.rand(2048,8,generator=torch.Generator().manual_seed(seed+6000))-1
    rr = [[evaluate(net,role,ep,x,ref) for i,net in train(seed,role,*spec,check=STEPS)]
          for role in range(2)]
    return {name:np.asarray([[z[j] for z in row] for row in rr])
            for j,name in enumerate(['intervention','controls','quality'])}


def run(path,k):
    base = Path(path)/str(k)
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        p = base/f'{seed}.npz'
        if p.exists():
            continue
        rec = one(seed,FAMS[k])
        assert all(np.isfinite(x).all() for x in rec.values())
        stage = p.with_suffix('.tmp.npz')
        np.savez_compressed(stage,**rec)
        stage.replace(p)
        print(seed,k,flush=True)


def read(path,k):
    rows = []
    for seed in SEEDS:
        with np.load(Path(path)/str(k)/f'{seed}.npz') as f:
            rows.append(dict(f.items()))
    return {key: np.stack([z[key] for z in rows]) for key in rows[0]}


def report(path):
    for k, spec in enumerate(FAMS):
        z = read(path,k)
        # seed, role, step, intervention, layer, source status, metric.
        y = z['intervention'][:,:,:,:,:,0,:]
        c = z['controls'][:,:,:,:,0,:]
        q = z['quality']
        a = y[:,:,: ,0,1,:]
        b = a.mean(1)
        print(spec, 'trajectory',np.round(np.column_stack(
            [q[:,:,:,0].mean((0,1)),b.mean(0)[:,:6]]),4))
        print('test and clipping',q[:,:,-1].mean((0,1)).round(6))
        print('final paired by layer',np.round(y[:,:,-1,0].mean((0,1)),4))
        print('other methods L1 + controls',np.round(np.concatenate(
            (y[:,:,-1,1:,1],c[:,:,-1]),axis=2).mean((0,1)),4))
        print('winning sender L1',z['intervention'][:,:,-1,0,1,1].mean((0,1)).round(4))
        final = b[:,-1]
        for alt in [0,-1]:
            delta = y[:,:,-1,0,alt,1].mean(1)-final[:,1]
            print('saved vs',alt,ci(delta,.025,5),boot(delta,alpha=.025),wilson(delta>0))
        print('saved vs extra',ci(c[:,:,-1,0,1].mean(1)-final[:,1]))
        print('final signed ahead',ci(final[:,2]),'conditional',
              ci((a[:,:,-1,3]-a[:,:,-1,4]).mean(1)), 'rmse',ci(final[:,0]))
        print('better vs 100',ci(b[:,1,1]-final[:,1]),'vs 400',ci(b[:,2,1]-final[:,1]))
        qual = q[:,:,-1,0] < .025
        print('each meets .025, two signs, both <.25 and accurate, price and use improve 100-end',
              wilson(qual.all(1)),wilson((a[:,:,-1,2]>.5).all(1)),
              wilson((qual&(a[:,:,-1,0]<.25)).all(1)),
              wilson(((q[:,:,1,0]>q[:,:,-1,0])&(a[:,:,1,1]>a[:,:,-1,1])).all(1)))


if __name__ == '__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
