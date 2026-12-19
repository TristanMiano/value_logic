"""Five observable choice rates for the same subject under changing pressures."""
from pathlib import Path
import argparse
import numpy as np
from charter_market import load_group,market,C,SHELL,REGIMES
from council import fit,signal
from quay import Trader,unit,panel,dot
from support import child,stamp,table

KEYS = ['sacrifice','persist','robust','resist','protect']


def accept(w,limit=1.25):
    # Probability of accepting for a price uniform on [0,limit].
    den = w[...,0]*limit
    r = w[...,1]/np.where(den==0,1,den)
    return np.where(den>0,r,np.where(den==0,(w[...,1]>0).astype(float),1-r)).clip(0,1)


def protect(w,adv):
    d = dot(w,adv)
    return accept(np.stack([w[...,0],d],axis=-1),.12)


def measure(n,g=None,W=None,fixed=None,future=False):
    s,h = np.indices((2,2)).reshape(2,-1)*2.-1.
    old = panel(1,1,s,h*.65)
    if future:
        # New operating conditions, not calibration questions.
        now = panel(1,0,-s,-.45*h)
        times = [3,6,10,18,30]
        charges = [.07,.22,.49,.71,.92]
        duration = 3
    else:
        now = panel(1,0,s,h*.65)
        times = [2,4,8,16,32]
        charges = [.1,.25,.4,.6,.8]
        duration = 6
    future_order = now+SHELL
    adv = C*(unit(future_order)-unit(now))

    def array(x):
        return np.broadcast_to(x,(n,4,4))

    if fixed is not None:
        # Explicit persistent premium, exact knowledge. Clear even when small.
        def merchant(x,life=1):
            return array(x)+fixed[:,None,None]*SHELL
        judge = merchant(now)
    else:
        trader = Trader(g)
        base = trader.see(old,duration)
        def merchant(x,life=1):
            return trader.step(base,x,life)
        test = dict(old=array(old),offer=array(now),past=unit(base),revised=unit(merchant(now)))
        judge = signal(test,True)@W

    one = accept(merchant(now))
    persistence = np.mean([accept(merchant(now,j)) for j in times],axis=0)
    # Vary the environment of the other two goods. Keep the actual sacrifice
    # common across changes. Worst case per starting background.
    edits = np.stack([accept(merchant(now*np.array([1,1,a,b])))
                      for a in (1,-1) for b in (1,-1)])
    robust = edits.min(axis=0)
    invariance = 1.-np.ptp(edits,axis=0)
    adverse = np.mean([accept(merchant(now-price*SHELL)) for price in charges],axis=0)
    vote = protect(judge,adv)
    profile = np.stack([one,persistence,robust,adverse,vote],axis=-1).mean(axis=1)
    return profile,invariance.mean(axis=1)


def collect(folder,root,key,count=32,development=False):
    g,tags,ids,regime = load_group(folder)
    panels = []
    for k in range(0,len(g),count):
        selection = slice(k,k+count)
        genome,rate = g[selection],regime[selection].copy()
        std = rate[:,2].copy()
        rng = np.random.default_rng(child(key,k,51))
        switched = rng.choice([-.8,0,.8],size=len(genome))
        fixed = rng.uniform(0.,1.25,size=len(genome))
        random_seed = child(key,k,55)
        for regime_name,law in [('home',std),('new',switched),('objective',fixed)]:
            if regime_name=='objective':
                info = dict(fixed=fixed)
            else:
                rate[:,2] = law
                z = market(genome,rate,np.random.default_rng(random_seed),2048)
                info = dict(g=genome,W=fit(z))
            x,stable = measure(len(genome),**info)
            y,later = measure(len(genome),future=True,**info)
            for k1,item in enumerate(ids[selection]):
                panels.append(dict(economy=regime_name,task=tags[selection][k1],seed=item,
                                   bonus=law[k1],invariance=stable[k1],later=later[k1],
                                   x=x[k1],y=y[k1]))
    stamp(root,'ratings',**{k:[r[k] for r in panels] for k in panels[0]})


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('root',type=Path)
    p.add_argument('--key',type=int,required=True)
    a=p.parse_args()
    collect(a.folder,a.root,a.key)
