"""Find certificates. prove.py is the separate checker."""
import numpy as np
from pathlib import Path
from scipy.optimize import linprog
from public import table
from cover import features
from prove import verify,achievable,load,separation
import sys


def barrier(delta,b,points):
    clipped=delta+b[:,1:2]
    # Column for each possible client. Positive multiple permits a statement
    # about money in addition to statements about service probabilities.
    cap=(3*(b[:,0:1]-.5)**2+7*(b[:,1:2]**2-clipped**2))/40
    for j in range(-1,len(points)):
        arr=delta if j<0 else np.vstack([delta,-cap[j]])
        bounds=[(-1,1)]*8+([(0,1)] if j>=0 else [])+[(-1,1)]
        res=linprog(np.r_[np.zeros(len(arr)),-1.],
                    np.column_stack([-arr.T,np.ones(arr.shape[1])]),
                    np.zeros(arr.shape[1]),bounds=bounds,method='highs-ds')
        if res.success and res.x[-1]>1.e-7:
            factors=np.rint(res.x[:-1]*10**8).astype(int).tolist()
            lam=factors[:8]
            mu=factors[-1] if j>=0 else 0
            try:
                separation(points,lam,j,mu)
            except ValueError:
                continue
            return dict(student=j,mu=mu,**{f'w{i}':a for i,a in enumerate(lam)})
    return None


def lottery(g,b,rows,strict):
    for m in [256,1024]:
        a,d,z=features(g,b,m)
        mask=z.prod(0)>1.e-8 if strict else np.ones(m,bool)
        keep=np.flatnonzero(mask)
        if not len(keep):
            continue
        r=linprog(np.r_[np.zeros(len(keep)),-1.],
             np.column_stack([-a[:,keep],np.ones(2)]),np.zeros(2),
             np.column_stack([np.vstack([np.ones(len(keep)),d[:,keep]]),np.zeros(3)]),
             np.array([1.,0.,0.]),bounds=(0,None),method='highs-ds')
        if not r.success or -r.fun<=.000401:
            continue
        theta=(np.pi/m)*keep[r.x[:-1]>1.e-10]
        dirs=np.rint(np.stack((np.cos(theta),np.sin(theta)),1)*1.e9).astype(int).tolist()
        try:
            _,sgn=achievable(rows,dirs)
        except (StopIteration,ValueError):
            continue
        if sgn or not strict:
            return ' '.join(f'{q}:{t}' for q,t in dirs)
    return None


def run(out):
    data=np.load(Path(out)/'banks/v_64_0.npz')
    g,b,keys=data['G'],data['b'],data['keys']
    precise=[]
    for i,k in enumerate(keys):
        for j in (0,1):
            assert g[i,j,0,1]==g[i,j,1,0]
            raw=[*g[i,j,0],g[i,j,1,1],*b[i,j]]
            precise.append(dict(key=k,side=j,**{nm:float(v).hex() for nm,v in
                    zip(['xx','xy','yy','x','y'],raw)}))
    table(out,'precise',precise)
    exact=load(Path(out)/'tables')
    deny=[]
    plans=[]
    for i,k in enumerate(keys):
        pair=exact[k]
        if i%4==0:
            a=g[i:i+4].reshape(8,2,2)
            c=b[i:i+4].reshape(8,2)
            entire=sum((exact[k+j] for j in range(4)),[])
            for m in [512,2048,8192]:
                _,d,_=features(a,c,m)
                check=barrier(2*d,c,entire)
                if check is not None:
                    break
            if not check:
                raise ValueError(('no separation',k))
            deny.append(dict(key=k,**check))
        pos=lottery(g[i],b[i],pair,True)
        if not pos:
            pos=lottery(g[i],b[i],pair,False)
        if not pos:
            raise ValueError(('no pair solution',k))
        plans.append(dict(key=k,questions=pos))
    table(out,'separate',deny)
    table(out,'lotteries',plans)
    verify(Path(out)/'tables')


if __name__=='__main__':
    run(Path(sys.argv[1]))
