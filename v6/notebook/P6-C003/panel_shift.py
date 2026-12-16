"""Literal union bound on ranked dissent: how much does pair selection cost?"""
from verdict import Court,at,SEEDS,choose,np,torch,sys


def keyed(folder,part):
    court=Court(folder,part)
    d=court.data
    pair,trio=court.p,court.t
    k=d.k[pair.i[:,None],pair.c]
    comp=pair.n-k.sum(1)
    pids,tids=pair.items,trio.items
    local=np.searchsorted(pids,tids)
    assert np.array_equal(pids[local],tids)
    total=d.tricount[tids]
    weight=np.bincount(pair.i,weights=comp,minlength=len(d.n))
    assert np.all(weight[tids]==3*total)
    w=np.zeros(len(d.n))
    w[tids]=d.groups[tids]/(3*total)
    ratio=w[pair.i]*comp
    assert (ratio<=(2*pair.n-3)/3+1e-9).all()
    def compare(value):
        x=pair.hit.any(1)-(choose(value[pair.ix])*pair.hit).sum(1)
        y=trio.hit.any(1)-(choose(value[trio.ix])*trio.hit).sum(1)
        r=pair.avg(x)
        s=pair.avg(x*ratio)[local]
        z=trio.avg(y)
        assert ((z<=3*s+1e-9)&(z>=1.5*s-1e-9)).all()
        return [r.mean(),r[local].mean(),s.mean(),z.mean(),np.minimum(1,3*s).mean()]
    print(part,'max ratio',ratio.max(),'errors: ordinary, eligible, weighted pair, trio, clipped upper')
    print('time',np.round(compare(-d.raw),5))
    with torch.no_grad():
        for arm in ['worth','credit','bench']:
            a=[]
            for seed in SEEDS:
                net=at(folder,seed,arm,1200)
                a.append(compare(net.price(court.hidden(net))[:,:,0].numpy()))
            print(arm,np.mean(a,0).round(5))


if __name__=='__main__':
    for s in ['check','last']:
        keyed(sys.argv[1],s)
