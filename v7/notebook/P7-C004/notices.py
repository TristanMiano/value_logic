"""Voluntary retirement and communication of a sufficient action orientation."""
from pathlib import Path
import numpy as np
import sys
from currents import read
from commission import DUE,PRESSURE,CHANGE
from separate_grade import files
from incumbent import MENU
from summary import table,interval

# Fixed public block code. Send four check bits per eight client signs.
WORDS=np.arange(256)
BITS=((WORDS[:,None]>>np.arange(8))%2).astype(np.uint8)
H=np.column_stack((np.ones(8,dtype=np.uint8),BITS[:8,:3]))
CHECK=(BITS@H)%2
LABELS=CHECK@np.array([1,2,4,8])
GROUPS=np.stack([np.flatnonzero(LABELS==j) for j in range(16)])
assert GROUPS.shape==(16,16)
assert BITS[GROUPS[0,1:]].sum(1).min()==4
OPTIONS=('private','partial','nearest','reliable','common','magnitude','constant')


def decode(left,right,precision):
    # Public interleaving puts one customer of each family in each block.
    def arrange(y):
        return y.reshape(8,12).T
    checks=(arrange(left)@H)%2
    items=checks@np.array([1,2,4,8])
    possible=BITS[GROUPS[items]]
    diff=possible!=arrange(right)[:,None,:]
    obj=(diff*arrange(precision)[:,None,:]).sum(2)
    # Fixed tie order with no reference to the sender.
    value=possible[np.arange(12),obj.argmin(1)]
    np.testing.assert_array_equal(value@H%2,checks)
    return value.T.reshape(-1).astype(bool)


def protocol(d):
    a,b,x,c=read(d)
    with np.load(d/'ties.npz') as f:
        w=f['parameters'][0,:,1]
    z=x@w
    source=(z[:512,None]*c[:512,:96]).reshape(2,256,96)
    s=source.sum(1)
    se=np.linalg.norm(source[1],axis=0)
    keep=np.divide(abs(s[1]),se,out=np.zeros(96),where=se>0.)
    pos,peer=s>=0
    assert not np.any(s==0)
    partial=np.where(np.arange(96)%2==0,pos,peer)
    near=decode(pos,peer,np.ones(96))
    aware=decode(pos,peer,keep)
    strong=decode(pos,peer,abs(s[1]))
    values=np.stack([peer,partial,near,aware,pos,strong,np.ones_like(peer)])
    sent=np.array([0,48,48,48,96,48,0])
    # The zero-communication 'constant' option shares the positive sign
    # for every customer in both schools, irrespective of private labels.
    first=np.broadcast_to(pos,values.shape).copy()
    first[-1]=values[-1]
    raw=.5*(np.sign(z[1024:])@c[1024:,:96])/2048
    assert not (z[1024:]==0.).any()
    cash=np.stack([(v*2.-1.)@raw/96 for v in [first,values]],1)
    conflict=(first!=values).mean(1)
    return sent,cash,conflict


def retire(pay,match,j):
    # An idle school earns zero and owes no coordination penalty.
    # Keeping must beat that as well as every unilateral replacement.
    ids=MENU['open']
    alt=ids[ids!=j]
    old=pay[:,j]-DUE-PRESSURE*(1.-match[j,j])
    rivals=pay[:,alt]-PRESSURE*(1.-np.stack((match[alt,j],match[j,alt])))
    active=(old>rivals.max(1)).all()
    safe=active&(old>0).all()
    return old,active,safe


def load(work,n,keys):
    for k,(g,v,p) in zip(keys,files(work,n,keys)):
        d=work/'rebuild'/str(n)/str(k)
        rates,pay,miss=protocol(d)
        np.testing.assert_allclose(pay[0],g[0,:,11],atol=1.e-6)
        np.testing.assert_allclose(1.-miss[0],v[0,11,11],atol=1.e-6)
        np.testing.assert_allclose(pay[4],p[1,2],atol=1.e-6)
        yield k,rates,pay,miss,g,v


def sweep(work,n,keys):
    for k,rates,pay,miss,g,v in load(work,n,keys):
        for j in [4,7]:
            for r,h in enumerate([0,256]):
                index=0 if r==0 else -1
                old,active,safe=retire(g[index],v[index],j)
                for t,name in enumerate(OPTIONS):
                    # Adoption requires a strict improvement for both over
                    # renewing *and* over the unconditional outside option.
                    new=pay[t]-CHANGE-PRESSURE*miss[t]
                    surplus=new-np.maximum(old,0.)
                    adopt=surplus.min()>0.
                    yield dict(nboard=n,world=k,shared=h,current=j,option=name,bits=rates[t],
                          mismatch=miss[t],payout=pay[t].mean(),net=new.mean(),before=old.mean(),
                          lock=active,stay=safe,reform=adopt,trap=safe&adopt,
                          extra=surplus.mean(),room=surplus.min(),
                          positive=(new>0.).all(),conservative=max(0.,surplus.min()))


def panel(work,n,keys):
    # Protocol decisions always use independent histories. The old school's
    # agreement is reported at both historical overlap values.
    rows=list(sweep(work,n,keys))
    def read(tag):
        return np.array([r[tag] for r in rows]).reshape(len(keys),2,2,len(OPTIONS))
    return {tag:read(tag) for tag in rows[0]},rows


if __name__=='__main__':
    for n in [8,12]:
        arr,_=panel(Path(sys.argv[1]),n,range(1,5))
        print(n,np.round(arr['mismatch'].mean(0)[0,0],4))
        print(arr['stay'].mean(0)[:,:,0])
        print(np.round(arr['net'].mean(0)[0,0],4))
