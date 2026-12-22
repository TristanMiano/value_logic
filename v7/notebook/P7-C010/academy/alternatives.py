"""Sensitivity of historical-market results. Uses the examined sales cohorts."""
from fund import *
from pathlib import Path
from csv import DictReader


def panel(path):
    with path.open(encoding='utf8') as file:
        rows=list(DictReader(file))
    side=np.array([int(x['side']) for x in rows]).reshape(-1,2)
    assert (side==[0,1]).all()
    keys=np.array([int(x['key']) for x in rows]).reshape(-1,2)
    assert (keys[:,0]==keys[:,1]).all()
    g=np.array([list(map(float,(x['xx'],x['xy'],x['xy'],x['yy']))) for x in rows])
    b=np.array([list(map(float,(x['x'],x['y']))) for x in rows])
    return g.reshape(-1,2,2,2),b.reshape(-1,2,2),keys[:,0]


def ties(keys,g,b,size,bits):
    steps=2**bits
    h=(.03-FEE)/steps
    offset=np.array([random(int(k),1241).random() for k in keys])
    u=np.pi*(np.arange(size)+offset[:,None])/size
    x,y=quote(g,b,np.cos(u[:,None,:]),np.sin(u[:,None,:]))
    benefit=gain(x,y,b,OLD*SIGNS)
    rank=np.floor((benefit-FEE)/h).clip(-1,steps-1)
    full=rank.min(1)
    single=rank.max(1)
    # Price for each possible count, restricted to what was tried. The first
    # market always admits a positive price for at least one customer.
    one=np.where(single>=0,FEE+h*single+GRANT,0.)
    both=np.where(full>=0,2*(FEE+h*full+GRANT),0.)
    best=np.maximum(both,one).max(1)
    old=(np.abs(b[:,:,1])>.06).all(1)&(b[:,:,1].prod(1)<0.)
    meets=(y.prod(1)>0)&(np.abs(y)>.08).all(1)&old[:,None]
    good=((both==best[:,None])&meets).any(1)
    bad=((both==best[:,None])&~meets).any(1)|(one==best[:,None]).any(1)
    return dict(questions=size,bits=bits,least=(~bad).sum(),most=good.sum(),
        tied=(((both==best[:,None])|(one==best[:,None])).sum(1)>1).sum())


if __name__=='__main__':
    out=Path(sys.argv[1])
    g,b,keys=(a[::2] for a in panel(HERE/'tables/market.csv'))
    table(out,'ties',[ties(keys,g,b,m,n) for m in (64,512) for n in (7,14)])
    changes=[]
    for x,y in [(-.1,.1),(.1,-.1),(.1,.1),(-.1,-.1),(0.,0.),(.05,.05),
                (-.05,.05),(.05,-.05),(.02,.02),(-.02,.02)]:
        z,pair,one=grid(g,b,np.array([[x,y]]))
        r=z['floor']
        changes.append(dict(left=x,right=y,joined=(pair>=FEE).sum(),
             mean=pair.mean(),signed=r['sign'].sum(),event=r['switch'].sum(),closer=r['closer'].sum()))
    table(out,'tastes',changes)
