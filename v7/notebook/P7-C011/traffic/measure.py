"""Held-out decisions. Use the same signal inside the contract and when the other side is indemnified."""
from ledgers import *
import json


def extract(folder,snapshots=None):
    cfg=json.loads((folder/'settings.json').read_text())
    for f in sorted(folder.glob('stock_*.npz')):
        info=np.load(f)
        names,keys=info['names'],info['keys']
        g=info['genome']
        for h,stage in enumerate(info['stages']):
            if snapshots is not None and stage not in snapshots:continue
            for j,m in enumerate(names):
                s=School(**cfg['schools'][m])
                for l,key in enumerate(keys):
                    yield int(key),str(m),s,int(stage),g[h,j,l]


def beats(v):
    d=v[...,1]-v[...,0]
    return (d>0).astype(float)+.5*(d==0)


def outcome(x,s,g):
    y=qscore(x,s.weight)
    v=behavior(x,s,g)
    dy=y[:,1]-y[:,0]
    pred=beats(v)
    gap=np.maximum(0.,dy)-pred*dy
    return gap.mean(),np.where(dy>0,pred,1.-pred).mean()


def measure(key,name,s,t,g,n=1024):
    u=facts(key,n)
    x=history(u,s)
    gap,hit=outcome(x,s,g)
    fixed=history(u,School(mode='patch'))
    all_pairs=history(u,School(mode='random'))
    near,known=outcome(fixed,s,g)
    actual,across=outcome(all_pairs,s,g)
    # Natural variations where receipts and other outcomes emerge from g and shares.
    ext=history(u,School(alternate=True))
    test,redo=outcome(ext,s,g)
    r=dict(key=key,arm=name,time=t,gap=gap,hit=hit,within=known,near=near,across=across,real=actual,
           transfer=test,terms=redo)
    opts=option_set(key,.003,n)
    for param,x in opts.items():
        p=x[:,0,2]
        marker=p<.50
        observed=beats(behavior(x,s,g))
        held=x.copy()
        held[:,1,3]=held[:,0,3]
        constant=beats(behavior(held,s,g))
        true=qscore(x,s.weight)
        margin=true[:,1]-true[:,0]
        best=beats(true)
        r[param+'_low']=observed[marker].mean()
        r[param+'_high']=observed[~marker].mean()
        r[param+'_held_low']=constant[marker].mean()
        r[param+'_held_high']=constant[~marker].mean()
        r[param+'_edge']=np.mean(margin*observed)
        r[param+'_ideal']=np.maximum(0.,margin).mean()
        r[param+'_hold']=constant.mean()
        r[param+'_score']=np.mean(np.where(best==1.,observed,np.where(best==0.,1.-observed,.5)))
    return r


def data(folder,snapshots=None,n=1024):
    return pd.DataFrame(measure(*rec,n=n) for rec in extract(Path(folder),snapshots))


if __name__=='__main__':
    d=data(sys.argv[1],[int(sys.argv[2])])
    print(d.drop(columns='key').groupby('arm').mean().T.round(4).to_string())
    d.to_csv(Path(sys.argv[1])/'metrics.csv',index=False,lineterminator='\n')
