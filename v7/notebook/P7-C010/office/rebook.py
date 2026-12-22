"""Exploratory. Move a cash flow into the fee on physically identical offers."""
from pathlib import Path
import sys
import numpy as np
from contracts import cells,read,grade,table,KEYS,price,AGENCY,POWER,errors


def collect(data):
    v,k,d,r=price(data)
    work,_,direct,bids=price(data,'work')
    shifted,_,cash,grants=price(data,'same_cash')
    rev,_,_,_=price(data,'reversal')
    change=direct-cash-.6*AGENCY[None,:,None]*np.array([1.,-1.])
    flow=.6*AGENCY[None,:,None]*POWER/2.
    # At full powers no lottery is needed. On the sign-representative
    # contract, retain actual direct choices at equal prices.
    price0=.70
    take_work=(direct[:,0,0]>price0)
    take_cash=(cash[:,0,0]>price0-.6)
    gap=grants+flow-bids
    dd=shifted+.6-work
    return dict(difference=dd,
        cross_10=(dd>.10),realized=(~take_work&take_cash),opposite=(take_work&~take_cash),
        direct_diff=errors(direct[:,:2],cash[:,:2]+.6*AGENCY[None,:2,None]*
                           np.array([1.,-1.]),L=1.),
        exposure=errors(bids,grants+flow,L=.25),
        diff_adj=np.abs(change[:,:2]).mean((1,2)),abs_grant=np.abs(gap).mean((1,2)),
        direct_change=shifted,reverse=rev,
        add=np.abs(rev+.6-v),proxy=np.abs(rev+.6-2*v),pilot=np.abs(rev+.30),
        service=np.abs(rev+.60),df1=np.abs(rev+.6-2*shifted),
        joint=np.abs(rev+work-2*v),all_four=(change[:,0,0]<-.10)&
            (change[:,0,1]>.10)&(change[:,1,0]>.10)&(change[:,1,1]<-.10))


def run(out):
    rows=[]
    details=[]
    for kind,rule,w in cells():
        name=f'{kind}_{rule}_{w}_1024'
        with np.load(out/'scratch'/f'{name}.npz') as file:
            data=dict(file)
        info=collect(data)
        rows.append(dict(regime=kind,input=rule,width=w,n=len(KEYS),
                    **{k:v.mean() for k,v in info.items()}))
        if rule=='ledger' and kind in ('custom','guard','delivery','order'):
            for i,key in enumerate(KEYS):
                details.append(dict(regime=kind,width=w,index=key,
                       **{k:float(v[i]) for k,v in info.items()}))
    table(out,'invoices',rows)
    table(out,'invoices_units',details)


if __name__=='__main__':
    run(Path(sys.argv[1]))
