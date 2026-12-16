from clients import MODES,SEEDS,TICKS,np,Path,sys,ci,wilson,boot


def collect(folder):
    def fetch(m):
        a=[]
        for seed in SEEDS:
            with np.load(Path(folder)/'clients'/m/f'{seed}.npz',allow_pickle=False) as f:
                a.append((f['d'],f['f'].mean(0)))
        return [np.stack(items) for items in zip(*a)]
    return [np.stack(items) for items in zip(*(fetch(m) for m in MODES))]


def timing(d):
    ok=d[:,:,:,0]>=.3
    run=ok[:,:,:-1]&ok[:,:,1:]
    return np.where(run.any(2),np.array(TICKS)[run.argmax(2)],2400)


def report(folder):
    d,x=collect(folder)
    when=timing(d)
    summary=x.mean(1)
    for i,m in enumerate(MODES):
        print(m,'final',summary[i].round(4),wilson(x[i,:,0]>=.3),
              'cross avg/median',when[i].mean(),np.median(when[i]))
        print('prior',d[i,:,0,5:].mean(0).round(5),'final first three',d[i,:,-1,5:8].mean(0).round(4))
        print('cycle',d[i].mean(0)[[TICKS.index(k) for k in [0,120,420,600,1200,1800,2400]],0].round(4))
    tests=[x[2,:,0]-.30,x[2,:,0]-x[1,:,0],when[1]-when[2],
           x[2,:,0]-x[4,:,0],x[2,:,0]-x[6,:,0],x[5,:,0]-.30,
           x[3,:,0]-x[2,:,0],x[1,:,3]-x[2,:,3]-.02]
    for j,p in enumerate(tests):
        print(j+1,ci(p,.05/8,5),boot(p,alpha=.05/8).round(5))


if __name__=='__main__':
    report(sys.argv[1])
