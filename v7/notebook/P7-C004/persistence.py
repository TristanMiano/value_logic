"""What survives retraining? Separate rankings, level, and geometry."""
from pathlib import Path
import numpy as np
from recurrence import Runs
from summary import table, interval
from scipy.stats import rankdata
import sys


def paircorr(u,v):
    x = u-u.mean(-1,keepdims=True)
    y = v-v.mean(-1,keepdims=True)
    return (x*y).sum(-1)/np.sqrt((x*x).sum(-1)*(y*y).sum(-1))


def reports(work):
    d = Runs(work,'basic')
    # Keep both signs for functional profiles. All boards and widths share
    # a panel index for the standard-error calculation.
    between, price, layers, wins = [],[],[],[]
    for info,s,x,r in d.entries():
        fresh = s[...,3,:]
        base = fresh[...,:3]
        a,b = x[...,:2].reshape(-1,2).T
        acts = (base[...,2]>=.8)
        joint = (base[...,0]>=.75)&(base[...,1]>=.75)
        summary = dict(**info,board=(base[...,0]>=.75).sum(),move=(base[...,1]>=.75).sum(),
                       same=acts.sum(),joined=joint.sum(),high=(fresh[...,3]>=.8).sum(),
                       gap=abs(a-b).mean(),spread=(a-b).std(ddof=1),
                       again=(b>0).mean(),twice=((a>0)&(b>0)).mean(),
                       coin_a=np.mean(a),coin_b=np.mean(b),
                       translation=x[...,4].mean(),unchanged=x[...,3].mean(),
                       heavy=fresh[...,3].mean(),pred_err=abs(fresh[...,2]-fresh[...,4]).mean())
        between.append(summary)
    F = d.s
    for iw,w in enumerate(d.w):
        for j,step in enumerate(d.steps):
            for l in range(3):
                f = F[:,:,iw,:,j,l]
                for t,tag in enumerate(('init','batches','examples','independent','cross')):
                    r = f[:,:,:,t,:]
                    diag = np.nanmean(r,axis=(0,1,2))
                    ran = d.r[:,:,iw,0,l,:].mean((0,1))
                    layers.append(dict(width=w,step=step,layer=l+1,factor=tag,
                                       board=diag[0], move=diag[1], student=diag[2],
                                       important=diag[3], price_gap=diag[6],
                                       untrained_board=ran[0],untrained_move=ran[1],
                                       untrained_reader=ran[2]))
    pay = d.p
    assert pay.shape==(3,24,2,66,2,3,2,96)
    def prize(tag,layer=2,age=0):
        data = pay[:,:,:,d.tags.index(tag),age,layer]
        if 'minus_'+tag in d.tags:
            data = .5*(data+pay[:,:,:,d.tags.index('minus_'+tag),age,layer])
        return data.mean((0,2,-1))
    X = np.stack([prize(tag) for tag in d.tags[:32]],-1)
    for case,left,right in [('joint-win',prize('joint'),prize('victory')),
                            ('win-null',prize('victory'),prize('permuted')),
                            ('edge-win',.5*(prize('border')+prize('corner')),prize('victory')),
                            ('early-late',prize('victory',0,1),prize('victory',2,1))]:
        for name,val in zip(('A','B','B-A'),((left-right)[:,0],(left-right)[:,1],
                                             np.diff(left-right,axis=-1)[:,0])):
            price.append(dict(comparison=case,rep=name,above=(val>0).sum(),**interval(val)))
    def choose(u,v):
        return v[np.arange(len(u)),np.argmax(u,1)]
    for name,raw in [('individual',X),('plus_joint',np.concatenate([X,prize('joint')[:,:,None]],2))]:
        pair = raw.mean(0)
        for scale,first,second in [
            ('index',raw[:,0],raw[:,1]),
            ('full',pair[0:1],pair[1:2])]:
            shared = (first.argmax(1)==second.argmax(1)).mean()
            value = .5*(choose(first,second)+choose(second,first))
            oracle = .5*(second.max(1)+first.max(1))
            w = paircorr(rankdata(first,axis=1),rankdata(second,axis=1))
            wins.append(dict(menu=name,scale=scale,rank=w.mean(),same=shared,
                             own=oracle.mean(),other=value.mean(),uniform=raw.mean()))
    table(work,'teacher_prices',between)
    table(work,'repeat_money',price)
    table(work,'repeat_factors',layers)
    table(work,'repeat_best',wins)
    print('omissions min/max',d.removed.min(),d.removed.max())


if __name__=='__main__':
    reports(Path(sys.argv[1]))
