from stall import ARMS,TICKS,RUNS,Path,sys,np,ci,boot,wilson


def collected(folder):
    def fetch(arm):
        rows=[]
        for seed in RUNS:
            with np.load(Path(folder)/'stall'/arm/f'{seed}.npz',allow_pickle=False) as f:
                rows.append((f['d'],f['f'].mean(0)))
        return [np.stack(items) for items in zip(*rows)]
    return [np.stack(items) for items in zip(*(fetch(arm) for arm in ARMS))]


def report(folder):
    paths,x=collected(folder)
    when=[]
    for j,arm in enumerate(ARMS):
        path=paths[j]
        hit=path[:,:,0]>=.3
        run=hit[:,:-1]&hit[:,1:]
        times=np.where(run.any(1),np.array(TICKS)[run.argmax(1)],2400)
        when.append(times)
        print(arm,'crosses',sum(run.any(1)),'time',np.round(np.quantile(times,[0,.5,1]),2),times.mean(),
              'final',wilson(x[j,:,0]>=.3))
        print('amount, edge, mse, regret, base',x[j].mean(0).round(5),
              'cycle at 120,400~420,600,1200,1800,2400',
              path[:,[TICKS.index(k) for k in (120,420,600,1200,1800,2400)],0].mean(0).round(4))
        print('first gradient gap, first weight gap, final weight gap',
              '%.3g %.3g %.3g'%(path[:,1,6].mean(),path[:,1,5].mean(),path[:,-1,5].mean()))
    t=np.array(when)
    s=x[:,:,0]
    r=x[:,:,3]
    pairs=[s[k]-.30 for k in (3,4,5,7)]
    pairs+=[t[1]-t[3],t[1]-t[4],t[2]-t[1],r[0]-r[3]-.02]
    for j,y in enumerate(pairs):
        print(j+1,ci(y,.05/8,4),boot(y,alpha=.05/8).round(4))
    return paths,x,t


if __name__=='__main__':
    report(sys.argv[1])
