"""Decision meaning of range.py's error, on the same buyers."""
from range_test import *


def audit(out,keys):
    ts,plans=menu(np.arange(len(keys))*4+3)
    f=feedback(keys)
    rows=[]
    for old,law in enumerate([Law(mix=0.,free=1.),Law(crossed=True,free=1.,person=.25)]):
        parent=training(keys,64,law,'joint')
        for name,count,who in [('start',0,-1),('money',0,0),('cash',16384,0),('bonus',16384,1)]:
            p=parent if who<0 else branch(parent,f,who,count)
            c=values(p,ts)@plans.transpose(0,2,1)
            w=c[:,:,-1]
            l,h=w.min(1),w.max(1)
            span=.85*(ts*plans[:,-1]).sum(-1)
            rule=.15*span[:,None]*(name=='bonus')
            # Analytical best context-blind deterministic and randomized regrets.
            cut=(l+h)/2
            assert (span>0).all()
            assert np.all(abs(w)<.1)
            z=np.linspace(-.10,.10,201)
            r=np.maximum(h[:,None]-z,0.)
            s=np.maximum(z-l[:,None],0.)
            assert np.max(np.abs(np.minimum(r,s).max(1)-(h-l)/2))<=.000501
            assert np.max(np.abs((r*s/(r+s)).max(1)-(h-l)/4))<=.000501
            take=w>.008
            frac=take.mean(1)
            rows.append(dict(history=old,stage=name,low=l.mean(),high=h.mean(),
                  lo_limit=l.min(),hi_limit=h.max(),always=(l>.008).sum(),
                  both=((l<=.008)&(h>.008)).sum(),never=(h<=.008).sum(),
                  share=frac.mean(),oracle=np.minimum(frac,1-frac).mean(),
                  error=np.mean(take!=(rule>.008)) if name in ['bonus','cash'] else None,
                  deterministic=np.mean(h-l)/2,mixed=np.mean(h-l)/4,
                  mean_loss=w.var(1).mean()/.4,mid_loss=np.mean((w-cut[:,None])**2)/.4))
    table(out,'fees',rows)


if __name__=='__main__':
    audit(sys.argv[1],np.arange(95600,95728))
