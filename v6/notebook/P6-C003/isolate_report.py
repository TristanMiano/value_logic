from isolate import SEEDS,SCORERS,METERS,Path,np,ci,sys
from estimates import boot


def read(folder,part,arm):
    rows=[]
    for seed in SEEDS:
        with np.load(Path(folder)/part/f'metric_{arm}{seed}.npz',allow_pickle=False) as f:
            rows.append((f['a'],f['t'],f['k']))
    return [np.stack(s) for s in zip(*rows)]


def report(folder,part):
    for arm in ['pair','panel']:
        x,t,k=read(folder,part,arm)
        print(part,arm,np.round(np.quantile(k,[0,.5,1])))
        for i in range(2):
            mean=x[:,i].mean((0,2))
            tri=t[:,i].mean((0,2))
            print('early' if not i else 'late','ref peer agreement, relative MSE, relative size, trio accuracy')
            for j,s in enumerate(SCORERS):
                z=mean[j]
                print(s,np.round([*z[:3],z[4]/mean[0,3],z[3]/mean[0,3],tri[j,0]],5))
            print('bound coverage',mean[0,5])
        if arm=='pair':
            u=lambda name,idx=2,i=1:x[:,i,SCORERS.index(name),:,idx].mean(0)
            w=lambda name:t[:,1,SCORERS.index(name),:,0].mean(0)
            tests=[u('tangent')-.9,u('tangent',0)-u('native',0)+.02,
                  w('tangent')-w('native')+.02,.2-u('swapped'),u('random')-u('swapped')-.6,
                  u('symonly')-.9,u('native',0)-u('residual',0)-.08,u('tangent')-u('tangent',i=0)]
            for j,y in enumerate(tests):
                print(j+1,ci(y,.05/8,5),boot(y,alpha=.05/8,size=10000).round(5))


if __name__=='__main__':
    report(*sys.argv[1:])
