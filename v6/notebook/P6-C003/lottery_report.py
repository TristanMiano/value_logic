from lottery import np,ci,boot,ARMS,SEEDS,Path,sys


def report(folder):
    data=[]
    for name in ARMS:
        rows=[]
        for seed in SEEDS:
            with np.load(Path(folder)/'lottery'/name/f'{seed}.npz',allow_pickle=False) as a:
                rows.append(a['s'].mean(0))
        z=np.stack(rows)
        data.append(z)
        print(name,'hit, mae, bias, regret, available, peer-regret, coupled, half, quarter')
        print(z.mean(0).round(6))
        print('hit range',np.quantile(z[:,:,0],[0,1],axis=0).round(4))
    d,s,f,l=data[:4]
    tests=[d[:,1,0]-.9,d[:,1,0]-d[:,0,0],d[:,1,0]-s[:,1,0],
           d[:,1,1]-d[:,2,1],d[:,2,6]-.95,
           d[:,1,7]-.1,d[:,1,8]-.025,
           d[:,1,0]-f[:,1,0],d[:,1,0]-l[:,1,0]]
    for j,p in enumerate(tests):
        print(j+1,ci(p,.05/9,5),boot(p,alpha=.05/9).round(5))


if __name__=='__main__':
    report(sys.argv[1])
