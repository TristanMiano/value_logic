from successor import np,Path,sys,SEEDS,CASES,ADAPT,LENGTHS,TICKS,EXTRA,SCORES
from estimates import ci,boot


def rows(folder):
    track={k:[] for k in CASES+['path.'+s for s in ADAPT]}
    for seed in SEEDS:
        with np.load(Path(folder)/'successor'/f'{seed}.npz',allow_pickle=False) as a:
            for k in track:
                track[k].append(a[k])
    return {k:np.stack(v) for k,v in track.items()}


def report(folder):
    d=rows(folder)
    print(LENGTHS,EXTRA,SCORES,TICKS)
    for name in CASES:
        a=d[name]
        print(name,'')
        print(a.mean(0).round(5))
        print('n=16 min,max',np.quantile(a[:,3],[0,1],axis=0).round(4))
        if name in ADAPT:
            print('path at 16',d['path.'+name][:,:,3].mean(0).round(5))
    x,r,w,j,h,p=[d[t] for t in ['old','reflect','change','joint','direct','product']]
    a,b=[d['path.'+t] for t in ['change','direct']]
    tests=[x[:,3,0]-.95,x[:,3,1]-.90,x[:,3,2]-.06,x[:,6,0]-.75,
           x[:,6,0]-x[:,7,0],r[:,3,0]-x[:,3,0],d['same'][:,3,0]-.15,
           w[:,3,0]-.90,w[:,3,1]-.80,w[:,3,3]-.90,
           a[:,1,3,0]-b[:,1,3,0],w[:,3,0]-h[:,3,0],w[:,3,0]-j[:,3,0],
           w[:,3,0]-p[:,3,0],w[:,3,0]-d['scalar'][:,3,0],
           r[:,7,0]-w[:,7,0],w[:,3,0]-w[:,6,0]]
    for n,t in enumerate(tests):
        print(n+1,ci(t,.05/len(tests),5),boot(t,alpha=.05/len(tests)).round(5))


if __name__=='__main__':
    report(sys.argv[1])
