"""Measure mutual renewals, vetoes and profitable escapes."""
from pathlib import Path
import sys
import numpy as np

CHOICES=('exact','archived','independent','victory','fixed','separate','unused',
         'large','archived_flip','random','tie_rule','priority','pass','border')
MENU={'neural':np.array([0,1,2,3,4,7,8,9,13]),
      'open':np.array([0,1,2,3,4,7,8,9,10,11,12,13])}
COSTS=(0.,.002,.005,.010,.020,.040,.080,.160)
STAT=('mutual','retain','advantage','collective','trap','direct','exit','new',
      'price','weak','neural','one','open','best','second','fee','system','efficient',
      'match_only','best_cash','profitable','common','welfare','blocked','conventional')


def load(work,n,keys):
    for k in keys:
        d=work/'rebuild'/str(n)/str(k)
        with np.load(d/'convention.npz') as f:
            m=f['match'].astype(float)
            r=f['gain'].astype(float)
            c=f['conditions'].astype(float)
        with np.load(d/'ties.npz') as f:
            a=f['metrics'][2,1,1]
        res=[0,1,2,4,5,7,8,9]
        np.testing.assert_allclose(r[:,res],a[res,4:6].T,atol=.000001)
        np.testing.assert_allclose(m.diagonal()[res],a[res,2],atol=.000001)
        yield r,m,c


def renew(pay,match,menu,incumbent,price,fee=.0003):
    # Both schools may switch to any alternative and see the benefits
    # before making a decision. Only the incumbent carries the stated fee.
    perms=MENU[menu]
    keep=list(perms).index(incumbent)
    k=len(perms)
    bill=fee*(perms==incumbent)
    p=pay[:,:,perms]-bill
    m=match[:,perms][:,:,perms]
    cost=price*(1.-m)
    one=p[:,0,:,None]-cost
    two=p[:,1,None,:]-cost
    incumbent_pair=np.stack([one[:,keep,keep],two[:,keep,keep]],-1)
    fare=np.stack([one[:,:,keep],two[:,keep]],1)
    leave=np.arange(k)!=keep
    advantage=incumbent_pair-fare[:,:,leave].max(-1)
    ok=advantage>1.e-10
    safe=ok.all(1)
    more=np.minimum(one-incumbent_pair[:,0,None,None],two-incumbent_pair[:,1,None,None])
    better=more.max((1,2))>1.e-10
    unify=more.diagonal(axis1=1,axis2=2).max(1)>1.e-10
    wage=.5*(one+two)
    gross=wage.max((1,2))
    before=wage[:,keep,keep]
    improves=gross-before
    both=more.max((1,2))
    trivial=p[:,:,keep]-p[:,:,leave].max(-1)
    forever=(trivial>1.e-10).all(1)
    new=(trivial<-1.e-10).all(1)
    best=perms[wage.diagonal(axis1=1,axis2=2).argmax(1)]
    diag=wage.diagonal(axis1=1,axis2=2).max(1)
    best_method=perms[m.diagonal(axis1=1,axis2=2).argmax(1)]
    cash_best=p.mean(1).argmax(1)
    delta=p.mean(1).max(1)-p.mean(1)[np.arange(len(p)),[list(perms).index(i) for i in best_method]]
    vals=[safe,ok.mean(1),advantage.min(1),better,safe&better,forever,new,safe&new,
          advantage.min(1)+fee,both,np.isin(best,[0,1,2,3,4,7,8,9,13]),improves,
          diag,best,unify,safe&unify,before,gross,best_method,perms[cash_best],
          delta,(best==incumbent),diag-before,safe&(improves>1.e-10),
          (best==4)|(best==7)|(best==9)]
    return np.stack(vals,1)


if __name__=='__main__':
    for n in [8,12]:
        u,v,c=[np.stack(a) for a in zip(*load(Path(sys.argv[1]),n,range(1,5)))]
        for menu in MENU:
            for h in [4,7]:
                print(n,menu,h)
                x=np.stack([renew(u,v,menu,h,g).mean(0) for g in COSTS])
                print(np.round(x[:,[0,4,6,7,9,11,15,17]],4))
