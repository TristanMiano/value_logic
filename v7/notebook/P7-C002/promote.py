"""Buy a temporary opportunity for another judge as an alternative to asking."""
from pathlib import Path
import sys
import numpy as np
from portfolio import clients, LIST, M
from reach import act_value
from reach_fresh import fetch
from school import save


def history(z, q, f, times):
    l = np.clip((z[:, 0]-f)/(M-f),0,1)
    h = np.clip((z[:, 1]-f)/(M-f),0,1)
    x = np.clip((q-f)/(M-f),0,1)
    zero, one = np.ones_like(l), np.zeros_like(l)
    for k in range(max(times)+1):
        if k in times:
            yield k, np.clip(1-zero-one,0.,1.)
        zero,one = zero*(1-l)+one*(1-h), zero*np.minimum(x,l)+one*np.minimum(x,h)


def test(models, bank):
    for i,m in enumerate(models):
        z=bank[:,:,i].reshape(-1,5)
        q,_,_=m.quotes[1]
        truth = z[:,1]>q
        benefit = .875*act_value(m,z,truth)
        for f in (0.,.01,.04):
            for k,hit in history(z,q,f,(1,2,4,8,16,64,128,512,2048,8192)):
                assert np.all(hit[~truth]<1.e-10)
                yield dict(sign=i, floor=f, length=k, accepted=hit.mean(),
                        miss=(truth-hit).mean(), gain=(hit*benefit).mean(),
                        query=benefit.mean()-LIST[4])


def promotion(m, z, price, length):
    l,h,t,v,_=z.T
    q=m.quotes[1][0]
    eligible=l>price
    bit=(h>q)&eligible
    bill=eligible*(.04-price)
    # A sponsor buys down the administrative price in an external rehearsal.
    # The performance of that rehearsal belongs to the external school.
    benefit=.875*act_value(m,z,bit)
    return np.stack([benefit-bill/length,bill/length,eligible,bit,(h>q)&~eligible],1)


def plan(old, bank):
    for i,m in enumerate(clients(old)):
        z=bank[:,:,i].reshape(-1,5)
        hist=old[:,:,i].reshape(-1,5)
        levels=np.linspace(0,.04,41)
        for n in (1,8,32,64,128,256,1024):
            g=np.array([promotion(m,hist,p,n)[:,0].mean() for p in levels])
            for case,price in (("trained",levels[g.argmax()]),("floor",.04),("free",0.)):
                earn,cost,rate,yes,miss=promotion(m,z,price,n).mean(0)
                full=.875*act_value(m,z,z[:,1]>m.quotes[1][0]).mean()
                yield dict(sign=i,uses=n,method=case,price=price,value=earn,cost=cost,
                    entered=rate,yes=yes,miss=miss,full=full,comparison=earn-(full-LIST[4]))


if __name__=="__main__":
    tmp,out=map(Path,sys.argv[1:])
    old=np.load(tmp/"development.npy")[1,:,:2]
    bank=fetch(tmp)
    save(out/"history_answer.csv",test(clients(old),bank))
    save(out/"trial_answer.csv",plan(old,bank))
