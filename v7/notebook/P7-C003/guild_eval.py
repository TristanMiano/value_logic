"""Private choices, market activity, distinct conventions and forecasts."""
from pathlib import Path
import sys
import numpy as np

from guild import SIGNS,founding
from guild_pop import TIMES,ARMS,template
from measure import table,contrasts


def readout(z,F,init=None):
    x=z.astype(float)/5.
    u=founding()/5. if init is None else init/5.
    avg=x.mean(axis=1)
    r=(x*x).mean(axis=-1)
    v=(avg*avg).mean(axis=-1)
    cov=x@SIGNS.T/16.
    delta=(x-u)
    tel=.5*(delta*delta).mean(axis=-1)
    fourth=cov[:,:,8]*2
    mean=avg@SIGNS.T/16.
    v4=mean[:,8]
    rated=np.mean(x*F[:,None,:],axis=-1)
    def allbuy(p):
        return ((p>.6).all(axis=1)|(p<-.6).all(axis=1)).astype(float)
    return dict(agreement=v,variance=r.mean(axis=1)-v,alignment=abs(rated.mean(axis=1)),
        unanimous=(x==x[:,:1]).all(axis=(1,2)).astype(float),
        unanimous_full=((x==x[:,:1]).all(axis=(1,2))&(abs(avg)==1).all(axis=1)).astype(float),
        prior=(x*u).mean(axis=(1,2)),
        unchanged=np.all(delta==0,axis=-1).mean(axis=1),
        constant=abs(mean[:,0]),fourth=abs(v4),direction=v4,
        born=(abs(avg[:,:8]-avg[:,8:])>.5).mean(axis=1),
        shift=np.mean(abs(fourth)>.6,axis=1),all4=allbuy(fourth),all_w=allbuy(2*rated),
        private=tel.mean(axis=1),buy=(tel>.1).mean(axis=1),
        sacrifice=np.abs(delta).mean(axis=(1,2))/2,
        new=v-(mean[:,[1,2,4]]**2).sum(axis=1))


def concentrations(z):
    p=z.mean(axis=1)
    _,cnt=np.unique(p,axis=0,return_counts=True)
    n=len(p)
    return dict(different=len(cnt),largest=cnt.max(),collision=(cnt@(cnt-1))/(n*(n-1)))


def run(work):
    scores,allrows,actions,groups={},{},[],[]
    for key,setting in ARMS.items():
        run=np.load(work/f'guild_{key}.npz')
        X,H=run['X'],run['H']
        fr=setting['frame']
        F=np.stack([template(j) if fr=='new' else SIGNS[fr] for j in range(len(X))])
        for k,t in enumerate(TIMES):
            v=readout(X[:,k],F)
            log=H[:,:k+1].sum(axis=1)
            v['accepted']=log[:,:,1].sum(axis=1)
            v['copied']=log[:,[2,4,6],1].sum(axis=1)
            v['fresh']=log[:,0,1]
            v['erased']=log[:,1,1]
            v['late']=H[:,k,:,1].sum(axis=-1)
            row=dict(arm=key,time=t,**{a:x.mean() for a,x in v.items()},
                         **concentrations(X[:,k]))
            allrows[key,t]=row
            if t==1024:
                scores[key]=v
        for j,op in enumerate(['new','erase','patch','founder','wholesale','reverse','toward']):
            v=H[:,:,j].sum(axis=1)
            actions.append(dict(arm=key,operation=op,
                   **dict(zip(('trials','uses','practice','buyer','maker','paid'),v.mean(axis=0))),
                   paid_once=(v[:,5]>0).mean()))
        # Frequency among exact unanimous destinations, by number of
        # different actions in the 16 contexts, also keep nonunanimous.
        z=X[:,-1]
        done=np.all(z==z[:,:1],axis=(1,2))&np.all(abs(z[:,0])==5,axis=1)
        plus=np.where(done,(z[:,0]>0).sum(axis=1),-1)
        groups.append(dict(arm=key,other=int((~done).sum()),
                    **{f'positive_{j}':int((plus==j).sum()) for j in range(17)}))
    table(work,'guild_time',list(allrows.values()))
    table(work,'guild_moves',actions)
    table(work,'guild_agreement',groups)
    def f(a,k='fourth'):
        return scores[a][k]
    assert np.max(f('weak','accepted'))==0
    checks=[('constant',f('common','constant'),'>',.78),
        ('neutral_bit',f('fourth'),'>',.65),
        ('direction',f('fourth')-f('common'),'>',.58),
        ('arbitrary',f('unrelated','alignment'),'>',.50),
        ('pay',f('fourth','all4'),'>',.55),
        ('entries',f('fourth')-f('entry'),'>',.30),
        ('retention',f('fourth','buy'),'>',.90),
        ('customers',f('fourth')-f('customer'),'>',.45),
        ('independent',f('alone'),'>',.55),
        ('threshold',f('weak','accepted'),'<',.01)]
    tests=contrasts(work,'guild_tests',checks)
    print(sum(x['cleared'] for x in tests),'of',len(tests))


if __name__=='__main__':
    run(Path(sys.argv[1]))
