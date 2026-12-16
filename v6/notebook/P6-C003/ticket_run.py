from ticket_fit import *
from estimates import ci,boot,wilson
from pathlib import Path
import sys

def fit(folder,shard):
    base=Path(folder)
    base.mkdir(parents=True,exist_ok=True)
    for start in SEEDS[::8][shard%2::2]:
        deep=bool(shard//2)
        f=base/f'{int(deep)}-{start}.npy'
        if f.exists():
            continue
        v=train(start,deep)
        assert np.isfinite(v).all()
        assert v.shape==(8,len(MODES),len(CHECKS),len(COLS))
        for a,b in [(0,2),(1,3),(0,5),(1,6)]:
            assert np.allclose(v[:,a,:4],v[:,b,:4],atol=1e-5)
        tmp=f.with_suffix('.tmp.npy')
        np.save(tmp,v)
        tmp.replace(f)
        print(f.name,flush=True)

def files(folder,deep):
    return np.concatenate([np.load(Path(folder)/f'{int(deep)}-{start}.npy') for start in SEEDS[::8]])


def report(folder):
    print(COLS)
    for deep in [0,1]:
        z=files(folder,deep)
        v=z[:,:,-1]
        print('deep',deep)
        for name,x in zip(MODES,v.transpose(1,0,2)):
            print(name,x.mean(0).round(5),'S|U|mix|dead', (x[:,0]>.95).sum(),(x[:,1]>.2375).sum(),
                  ((x[:,0]>.05)&(x[:,1]>.0125)).sum(),(x[:,7]>.499).sum())
        for i in [0,1,2,3,4]:
            print(MODES[i],z[:,i,:,[0,1,2,3]].transpose(2,0,1).mean(2).round(5))
        def say(name,x):
            print(name,ci(x,.0125,5),boot(x,alpha=.0125).round(5),wilson(x>0))
        say('pressure',v[:,1,0]-v[:,0,0])
        say('history',.5*((v[:,1,0]-v[:,2,0])+(v[:,3,0]-v[:,0,0])))
        say('forecast',v[:,4,2]-.5*(v[:,0,2]+v[:,1,2]))
        say('restart',.5*((v[:,2,3]-v[:,5,3])+(v[:,3,3]-v[:,6,3])))
        for i,j in [(0,9),(1,8)]:
            print('specificity',i,ci(v[:,i,j]-v[:,1-i,j],.05,5))
        for i,j in [(2,5),(3,6)]:
            print('relearn',i,ci(v[:,i,3]-v[:,j,3],.05,5))
        print('init to S')
        for i in [0,1]:
            for mask in [z[:,i,0,0]>.95,z[:,i,0,0]<=.95]:
                print(i,mask.sum(),v[mask,i,0].mean().round(5))

if __name__=='__main__':
    if len(sys.argv)>2:
        fit(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
