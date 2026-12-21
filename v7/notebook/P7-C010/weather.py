"""P7-C010. Train pilots when an independently forecast condition matters too."""
import sys
from pathlib import Path
import numpy as np
from base import random
from pilot import panel,torch,LEVELS,BATCH,WARM,SIZE,T,C,SIGNS,train
from mlp import init,ten,pack,run,DEVICE
from buyer import features,draws,inspector,revise,both_results,TYPES


def make(key,stop):
    g=random(int(key),31)
    shape=(stop+WARM,BATCH)
    def event(p):
        return np.where(g.random(shape,dtype='f')<p,1,-1).astype('b')
    d=event(.5)
    x=np.where(event(T)>0,d,event(.5))
    weather=(event(.5)+event(.5))//2
    competence=np.full((len(x),1),C,dtype='f')
    competence[:WARM]=0.
    y=event(.5+.5*(competence*x+.25*weather))
    ids=g.integers(SIZE,size=shape,dtype=np.int32)
    ids^=(SIGNS[ids,0]!=d).astype('i')^((SIGNS[ids,4]!=x).astype('i')<<4)
    assert np.array_equal(SIGNS[ids,0],d) and np.array_equal(SIGNS[ids,4],x)
    return ids+(weather.astype('i')+1)*SIZE,y


def grow(keys,width,ages=(1024,),save=None):
    params=pack([init(random(int(k),32,width),(9,width,width,1)) for k in keys])
    ids,y=map(np.stack,zip(*(make(int(k),max(ages)) for k in keys)))
    ids=torch.as_tensor(ids.transpose(1,0,2).copy(),device=DEVICE)
    y=ten(y.transpose(1,0,2).copy()).unsqueeze(-1)
    xx=ten(np.vstack([panel(w) for w in LEVELS]))
    def batch(i,x,y):
        return x[ids[i-1]],y[i-1]
    def snapshot(ps):
        return [p.detach().clone() for p in ps]
    ans=run(params,xx,y,[WARM+i for i in ages],batch,snapshot)
    if save is not None:
        for age,ps in zip(ages,ans):
            np.savez(save(age),*(p.cpu().numpy() for p in ps),keys=keys)
    return ans


def pilot():
    keys=np.arange(2500,2532)
    for w in (8,32,64,128):
        params=grow(keys,w)[0]
        f=features(params,keys,weather=True,full=True)
        for mode in ('raw','whiten'):
            info=inspector(f,mode,draws(keys))
            v,b,k,c,u,g,r=info
            print(w,mode,v.mean(0).round(3),np.bincount(c,minlength=3),
                  u.mean(0).round(3),np.mean(k,0)[[0,0,1],[0,1,1]].round(3),flush=True)
            for method in ('none','voluntary','both'):
                y=revise(f,info,TYPES[0],method)
                o=both_results(y)
                print(method, [round(float(o[x].mean()),4) for x in
                    ('price','standing','keep','strong','react','monotone')],flush=True)


if __name__=='__main__':
    pilot()
