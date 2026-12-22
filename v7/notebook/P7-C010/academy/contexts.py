"""Exploratory audit of what a constant appointment price must generalize over."""
from range_test import *


def run_slices(out,keys):
    ts,plans=menu(np.arange(len(keys))*4+3)
    f=feedback(keys)
    rows=[]
    for old,law in enumerate([Law(mix=0.,free=1.),Law(crossed=True,free=1.,person=.25)]):
        parent=training(keys,64,law,'joint')
        for name,count,who in [('start',0,-1),('money',0,0),('cash',16384,0),('bonus',16384,1)]:
            p=parent if who<0 else branch(parent,f,who,count)
            c=values(p,ts)@plans.transpose(0,2,1)
            b=.85*(ts[:,None,:]@plans.transpose(0,2,1))
            case=c.reshape(len(c),2,7,3,-1)
            for tag,y in [('common',case),('mark',case[:,:1]),('same_fee',case[:,:,:,:1]),
                       ('no_bank',case[:,:,0:1]),('all_power',case[:,:1,:,:1]),
                       ('all_cash',case[:,:1,3:4]),('single',case[:,:1,:1,:1])]:
                cc=y.reshape(len(c),-1,c.shape[-1])
                err,v=fit(b,cc)
                # Best bid-sorted fit alone, closed form for the single slope.
                span=b[:,0,-1]
                lo,hi=cc[:,:,-1].min(1),cc[:,:,-1].max(1)
                vp=(lo+hi)/(2*span)
                assert np.allclose(fit(b[:,:,-1],cc[:,:,-1])[0],(hi-lo)/2,atol=1.e-10)
                charged=np.max(np.abs(cc-vp[:,None,None]*b),(1,2))
                rows.append(dict(history=old,stage=name,context=tag,number=cc.shape[1],
                      risk=err.mean(),v=v.mean(),admit=(err<=.008).mean(),
                      pair=((hi-lo)/2).mean(),excess=(charged-err).mean(),
                      target=np.max(abs(cc-.15*b),(1,2)).mean()))
    table(out,'contexts',rows)


if __name__=='__main__':
    run_slices(sys.argv[1],np.arange(95600,95728))
