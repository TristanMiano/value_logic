from delivery import SEEDS,ARMS,np,Path,DEPTHS,TESTS,ci,boot,sys


def rows(folder):
    a,b={},{}
    for k in ARMS:
        seq=[]
        for j in SEEDS:
            with np.load(Path(folder)/'orders'/f'{k}.{j}.npz',allow_pickle=False) as f:
                seq.append((f['ordinary'],f['stress']))
        a[k],b[k]=[np.stack(r) for r in zip(*seq)]
    return a,b


def report(folder):
    o,d=rows(folder)
    for k in ARMS:
        y=d[k]
        print(k,'ordinary 32',o[k].mean(0)[2].round(5))
        print('both by length for 1 and 3, balance error',DEPTHS)
        print(np.c_[y.mean(0)[:,:2,0,1,6],y.mean(0)[:,2,0,1,3]].round(4))
        print('at 32 shuffle, majority first, last',TESTS)
        print(y.mean(0)[2,0].round(5))
        print('range of both',np.quantile(y[:,2,0,0,1,6],[0,.5,1]).round(3))
    a,b,c,e,f,g,h,s=[d[k] for k in ARMS]
    def both(t,n=2,m=0,q=0):
        return t[:,n,m,q,1,6]
    def normal(k):
        return o[k][:,2,0]
    tests=[both(b)-both(a),both(c)-both(b),both(e)-both(a),
           both(f)-both(e),both(g)-both(f),both(g)-both(c),both(g)-.75,
           both(g,4)-.5,both(g,q=2)-both(e,q=2),both(g,q=1)-both(g),
           both(g,m=1)-both(g),both(h)-both(g),both(g)-both(s),
           normal('agree')-normal('long'),g[:,2,0,0,0,0]-e[:,2,0,0,0,0],
           e[:,2,0,0,1,5]-g[:,2,0,0,1,5]]
    for n,w in enumerate(tests):
        print(n+1,ci(w,.05/len(tests),5),boot(w,alpha=.05/len(tests)).round(5))


if __name__=='__main__':
    report(sys.argv[1])
