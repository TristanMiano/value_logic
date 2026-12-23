"""Which powers did the narrower constitution actually remove? Hold broad ballot fixed."""
from votes import *


def trial(src):
    d=np.load(src/'families.npz')
    keys=d['keys']
    a,b,_=d['g'].astype(float)
    v,z,m=levels(a,roles()['clear'],b,roles()['duty'],prob(PROBS))
    w=1.35*z
    data=[]
    broad={}
    for n in [2,12]:
        broad[n]=game(v,z,w,32,n)['private']
    cuts=np.arange(4,32,4)
    # Keep exact cardinality and the same broad menu. Vary individual shares and shift the entire internal grid.
    def go(stamp,B):
        q=np.asarray(B)/32.
        delta={}
        for n in [2,12]:
            c=game(v,z,w,len(q)-1,n,ballot=q)
            diff=c['private']-broad[n]
            delta[n]=diff
            data.append(dict(name=stamp,jobs=n,rate=(diff>1e-5).mean(),mean=diff.mean(),
                     reverse=(diff< -1e-5).mean(),end=c['end'].mean(),
                     first=c['start'].mean(),startsame=(c['start']==0.).mean(),
                     near=c['near'].min()))
        return delta
    full=go('original',np.r_[0,cuts,32])
    for sign in [-1,1]:
        go(f'all_{sign}',np.r_[0,cuts+sign,32])
        for i in range(len(cuts)):
            x=cuts.copy()
            x[i]+=sign
            go(f'position_{i+1}_{sign}',np.r_[0,x,32])
    assert np.isclose((full[2]>1e-5).mean(),.94580078125)
    return pd.DataFrame(data)


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    df=trial(src)
    df.to_csv(out/'beside.csv',index=False,lineterminator='\n',float_format='%.11g')
    print(df.pivot(index='name',columns='jobs',values=['rate','mean']).round(7).to_string())
