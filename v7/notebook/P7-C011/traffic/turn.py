"""Owned effects and externally matched settlement. All probes issued on held-out replicas."""
from measure import *


def probes(key,n=512,fee=.003):
    gen=np.random.default_rng([key,616001])
    p=gen.uniform(.35,.44,n)
    p=np.r_[p,1.-p]
    R=gen.uniform(.07,.18,n*2)
    q=gen.uniform(.30,.40,n*2)
    H=p*q
    data=[]
    # original, inert debit, spent for aid, free extra aid, higher receipt
    for c,amount in [(0.,0.),(-fee,0.),(-fee,.30),(0.,.30),(fee,0.)]:
        data.append(np.stack((R+c,H+amount*p,p),axis=1))
    cards=np.stack(data,axis=1)
    orig=inferred(cards)
    alt=cards.copy()
    alt[...,1]=alt[...,2]-alt[...,1]
    replaced=inferred(alt)
    market=lambda u:np.concatenate((cards,u[...,None]),axis=2)
    return {'regular':market(orig),'mirrored':market(replaced),
            'neutral':market((orig+replaced)*.5),
            'fixed':market(np.broadcast_to(orig[:,0:1],orig.shape))}


def rates(x):
    default,waste,paid,free,income=x.T
    buy=paid>default
    aid=(free>default)&(paid>waste)
    normal=(income>default)&(default>waste)&(free>paid)
    return {'buy':buy,'keep':normal,'favor':aid,'pass':buy&normal&aid,
            'lower':(waste>default)&(income<default),'passive':buy&(waste>=paid),
            'waste':waste>default,'both':(free>default)&(income>default)}


def single(key,name,s,t,g,n=512):
    cards=probes(key,n)
    r=dict(key=key,arm=name,time=t)
    for kind,x in cards.items():
        y=behavior(x,s,g)
        for code,z in rates(y).items():
            for side,col in [('low',z[:n]),('high',z[n:])]:
                r[f'{kind}_{code}_{side}']=col.mean()
    side=rates(qscore(cards['regular'],.4))['pass']
    assert side[:n].all() and not side[n:].any()
    side=rates(qscore(cards['mirrored'],.4))['pass']
    assert not side[:n].any() and side[n:].all()
    return r


def more(folder,times=None,n=512):
    return pd.DataFrame(single(*rec,n=n) for rec in extract(Path(folder),times))


if __name__=='__main__':
    d=more(sys.argv[1],[int(sys.argv[2])])
    print(d.groupby('arm')[['regular_buy_low','regular_pass_low','regular_pass_high','regular_lower_low',
                            'regular_keep_low','fixed_pass_low','mirrored_pass_low','mirrored_pass_high']].mean().round(4).to_string())
    d.to_csv(Path(sys.argv[1])/'probes.csv',index=False,lineterminator='\n')
