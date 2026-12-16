from evidence_turn import np,Path,ARMS,MEANS,SIZES,LAGS,SEEDS,RANKS,ci,boot,sys


def load_all(folder):
    data={}
    for name in ARMS:
        rows=[]
        for seed in SEEDS:
            with np.load(Path(folder)/'turn'/name/f'{seed}.npz',allow_pickle=False) as a:
                rows.append([a[k] for k in ['s','q','u']])
        data[name]=[np.stack(v) for v in zip(*rows)]
    return data


def report(folder):
    data=load_all(folder)
    for name,(s,q,u) in data.items():
        print(name,'mean, sign, share >.30, mae, min (averaged over starts)')
        print(s.mean(0).round(6))
        print('global minima',s[:,4].min(0).round(6))
        for meth,row in zip(RANKS,q.mean(0)):
            print(meth,*row.round(6))
        print('worst hit',q[:,:,0].min(0).round(5))
    s,q,u=data['dual']
    for i,m in enumerate(MEANS):
        for j,meth in enumerate(LAGS):
            x=u[:,i,j].mean(0)
            capture=1-np.divide(x[:,3],x[:,4],out=np.full(len(x),np.nan),where=x[:,4]>0)
            ratios=np.column_stack([x[:,1]/x[:,0],capture])
            print('pooled',m,meth,x[:,1].sum()/x[:,0].sum(),1-x[:,3].sum()/x[:,4].sum(),x[:,2].mean())
            print(m,meth,'available, earned, posteriorMAE, regret, net available, capture x 2',SIZES)
            print(np.c_[x,ratios].round(7))
    def gained(z):
        return 1-z[:,:,3].sum(1)/z[:,:,4].sum(1)
    tests=[q[:,1,0]-.99,q[:,3,0]-q[:,1,0],q[:,4,0]-.99,
           q[:,6,0]-.99,q[:,8,0]-.99,q[:,7,1]-q[:,8,1],q[:,5,1]-q[:,6,1],
           s[:,2,3]-s[:,2,1],s[:,2,3]-data['facts'][0][:,2,3]]
    for i in range(2):
        z=u[:,i]
        tests.extend([gained(z[:,1])-.95,
                      z[:,0,:,2].mean(1)-z[:,1,:,2].mean(1),
                      gained(z[:,3])-gained(z[:,0])])
    for n,y in enumerate(tests):
        print(n+1,ci(y,.05/len(tests),5),boot(y,alpha=.05/len(tests)).round(5))


if __name__=='__main__':
    report(sys.argv[1])
