"""Value of optional use and fixed estimator assignments. Same data as share.py."""
from share import *


def branch(src):
    def positive(v):return np.maximum(v,0.)
    for m in range(2,SIZE2,2):
        keys,v,z,w=source(src,m)
        _,u,y,r=source(src,m+1)
        rng=np.random.default_rng(6110191+m)
        first=half(w[:,0])
        vu,zu,wu=[signs(t,'opposite') for t in (u,y,r)]
        second=half(wu[:,0])
        assert np.all(first+second==1)
        for n in RECORDS:
            c,d=[sample(n//32,rng,len(v)) for j in range(2)]
            a=test(v,z,w,first,second,c,d,n)
            b=test(vu,zu,wu,second,first,d,c,n)
            def extras(h,g):
                q=h+g>2e-5
                return dict(private=(h>1e-5)&(g>1e-5),trade=q,sacrifices=q&(np.minimum(h,g)<0.),
                 free=positive(h)+positive(g)>2e-5,net=(h+g)*.5)
            for method in ['keep','change','table','linear']:
                yield pd.DataFrame(dict(batch=(keys-START)//SIZE2,n=n,method=method,
                           **extras(a['alone']-a[method],b['alone']-b[method])))


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    d=pd.concat(branch(src))
    b=d.groupby(['n','method','batch']).mean()
    h=b.groupby(level=[0,1]).mean()
    expect=pd.read_csv(src/'purchases.csv').query('kind=="opposite"').set_index('n')
    assert np.max(abs(h.xs('keep',level=1).trade-expect.worth_trade))<1e-9
    h.to_csv(out/'choice.csv',float_format='%.12g',lineterminator='\n')
    print(h.round(8).to_string())
