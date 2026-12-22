"""Exploratory checks contributed by the internal reconstruction. Reuses market.py data."""
from market import *


def run(out):
    src=load(out)
    g,b,keys=src['G'],src['b'],src['keys']
    schools=observe(g,b,P)
    sch=schools[0]['angle'][:,None]
    agents=[]
    for mode in ('local','independent','sweep'):
        a,_,_=choose(keys,g,b,sch,512,True,mode)
        mine=regret(ask(g,b,a))
        own=np.arange(len(keys))
        for label,proposals in (
            ('personal',a),('other',a[:,::-1]),('sibling',a[own^1])):
            r=regret(ask(g,b,proposals))
            agents.append(dict(mode=mode,origin=label,loss=r.mean(),gap=(r-mine).mean()))
        # Payoff from using *all* other buyers of that side in turn.
        r=np.mean([regret(ask(g,b,np.roll(a,i,axis=0))) for i in range(1,len(keys))],axis=0)
        agents.append(dict(mode=mode,origin='same_job',loss=r.mean(),gap=(r-mine).mean()))
    table(out,'exchange',agents)
    bids=[]
    d=np.abs(b[:,0,1]-b[:,1,1])
    for r in schools:
        y=r['y']
        accept=(r['gain']>0)
        z=np.where(accept,y,b[:,:,1])
        e=np.abs(z[:,0]-z[:,1])
        same=accept.all(1)&(y.prod(1)>0)
        for cutoff in (0.,.02,.08,.16):
            both=same&(np.abs(y)>cutoff).all(1)
            bids.append(dict(rule=r['name'],cutoff=cutoff,shared=both.sum(),n=len(keys),
                 old_mean=d.mean(),new_mean=e.mean(),old_median=np.median(d),new_median=np.median(e),
                 closer=(e<d).sum(),farther20=(e-d>.2).sum(),
                 gap_group=e[both].mean() if both.any() else 'NA',
                 gap_original=d[both].mean() if both.any() else 'NA'))
    table(out,'frequency',bids)


if __name__=='__main__':
    run(sys.argv[1])
