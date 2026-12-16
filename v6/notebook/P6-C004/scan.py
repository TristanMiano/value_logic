"""Find exact binary readings across all trained networks by rank gaps."""
from replay import *
from fit import CONFIG,SEEDS
from compact import ARMS,RUN
from precise import REGIMES,RUNS


def layers(src,tag,s,g):
    if tag in ARMS:
        return restore(src/'compact',tag,s)(features(g))
    if tag in REGIMES:
        h=torch.from_numpy(g.x)
        maps=[]
        net=obtain(src/'precise',tag,s)
        for j in range(4):
            h=net.seq[2*j+1](net.seq[2*j](h))
            maps.append(h)
        return maps
    return load(src/'dense',tag,s)(torch.from_numpy(g.x))[1]


@torch.no_grad()
def study(folder):
    a=Readings(Game())
    g=a.g
    v=g.live
    cats=[j for j in range(a.n) if np.array_equal(np.unique(a.Y[v,j]),[0.,1.])]
    print('binary',len(cats))
    by_size={}
    for j in cats:
        by_size.setdefault(int(a.Y[v,j].sum()),[]).append(j)
    counts=[]
    hits=[]
    for params,seeds in [(CONFIG,SEEDS),(REGIMES,RUNS),(ARMS,RUN)]:
        for tag in params:
            for s in seeds:
                data=layers(folder,tag,s,g)
                h=np.column_stack([x[v].numpy() for x in data]).T.copy()
                pairs=[(l,u) for l,x in enumerate(data,1) for u in range(x.shape[1])]
                order=np.argsort(h,axis=1)
                vals=np.take_along_axis(h,order,1)
                n=[set() for _ in data]
                for size,js in by_size.items():
                    for sign in [1,-1]:
                        t=-size if sign==1 else size
                        which=np.flatnonzero(vals[:,t]-vals[:,t-1]>1.e-5)
                        if not len(which):
                            continue
                        cols=order[which,t:] if sign==1 else order[which,:t]
                        for j in js:
                            for u in which[np.all(a.Y[v,j][cols]==1,axis=1)]:
                                l,k=pairs[u]
                                n[l-1].add(k)
                                hits.append(dict(model=tag,seed=s,layer=l,unit=k,
                                         price=a.names[j],sign=sign,
                                         threshold=sign*(vals[u,t]+vals[u,t-1])/2))
                counts.append(dict(model=tag,seed=s,all_layers=int(all(n)),
                    **{'L'+str(i+1):len(n[i]) if i<len(n) else '' for i in range(4)}))
                if all(n):
                    print(counts[-1])
    for tag in dict.fromkeys(x['model'] for x in counts):
        rows=[x for x in counts if x['model']==tag]
        print(tag,[sum(bool(x['L'+str(i+1)]) for x in rows) for i in range(4)])
    tab(folder/'read'/'binary.csv',counts)
    tab(folder/'read'/'thresholds.csv',hits)


if __name__=='__main__':
    study(Path(sys.argv[1]))
