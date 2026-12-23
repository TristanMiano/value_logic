"""When can a learned buyer profitably change teacher on learning the assessment?"""
import argparse
from pathlib import Path
from scipy.stats import t
import numpy as np
from ford import school,ridge
from play import features,game,save


def trial(block,n=16384,w=32):
    def key(n):
        return [11821,w,block,n]
    pupils=[game(key(20+i),512) for i in range(2)]
    x,y=game(key(22),n)
    choices=[]
    for i in range(2):
        fit=school(key(i),key(2+i),w=w)
        h=features(fit,x)[0][1][1][[0,3]]
        arms=[]
        for z,g in pupils:
            zf=features(fit,z)[0][1][1][[0,3]]
            head=ridge(zf,g[:,:,0]-g[:,:,1])
            arms.append((h@head)>0)
        choices.append(arms)
    # pupil, fit, school, board, direction
    actions=np.asarray(choices).transpose(1,0,2,3,4)
    m=np.where(actions,y[:,:,0],y[:,:,1])
    return m,m==y.max(-1)


def market(s,lag):
    # pupil, fit, curriculum, board, direction
    a,b=s.astype(float)
    b=np.roll(b,-lag,axis=-1)
    shared=(a[0]*b[0]+a[1]*b[1])*.5
    split=(a[0]*b[1]+a[1]*b[0])*.5
    both=np.stack([shared,split])
    either=a.mean(0)+b.mean(0)-both
    assert np.allclose(either[0]+both[0],both[1]+either[1])
    # rule, allocation, curriculum, board, direction
    return np.stack([both,either])


def quotes(d,fee):
    # Both, backup public. Common, split columns.
    y=d-np.array([0.,1.])[None,None,:,None]*fee
    v=y.max(2)
    p=v[:,0]-v[:,1]
    a=v.mean(0)-y.mean(0).max(1)
    return p,a


def evaluate(work,fee,window):
    # One fair draw of the grading rule (both or backup) and the taught version(s).
    # Public evidence, appraisal of early notice and evaluation never share rows.
    d=work[:,:,:,:window].mean(-2)
    extra=work[:,:,:,8192:8192+window].mean(-2)
    test=work[:,:,:,16384:].mean(-2)
    price,_=quotes(d,fee)
    _,info=quotes(extra,fee)
    adj=price.mean(0)-info[0]+info[1]
    fee_vec=np.arange(2)[None,None,:,None]*fee
    pub=(d-fee_vec).argmax(2)
    hid=(d-fee_vec).mean(0).argmax(1)
    np.testing.assert_array_equal(hid[0],hid[1])
    def realized(indices):
        return np.take_along_axis(test-fee_vec,indices[:,:,None,:],axis=2).squeeze(2)
    known=realized(pub)
    unknown=realized(np.broadcast_to(hid,pub.shape))
    np.testing.assert_allclose(unknown.mean(0)[0],unknown.mean(0)[1],atol=1e-13)
    realized_premium=(known[:,0]-known[:,1]).mean(0)
    assert np.allclose(known.mean(0)[0]-unknown.mean(0)[0]-
                       (known.mean(0)[1]-unknown.mean(0)[1]),realized_premium)
    return dict(both=price[0].mean(), backup=price[1].mean(), public=price.mean(),
                private=0., early_shared=info[0].mean(), early_split=info[1].mean(),
                corrected=adj.mean(), err_public=np.abs(price.mean(0)).mean(),
                err_corrected=np.abs(adj).mean(),
                incorrect=(price.mean(0)+.004<0).mean(),
                corrected_incorrect=(adj+.004<0).mean(),
                broad_joint=pub[0].mean(), broad_backup=pub[1].mean(),
                early_gain_shared=(known-unknown).mean((0,2))[0],
                early_gain_split=(known-unknown).mean((0,2))[1],
                realized=realized_premium.mean())


def run(block):
    realized,opening=trial(block,n=24576)
    for tag,outcome in [('open',opening),('win',realized>0)]:
        for lag in [1,8]:
            work=market(outcome,lag)
            for fee in [.015,.065]:
                for n in [128,8192]:
                    yield dict(block=block,test=tag,lag=lag,fee=fee,n=n,
                               **evaluate(work,fee,n))


def report(directory,out):
    import pandas as pd
    d=pd.concat([pd.read_csv(directory/f'early_{k}.csv') for k in range(8100,8164)])
    assert d.shape[0]==16*64 and len(d.block.unique())==64
    out.mkdir(exist_ok=True,parents=True)
    means=d.groupby(['test','lag','fee','n']).mean().drop(columns='block')
    means.to_csv(out/'notice.csv',float_format='%.9g',lineterminator='\n')
    def cut(n=8192,fee=.065,tag='open',lag=1):
        return d.loc[(d.n==n)&(d.fee==fee)&(d.test==tag)&(d.lag==lag)].set_index('block').sort_index()
    main,small,cheap,changed=cut(),cut(n=128,fee=.015),cut(fee=.015),cut(fee=.015,tag='win')
    tests=[('negative residual',-main.public,.003),
           ('different customers',-cut(lag=8).public,.002),
           ('reproduced loss',-main.realized,.003),
           ('information helps in use',main.early_gain_shared,.0015),
           ('buy different lesson',main.broad_joint-main.broad_backup,.4),
           ('independent correction',main.err_public-main.err_corrected,.002),
           ('wrong sign repaired',main.incorrect-main.corrected_incorrect,.25),
           ('sparse correction hurts',small.err_corrected-small.err_public,.0002),
           ('winning residual',changed.public,.00005),
           ('opposite at same fee',-cheap.public,.00005)]
    records=[]
    units={}
    for k,(label,values,bound) in enumerate(tests,1):
        r=t.isf(.025/len(tests),63)*values.std()/8
        avg=values.mean()
        records.append(dict(test=k,forecast=label,minimum=bound,mean=avg,
                            lower=avg-r,upper=avg+r,pass_lower=bool(avg-r>bound)))
        units[label]=values
    print(pd.DataFrame(records).to_string(index=False))
    save(records,out/'notice_tests.csv')
    pd.DataFrame(units).to_csv(out/'notice_blocks.csv',float_format='%.9g',lineterminator='\n')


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
        report(a.root,a.out)
    else:
        for i in range(a.first,a.stop,a.step):
            save(list(run(i)),a.root/f'early_{i}.csv')
            print(f'{i} complete',flush=True)
