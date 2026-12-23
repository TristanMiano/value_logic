"""Does any office use the same evaluator in opposite ways after paying strict fees?"""
from ports import *
from sandbox import handle, CHALLENGE
from scipy.stats import t as student
import pandas as pd
import os

KEYS=np.arange(4310,4438)
FEE=.90
QUOTE=.72
EPS=1.e-8
SCORE=('income','office')
STEP=.10
CENT=.001


@njit(cache=True, parallel=True)
def new_contracts(keys, pops, pos):
    out=np.zeros((len(pos),3,8,2,2))
    for n in prange(len(pos)):
        k,j=pos[n]
        out[n]=catalog(keys[k],j,pops[k],True)[0][2]
    return out


def bracket(z):
    # Default B, option to pay f to go back to A. A bid rounded DOWN.
    a,b=z[...,0,:,:],z[...,1,:,:]
    x,y=a.max(-1),b.max(-1)
    def bid(f):
        value=np.maximum(y,x-f).mean(-1)
        default=np.maximum(b[...,0].mean(-1),a[...,0].mean(-1)-f)
        return np.floor((value-default)/CENT)
    l,m,u=bid(FEE-STEP),bid(FEE),bid(FEE+STEP)
    lo=np.maximum(0,np.ceil(8*(m-u-1)*CENT/STEP-1.e-10)).astype(int)
    hi=np.minimum(8,np.floor(8*(l-m+1)*CENT/STEP+1.e-10)).astype(int)
    return lo,hi


def eligible(d):
    return (d['gift']>EPS)[...,None] & (d['shed']>EPS)


def calendar(z):
    a,b=z[...,0,:,:],z[...,1,:,:]
    x,y=a.max(-1),b.max(-1)
    top=np.maximum(x,y-FEE)
    # Forward contract: buy B before the signal or wait and pay only if B is used.
    return ((y-x-FEE)>EPS).mean(-1), (top-b[...,0]+FEE).mean(-1)


def priorities(bids, version):
    a,b=bids[:,:,0],bids[:,:,version]
    i,j=np.triu_indices(4,1)
    diff1=a[...,i]-a[...,j]
    diff2=b[...,i]-b[...,j]
    opposite=(((diff1>EPS)&(diff2<-EPS))|((diff1<-EPS)&(diff2>EPS))).any(-1)
    main=(a.argmax(-1)!=b.argmax(-1))&((np.sort(a,axis=-1)[...,3]-np.sort(a,axis=-1)[...,2])>EPS)
    main&=((np.sort(b,axis=-1)[...,3]-np.sort(b,axis=-1)[...,2])>EPS)
    return opposite,main


def summarize(keys,pops,val,bids):
    by=[]
    records=[]
    hits=np.zeros((len(keys),64),bool)
    for m in range(2):
        for version in (1,2):
            z=np.take(val[...,m],[0,version],axis=3)
            main=decision(z[:,:,2],FEE,QUOTE)
            hits |= eligible(main).any(-1)
    pos=np.argwhere(hits)
    new=new_contracts(keys,pops,pos)
    check=np.zeros((len(keys),64,3,8,2,2))
    check[pos[:,0],pos[:,1]]=new

    for m in range(2):
        for version in (1,2):
            z=np.take(val[...,m],[0,version],axis=3)
            d=decision(z,FEE,QUOTE)
            flag=eligible(d)
            seen=flag[:,:,2]
            trace=seen.any(-1)
            late=decision(np.take(check[...,m],[0,version],axis=2),FEE,QUOTE)
            valid=seen & eligible(late)
            assert np.all(d['first'][:,:,2][trace]>EPS)
            assert np.all(d['price'][:,:,2][trace] > .18)
            assert not eligible(decision(z[:,:,2],FEE,.18)).any()
            rate,price=calendar(z[:,:,2])
            assert np.max(abs(price-d['price'][:,:,2]))<1.e-10
            lo,hi=bracket(z[:,:,2])
            number=(d['shed'][:,:,2]>0.).sum(-1)
            check0=(d['gift'][:,:,2]>EPS)
            assert ((lo[check0]<=number[check0])&(number[check0]<=hi[check0])).all()
            rev,main=priorities(bids,version)
            for i,key in enumerate(keys):
                count=seen[i]
                x=trace[i]
                early=flag[i,:,0]
                middle=flag[i,:,1]
                row=dict(key=key,office=SCORE[m],source=KINDS[version-1],
                         offered=64, gift=int(check0[i].sum()), at_risk=int(x.sum()),
                         qualifying=int(count.sum()), reverse=int((count&rev[i,:,None]).sum()),
                         top=int((count&main[i,:,None]).sum()),
                         first4=int((count&(d['first'][i,:,0,None]>EPS)).sum()),
                         all4=int(early.sum()), wrong4=int((early&~count).sum()),
                         missed4=int((count&~early).sum()), all32=int(middle.sum()),
                         wrong32=int((middle&~count).sum()), missed32=int((count&~middle).sum()),
                         measured=int(((lo[i]==hi[i])&x).sum()),
                         forecast_retains=rate[i][x].sum(),
                         valid=int(valid[i].sum()), valid_order=int((valid[i]&rev[i,:,None]).sum()))
                by.append(row)
                for j,k in zip(*np.where(count)):
                    low=min(d['gift'][i,j,2],d['first'][i,j,2],d['shed'][i,j,2,k])
                    confirm=min(late['gift'][i,j],late['first'][i,j],late['shed'][i,j,k])
                    records.append(dict(key=key, office=SCORE[m], source=KINDS[version-1],
                                        slot=j, role=k, first=d['first'][i,j,2], shed=d['shed'][i,j,2,k],
                                        gift=d['gift'][i,j,2], margin=low, validation=confirm,
                                        early=d['first'][i,j,0], prior=d['first'][i,j,1],
                                        fact=d['fact'][i,j,2], reserve=d['routing'][i,j,2],
                                        count=number[i,j], low=lo[i,j], high=hi[i,j],
                                        retained=rate[i,j], diff=int(rev[i,j]), top=int(main[i,j])))
    return pd.DataFrame(by),pd.DataFrame(records)


def totals(by):
    a=by.groupby(['key','office']).sum(numeric_only=True)
    return a.xs('income',level='office'),a.xs('office',level='office')


def display(by,records):
    print(by.groupby(['office','source']).sum(numeric_only=True).drop(columns=['key']).T.to_string())
    x,y=totals(by)
    for z in (x,y,x+y):
        print('worlds',len(z),'any',sum(z.qualifying>0),'reverse',sum(z.reverse>0),
              'valid',sum(z.valid>0),'valid_order',sum(z.valid_order>0))
    if len(records):
        print('top on old catalog')
        print(records.sort_values('margin',ascending=False).head(5).round(4).to_string(index=False))
        print('valid order',sum((records.validation>EPS)&(records['diff']==1)))


def pilot(src,scratch):
    with np.load(src/'flex.npz') as f:
        keys=f['keys'][:16]
        pops=f['cov'][:16]
    with np.load(scratch/'flex.npz') as f:
        x,y=summarize(keys,pops,f['val'],f['bids'])
    display(x,y)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),Path(sys.argv[2]))
