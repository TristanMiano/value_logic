"""Challenge inference under switched or absent responses and invoice changes."""
from pathlib import Path
import sys,time
import numpy as np
from market import Desk,terms,X,Y,T,ROLE,KINDS,training,panel,table
from records import quotes
from study import KEYS,load


def probe(keys,kind,w=144):
    law=KINDS[kind]
    p=training(keys,w,law,'plain')
    data=panel(law,'plain').call(p)
    raw=quotes(data)
    d=Desk()
    for i in ('plus','minus','null'):
        j={'plus':2,'minus':3,'null':8}[i]
        right=[]
        for name in ('settled','account','lose'):
            b=data[name][0][:,:2,9:13,j].reshape(len(keys),2,2,2)
            right.append((b[...,0]-b[...,1])*np.array([1.,-1.])[:,None])
        raw[i]=np.stack(right,axis=-1)
    # Signed change from favoring the historical name. At X=Y=1
    # effects are identical on both receipt routes when fully honored.
    for name,m,n in [('zero',0.,0.),('m',.6,0.),('n',0.,.6)]:
        h=np.array([1.,-1.])[:,None,None]
        d.add(name,terms(1.,.60*h,m*h,n*h,X[:8,None],Y[:8,None],T[:2],ROLE[:2],'plain',law))
    direct=d.call(p)
    bids={}
    for name,(a,truth,cash) in direct.items():
        bids[name]=(a[:,0,:,0]-a[:,0,:,1]-a[:,1,:,0]+a[:,1,:,1])/4
    def change(source,j):
        diff=(bids[source]-bids['zero'])/.6
        return (diff[:,j]-diff[:,j+1])/2.
    a,b,c=raw['plus'],raw['minus'],raw['null']
    plus=a.min((1,2,3))>.02
    minus=b.max((1,2,3))<-.02
    null=np.abs(c).max((1,2,3))<.02
    np.testing.assert_array_equal(plus,raw['all_charters'])
    q={'plus':plus,'minus':minus,'null':null,'both':plus&minus,'checks':plus&minus&null,
      'old':raw['joint_authority'],'extended':minus&null&(raw['joint_authority']>0.),
      'abs_null':np.abs(c).mean((1,2,3)),'max_null':np.abs(c).max((1,2,3)),
      'abs_plus_minus':np.abs(a+b).mean((1,2,3))}
    for source in ('m','n'):
        for name,j in [('together',0),('receipt',4),('service',6)]:
            q[f'{source}_{name}']=change(source,j)
    q['slope_error']=np.maximum.reduce([np.abs(q['m_receipt']-1.),np.abs(q['n_receipt']),
              np.abs(q['m_service']),np.abs(q['n_service']-1.)])
    q['same']=np.abs(bids['m'][:,0]-bids['n'][:,0])
    accept=q['slope_error']<.12
    q['accurate']=accept
    q['both_cash']=accept&q['extended']
    return {k:np.asarray(v,float) for k,v in q.items()}


def study(source,out):
    z=load(source)
    rows=[]
    details=[]
    for kind in ('legal','actual','title','work','half','care','guard'):
        parts=[probe(ks,kind) for ks in np.split(KEYS,3)]
        data={k:np.concatenate([d[k] for d in parts]) for k in parts[0]}
        paired=z['plain',kind,144,1024]
        np.testing.assert_array_equal(data['plus'],paired['all_charters'])
        np.testing.assert_array_equal(data['old'],paired['joint_authority'])
        for sel,mask in [('all',np.ones(len(KEYS),bool)),('passed',data['plus']>0),
                        ('joint',data['old']>0)]:
            if mask.any():
                rows.append(dict(history=kind,subset=sel,n=int(mask.sum()),
                                 **{k:x[mask].mean() for k,x in data.items()}))
        for i,key in enumerate(KEYS):
            details.append(dict(history=kind,index=key,**{k:x[i] for k,x in data.items()}))
        print(kind,data['extended'].sum(),data['both_cash'].sum(),flush=True)
    table(out,'receipt',rows)
    table(out,'receipt_units',details)


if __name__=='__main__':
    study(Path(sys.argv[1]),Path(sys.argv[2]))
