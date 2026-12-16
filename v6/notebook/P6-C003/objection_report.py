from objection import np,Path,sys,ARMS,TRIALS,TIME,ci,boot


def report(folder):
    def get(arm):
        rows=[]
        for seed in TRIALS:
            with np.load(Path(folder)/arm/f'{seed}.npz') as r:
                rows.append((r['a'],r['t']))
        return [np.stack(s) for s in zip(*rows)]
    a,t=[np.stack(s) for s in zip(*(get(arm) for arm in ARMS))]
    for x in (a,t):
        assert np.array_equal(x[:,:,0],np.broadcast_to(x[0,:,0],x[:,:,0].shape))
    print('First',a[0,:,0].mean(0).round(5))
    print(t[0,:,0,:,:,:,0].mean(0).round(4))
    for i,arm in enumerate(ARMS):
        print(arm)
        print(a[i,:,1:].mean(0).round(5))
        print(t[i,:,1:,:,:, :,0].mean((0,4)).round(4))
        print('final each axis, segment, allowing 8 or 4, all prices after 8')
        print(t[i,:,-1].mean((0,3)).round(4))
    future=t[:,:,-1,:,:,:,0].mean(4)
    test=[a[i,:,-1,j]-a[i,:,0,j] for i in (0,1) for j in (0,2)]
    test[1]=-test[1]
    test[3]=-test[3]
    test.extend([future[4,:,:,1].mean(1)-future[0,:,:,1].mean(1),
                 future[2,:,0,3]-future[3,:,0,3],
                 future[3,:,1,3]-future[2,:,1,3],
                 a[4,:,-1,0]-a[0,:,-1,0]+.005,
                 future[4,:,:,0].mean(1)-a[4,:,-1,2]])
    for i,x in enumerate(test):
        print(i+1,ci(x,.05/9,5),boot(x,alpha=.05/9).round(5),sum(x>0))


if __name__=='__main__':
    report(sys.argv[1])

def allowance(folder):
    # Future card and adverse signals could tell the decoder the true signs.
    # On the ideal saturated cells this is redundant. Give it both signs
    # unconditionally and credit all gains that ANY saturated error could buy.
    for arm in ARMS:
        rows=[]
        for seed in TRIALS:
            with np.load(Path(folder)/arm/f'{seed}.npz') as r:
                sat=r['a'][-1,4]
                budget=min(1,5/6+13/18*(1-sat))
                actual=r['t'][-1,:,0,:,0].mean()
                rows.append([sat,budget,actual,actual-budget])
        a=np.asarray(rows)
        print(arm,a.mean(0).round(5),ci(a[:,3],digits=5))

def detail(folder):
    def get(arm):
        rows=[]
        for seed in TRIALS:
            with np.load(Path(folder)/arm/f'{seed}.npz') as r:
                series=r['t'].mean((1,3))
                rows.append(np.concatenate((series[:,:3,0],series[:,:1,2],r['a']),1))
        return np.asarray(rows)
    items=[get(arm) for arm in ARMS]
    print('all finite dominant strict, stage')
    print('start',items[0][:,0].mean(0).round(5))
    for arm,x in zip(ARMS,items):
        print(arm,x[:,-1].mean(0).round(5))
        print([ci(y,digits=4) for y in (x[:,-1,:4]-x[:,0,:4]).T])
    print('both vs head', [ci(y,digits=4) for y in (items[-1][:,-1,:4]-items[1][:,-1,:4]).T])
