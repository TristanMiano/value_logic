"""Exploratory replay of the existing 64 opportunity sets with a third worker."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from renew import trial,market
from play import game, save
from ford import both,ridge


def raw(block):
    def diff(z):
        h=both(z).astype(float)
        return h[:,0]-h[:,1]
    x,y=game([11821,32,block,22],24576)
    test=diff(x)
    choices=[]
    for j in range(2):
        z,g=game([11821,32,block,20+j],512)
        pred=test@ridge(diff(z)[None],g[:,:,0]-g[:,:,1])[0]
        m=np.where(pred>0,y[:,:,0],y[:,:,1])
        choices.append(m==y.max(-1))
    # No difference between versions of the raw scheme.
    return np.repeat(np.array(choices)[:,None,None],2,axis=1)


def auction(results,broad,fee):
    score=results[:,:,:,:8192].mean(-2)
    hidden=results[:,:,:,16384:].mean(-2)
    cost=np.array([0,broad,fee])[None,None,:,None]
    bids=score-cost
    public=bids.argmax(2)
    residual=(bids.max(2)[:,0]-bids.max(2)[:,1]).mean()
    paid=public[:,:,None,:]
    realized=np.take_along_axis(hidden-cost,paid,2).squeeze(2)
    return dict(broad=broad,raw_fee=fee,raw=(public==2).mean(),lesson=(public==1).mean(),
                residual=residual, deployed=(realized[:,0]-realized[:,1]).mean(),
                raw_joint=(public[0]==2).mean(),raw_backup=(public[1]==2).mean(),
                lesson_joint=(public[0]==1).mean(),lesson_backup=(public[1]==1).mean())


def compare(block):
    _,p=trial(block,n=24576)
    work=market(np.concatenate([p,raw(block)],axis=2),1)
    for broad in (.065,.015,0.):
        for fee in [0.,.005,.02,.04,.08,2.]:
            yield dict(block=block,**auction(work,broad,fee))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('first',type=int,nargs='?')
    p.add_argument('stop',type=int,nargs='?')
    p.add_argument('--step',type=int,default=1)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent/'local')
    p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'tables')
    a=p.parse_args()
    a.root.mkdir(parents=True,exist_ok=True)
    if a.first is None:
        d=pd.concat([pd.read_csv(a.root/f'alt_{k}.csv') for k in range(8100,8164)])
        assert len(d)==64*18 and len(d.block.unique())==64
        mean=d.groupby(['broad','raw_fee']).mean().drop(columns='block')
        # The unaffordable option must reproduce the original control.
        original=pd.read_csv(a.out/'notice.csv')
        ctl=original.query("test=='open' and lag==1 and n==8192").set_index('fee')
        for fee in [.015,.065]:
            np.testing.assert_allclose(mean.loc[(fee,2.)].residual,ctl.loc[fee].public,atol=1e-7)
            np.testing.assert_allclose(mean.loc[(fee,2.)].deployed,ctl.loc[fee].realized,atol=1e-7)
        print(mean.round(7).to_string())
        mean.to_csv(a.out/'substitute.csv',float_format='%.9g',lineterminator='\n')
    else:
        for k in range(a.first,a.stop,a.step):
            save(list(compare(k)),a.root/f'alt_{k}.csv')
            print(f'{k} complete',flush=True)
