"""Learn anonymous transitions. Translate to new capacities via a dictionary search."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from meter import Site, Lab
from pulse import fit,describe
from coverage_check import effect
from book import table

ARMS=('dense','each','short','capital','local','impact')
COLUMNS=('trials','length','entries','tokens','recognized','table','edges','component_states','atom','choices')


def matrix(w,c):
    # Waiting levels, in order. State 0 is permanent success, c+1 failure.
    return tuple((0 if i==-1 else c+1 if i==-2 else i+1) for i in effect(w,c))


def recruit(lab,design,cut,lookup,whole):
    model=fit(lab.letters,lab.counter(),cut,design)
    inferred=describe(model)
    sizes=set(lab.site.menu[j][0] for j in lab.select)
    ok=inferred is not None and set(inferred)==sizes
    def directions(t):
        # No government labels: the operator knows which sense of the service it prices.
        return tuple((2*x-1)*(1 if lab.role=='take' else -1) for x in t)
    prediction=[]
    exact=[]
    options=[]
    for i,t in enumerate(lab.moves):
        true=directions(t)
        if ok:
            cand=[u for u in lookup if all(lookup[u][c-1]==tuple(inferred[c][1:-1,i])
                                            for c in sizes)]
            if not cand:
                ok=False
                break
            prediction.append(lookup[cand[0]])
            exact.append(cand[0]==true)
            options.append(len(cand))
    if ok:
        matched=0
        edges=0
        full=True
        for i,t in enumerate(lab.moves):
            for c,want in enumerate(lookup[directions(t)],1):
                matches=sum(x==y for x,y in zip(want,prediction[i][c-1]))
                matched+=matches
                edges+=c
                full=full and matches==c
                if c in sizes and design=='best':
                    assert matches==c
        ratio=matched/edges
        atom=np.mean(exact)
        choices=np.mean(options)
    else:
        full=False
        ratio=atom=choices=0.
    if whole:
        assert full
    return np.array([model.trials,model.steps,len(lab.select),model.trials*len(lab.select),
                     int(ok),int(full),ratio,model.coverage(),atom,choices])


def run(work,k,keys,limit=5,deploy=12):
    site=Site(k)
    lookup={w:[matrix(w,c) for c in range(1,deploy+1)]
            for l in range(1,limit+1) for w in product([-1,1],repeat=l)}
    assert deploy>=k>=limit
    dest=Path(work)/'res'
    dest.mkdir(exist_ok=True)
    for ix in keys:
        pair=[]
        for j,role in enumerate(('take','park')):
            seed=int(np.random.SeedSequence([112824,k,ix,j]).generate_state(1)[0])
            rng=np.random.default_rng([4833,k,ix,j])
            one={c:site.menu.index((c,int(rng.integers(c)))) for c in range(1,k+1)}
            menus=[range(len(site.menu)),one.values(),[one[1],one[limit]],
                   [one[limit]],[one[1]],one.values()]
            result=[]
            for i,menu in enumerate(menus):
                lab=Lab(site,role,seed,select=menu,bundles=3)
                code=[tuple(x) for x in lab.moves]
                if i==0:
                    start=code
                else:
                    assert code==start
                result.append(recruit(lab,'init' if i==5 else 'best',k,lookup,i<=2))
            pair.append(np.stack(result))
        np.savez(dest/f'{k}-{ix}.npz',results=np.stack(pair),arms=ARMS,fields=COLUMNS)


def readings(work,k,keys):
    rows=[]
    for i in keys:
        with np.load(Path(work)/'res'/f'{k}-{i}.npz') as f:
            rows.append(f['results'])
            assert tuple(f['arms'])==ARMS
    return np.stack(rows)


def score(work):
    keys=range(101,197)
    records=[]
    units=[]
    for k in (6,8):
        x=readings(work,k,keys)
        for j,name in enumerate(ARMS):
            p=x[:,:,j]
            records.append(dict(bound=k,method=name,both=p[...,5].prod(1).mean(),
                             **dict(zip(COLUMNS,p.mean((0,1))))))
            for idx,u in zip(keys,p):
                units.append(dict(bound=k,index=idx,method=name,matched=u[:,5].prod(),
                                  **dict(zip(COLUMNS,u.mean(0)))))
    table(work,'resolution',records)
    table(work,'resolution_units',units)


if __name__=='__main__':
    if sys.argv[2]=='score':
        score(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]),list(map(int,sys.argv[3:])))
