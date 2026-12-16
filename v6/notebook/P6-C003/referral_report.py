from referral import ARMS,SEEDS,TESTS,np,Path,ci,boot,sys,LENGTHS,EXTRA,SCORES


def results(folder):
    arrays={}
    closeness={}
    for mode in ARMS:
        rows=[]
        over=[]
        for seed in SEEDS:
            with np.load(Path(folder)/'referral'/f'{mode}.{seed}.npz',allow_pickle=False) as a:
                rows.append(a['a'])
                over.append(float(a['d']))
        arrays[mode]=np.stack(rows)
        closeness[mode]=np.array(over)
    return arrays,closeness


def report(folder):
    d,c=results(folder)
    print(TESTS,LENGTHS,EXTRA,SCORES)
    for k,x in d.items():
        print(k,round(c[k].mean(),5))
        print('ordinary 32 and 64, shuffled, against, favor, balance',x.mean(0)[:,4:,:].round(5))
        print('ranges on adverse',np.quantile(x[:,:,7,0],[0,.5,1],axis=0).round(4))
    n,a,g,i,b,t,u,s,q=[d[k] for k in ARMS]
    def adverse(v):
        return v[:,0,7,0]
    tests=[adverse(a)-adverse(g),adverse(a)-adverse(n),adverse(i)-adverse(n),
           adverse(t)-adverse(b),adverse(t)-adverse(u),adverse(t)-.5,
           t[:,0,6,0]-n[:,0,6,0],t[:,0,4,0]-n[:,0,4,0],
           t[:,2,7,0]-n[:,2,7,0],
           adverse(s)-adverse(t),adverse(q)-.75,
           q[:,1,7,0]-.99,t[:,0,7,0]-t[:,0,8,0],
           t[:,0,4,1]-n[:,0,4,1],n[:,0,9,5]-t[:,0,9,5]]
    for j,y in enumerate(tests):
        print(j+1,ci(y,.05/len(tests),5),boot(y,alpha=.05/len(tests)).round(5))


if __name__=='__main__':
    report(sys.argv[1])
