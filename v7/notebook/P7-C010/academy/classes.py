"""Teach all eight, or let the institution supply several questions."""
from cover import *


def scores(out,g,b,keys):
    rows=[]
    stability=[]
    hist=[]
    for i in range(0,len(keys),4):
        cluster={}
        for size in (2,4,8):
            end=i+size//2
            gram=g[i:end].reshape(-1,2,2)
            bids=b[i:end].reshape(-1,2)
            z=conditions(gram,bids)
            cluster[size]=z
            if i<128:
                a,d,h=features(gram,bids,1024)
                for name,mode,r in [('each','each',0.),('v_0.1','none',.1)]:
                    extra=solve(a,d,h,mode,r)
                    stability.append(dict(first=keys[i],size=size,rule=name,
                       low=z[name]['best'],high=extra['best'],
                       changed=int(extra['viable']!=z[name]['viable']),residual=extra['err']))
        p=cluster[2]['each']
        coverage=[p['best']]
        for j in range(i+1,i+4):
            a,d,h=features(g[j],b[j],256)
            private=solve(a,d,h)
            coverage.append(private['best'])
        cluster[0]={'split':dict(best=min(coverage))}
        rows.append(cluster)
        if i%64==0:
            print(i,flush=True)
    summary=[]
    def values(size,name,key):
        return np.array([d[size][name][key] for d in rows])
    for size in (2,4,8):
        for name in rows[0][size]:
            item={k:np.mean(values(size,name,k)) for k in rows[0][size][name]}
            item['err']=np.max(values(size,name,'err'))
            summary.append(dict(size=size,objective=name,**item))
    table(out,'classroom',summary)
    table(out,'larger_grid',stability)
    def ok(size,mode,check=''):
        yes=values(size,mode,'viable')
        if check=='no_blank':
            yes=yes&(values(size,mode,'no')<1.e-7)
        if check=='safe':
            yes=yes&values(size,mode,'safe')
        return yes
    tests=[
        ('sign',ok(2,'same','no_blank'),'>',.85,True),
        ('material',ok(2,'all04','no_blank'),'>',.40,True),
        ('interest',ok(2,'v_0.1','safe'),'>',.75,True),
        ('neutral',ok(2,'none','safe'),'<',.10,True),
        ('four',ok(4,'each'),'<',.25,True),
        ('eight',ok(8,'each'),'<',.05,True),
        ('split',values(0,'split','best')>FEE,'>',.80,True),
        ('group',ok(8,'group'),'>',.85,True),
        ('drift',values(8,'group','drift'),'>',.010),
        ('relax',ok(8,'loose'),'>',.65,True),
        ('guarantee',values(8,'v_0.1','best'),'>',.0025),
        ('alternative',values(8,'v_0.1','best')-values(8,'group','insured'),'>',.0004)]
    grade(out,'pledge',tests,keys[::4])
    for i,k in enumerate(keys):
        for j in range(2):
            hist.append(dict(key=k,side=j,xx=g[i,j,0,0],xy=g[i,j,0,1],yy=g[i,j,1,1],
                               x=b[i,j,0],y=b[i,j,1]))
    table(out,'rooms',hist)


if __name__=='__main__':
    dest=Path(sys.argv[1])
    idx=np.arange(88500,89268)
    if 'score' in sys.argv:
        data=np.load(dest/'banks/v_64_0.npz')
        assert np.array_equal(idx,data['keys'])
        G,bids=data['G'],data['b']
    else:
        G,bids=train(dest,idx)
    scores(dest,G,bids,idx)
