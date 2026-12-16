from appeal import np,ci,boot,sys,ALLOW,KEYS,COLS


def get(x,n,r,col='joint'):
    return x[:,ALLOW.index(r),KEYS.index(n),COLS.index(col)]


def report(path):
    with np.load(path) as a:
        data={k:v for k,v in a.items()}
    y=data['own']
    t=lambda n,c='joint',r=8:get(y,n,r,c)
    pairs=[t('far',r=4)-t('base',r=4), t('far',r=4)-t('think',r=4),
           t('blend')-t('far'), t('blend')-t('wide'), t('blend')-t('think'),
           t('blend')-t('far','alias'), t('blend','actions')-t('base','actions'),
           t('blend','actions')-t('never','actions')+.01]
    for j,pair in enumerate(pairs):
        print(j+1,ci(pair,.05/8,4),boot(pair,alpha=.05/8).round(4))
    for arm,x in data.items():
        print(arm)
        for r in ALLOW:
            for col in ('joint','actions'):
                print(r,col,np.round(x[:,ALLOW.index(r),:,COLS.index(col)].mean(0),4),
                      get(x,'far',r,'alias').mean().round(4))


if __name__=='__main__':
    report(sys.argv[1])
