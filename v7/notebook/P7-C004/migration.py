"""Track sign, common lesson, and actual reproductive selection separately."""
import sys
from pathlib import Path
import numpy as np
from harvest import LABEL, BOOK, NAMES
from summary import table,interval,contrasts


def load(work,scenario,k,run=0):
    with np.load(work/'lagoon'/scenario/f'{k}_{run}.npz') as z:
        return {key:{field:z[field][j] for field in ('history','genes','mode','levels','settings')}
                for j,key in enumerate(z['keys'].tolist())}


def unit(x):
    return x/np.maximum(1.e-9,np.linalg.norm(x,axis=-1,keepdims=True))


def leading(a):
    eig,u = np.linalg.eigh(a.T@a/len(a))
    return u[:,-1],eig[-1]


def compare(a,b):
    u,m = leading(a)
    v,n = leading(b)
    # Raw cosines average over all pairs, with no pairing of descendants.
    dot = a@b.T
    return dict(direction=abs(u@v), within=.5*(m+n), match=dot.mean(),
                axis=abs(dot).mean(),mean=unit(a.mean(0))@unit(b.mean(0)),
                same=np.sign(a[:,1]).mean()*np.sign(b[:,1]).mean())


def budgets(z):
    return dict(zip(BOOK,z['levels'].mean(0)))


def export(work,ids):
    tests, final, past, reset, raw = [],[],[],[],[]
    for name in LABEL:
        a = [load(work,name,k,0) for k in ids]
        b = [load(work,name,k,1) for k in ids]
        def value(key,term):
            if term in BOOK:
                return np.array([budgets(x[key])[term] for x in a])
            return np.array([x[key]['history'][-1,NAMES.index(term)] for x in a])
        def gap(t,key,rival):
            return value(key,t)-value(rival,t)
        def together(key):
            return [compare(x[key]['genes'],y[key]['genes']) for x,y in zip(a,b)]
        def same(key):
            return np.array([r['direction'] for r in together(key)])
        if name=='orient':
            tests += [('adapt',gap('align','flip','neutral'),'>',.35),
                      ('teach',gap('local','flip','neutral'),'>',.35),
                      ('fixed',gap('receipt','flip','fixed'),'>',.02),
                      ('split',gap('receipt','flip','split'),'>',.003),
                      ('sweep',value('evolve','split'),'>',.65),
                      ('charge',gap('flip','capacity','evolve'),'>',.55),
                      ('again',same('flip'),'>',.70),
                      ('contrast',same('flip')-same('neutral'),'>',.30)]
        if name=='monsoon':
            tests.append(('steady',value('fixed','polarity'),'>',.55))
        if name=='even':
            tests.append(('abundant',value('fixed','common_signed'),'>',.55))
        for key in b[0]:
            pairs = together(key)
            for p in pairs[0]:
                data = np.array([x[p] for x in pairs])
                reset.append(dict(regime=name,reader=key,target=p,minimum=data.min(),maximum=data.max(),
                                  **interval(data)))
        for key in a[0]:
            data = np.stack([r[key]['history'] for r in a])
            for i,y in enumerate(data.transpose(1,0,2)):
                past.append(dict(regime=name,reader=key,day=600*(i+1),**dict(zip(NAMES,y.mean(0)))))
            for tag in (*NAMES,*BOOK):
                y = value(key,tag)
                final.append(dict(regime=name,reader=key,measure=tag,minimum=y.min(),maximum=y.max(),
                                  **interval(y)))
            if name=='orient':
                for j,k in enumerate(ids):
                    raw.append(dict(k=k,reader=key,**dict(zip(NAMES,data[j,-1])),
                                    **budgets(a[j][key])))
    contrasts(work,'ecology',tests,True)
    table(work,'ecology_states',final)
    table(work,'ecology_time',past)
    table(work,'ecology_return',reset)
    table(work,'ecology_draws',raw)


if __name__=='__main__':
    export(Path(sys.argv[1]),range(10,74))
