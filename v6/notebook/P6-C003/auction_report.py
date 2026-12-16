from auction import TRIALS,ARMS,Path,sys,DEPTHS,LATER,HERE,ci,boot,np


def data(folder):
    def collect(arm):
        rows=[]
        for seed in TRIALS:
            with np.load(Path(folder)/arm/f'{seed}.npz') as r:
                rows.append((r['a'],r['t'],r['z']))
        return [np.stack(s) for s in zip(*rows)]
    a,t,z=[np.stack(s) for s in zip(*(collect(arm) for arm in ARMS))]
    for arr in [a,t,z]:
        assert np.array_equal(arr[:,:,0],np.broadcast_to(arr[0,:,0],arr[:,:,0].shape))
    return a,t.mean(5),z


def report(folder):
    a,t,z=data(folder)
    # t indices arm, seed, step, test, axis, length, measure
    def use(arm,d=8,m='read',book=0,step=-1,axis=None):
        v=t[arm,:,step,book,:,DEPTHS.index(d),LATER.index(m)]
        return v.mean(1) if axis is None else v[:,axis]
    p=lambda i,m,j=-1:a[i,:,j,0,HERE.index(m)]
    late=use(3)
    tests=[use(3,4)-use(0,4),late-use(0),late-p(3,'ceiling'),
           use(3,m='swap')-use(0,m='swap'),
           use(1,axis=0)-use(2,axis=0),use(2,axis=1)-use(1,axis=1),
           p(3,'action')-p(0,'action')+.01,
           use(3,book=1)-use(0,book=1),
           p(3,'probe')-p(0,'probe')]
    print('Starting',a[0,:,0,0].mean(0).round(5),t[0,:,0,0].mean((0,1))[:,0].round(4))
    for j,arm in enumerate(ARMS):
        print(arm,'now and previous depth nine')
        print(a[j,:,1:,0].mean(0).round(5),z[j].mean(0).round(4))
        print('primary, by length, then axis at 8')
        print(t[j,:,-1,0].mean((0,1)).round(4))
        print(t[j,:,-1,0,:,4].mean(0).round(4))
        print('time course at 8, three tests',t[j,:,:,:,:,4,0].mean((0,3)).round(4))
    for j,d in enumerate(tests):
        print(j+1,ci(d,.05/9,5),boot(d,alpha=.05/9).round(5),sum(d>0))


if __name__=='__main__':
    report(sys.argv[1])
