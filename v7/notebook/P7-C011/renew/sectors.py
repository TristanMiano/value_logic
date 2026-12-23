"""Economic value of audits when correct marginal probabilities leave the coupling unknown."""
from exchange import *


def common():
    # One uniform number per plan, used at all five thresholds.
    grid=np.unique(np.r_[0.,PROBS,1.])
    p=np.zeros((32,32))
    for lo,hi in zip(grid,grid[1:]):
        mask=np.sum(((lo+hi)/2<PROBS)*np.array([1,2,4,8,16]))
        p[np.arange(32),np.arange(32)^mask]+=hi-lo
    assert np.allclose(p.sum(axis=0),1.)
    q=prob(PROBS)
    assert np.allclose(p@BINS,q@BINS)
    for home in [0.,1.]:
        # Replacing entire classes can even leave the marginal plan law unchanged
        assert np.allclose(np.where(BINS[:,[0]]==home,p,q).sum(axis=0),1.)
    return p


def worth(s,cells,buy,need):
    # s = score under common uniforms minus score under independent errors
    # for each report. Each cell has its own fair hidden bit.
    tab=np.unique(cells)
    total=np.zeros(len(s))
    for i in tab:
        mask=cells==i
        hit=(buy[:,mask].sum(1)>0)
        new=hit&(need[:,mask].sum(1)==0)
        d=s*mask
        total+=new*np.var(d,axis=1)/(8*F)
    return total


def compute(src):
    p=common()-prob(PROBS)
    cells=dict(one=np.zeros(32),M=BINS[:,0],G=BINS[:,2],MG=BINS[:,0]+BINS[:,2]*2,full=np.arange(32))
    for k in range(2,SIZE2,2):
        keys,v,z,w=source(src,k)
        _,u,y,r=source(src,k+1)
        a=half(w[:,0])
        assert np.all(a==BINS[:,0])
        for who in ('same','other','opposite'):
            b=half(signs(r,who)[:,0])
            dv=v[:,0]@p.T
            du=signs(u,who)[:,0]@p.T
            for group,s in cells.items():
                V=worth(dv,s,b,a)
                U=worth(du,s,a,b)
                yield pd.DataFrame(dict(batch=(keys-START)//SIZE2,kind=who,group=group,
                                  buyer=V,seller=U,mean=(V+U)/2,positive=(V>1e-12)&(U>1e-12),
                                  half=(V>5e-7)&(U>5e-7),ten=(V>1e-5)&(U>1e-5)))


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    x=pd.concat(compute(src))
    d=x.groupby(['kind','group','batch']).mean()
    y=d.groupby(level=[0,1]).mean()
    print(y.to_string())
    y.to_csv(out/'sectors.csv',lineterminator='\n',float_format='%.12g')
    d.to_csv(out/'sectors_raw.csv',lineterminator='\n',float_format='%.12g')
