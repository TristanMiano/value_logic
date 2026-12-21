"""Check the response offers by enumerating joint purchases, including the blind options."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from evidence import table,child
from keys import GRID, CELL, ACCESS, EXTENT, WIDTH, N_COPY, ARM, world


def check(work,first,count):
    rows=[]
    for access,extent in product(ACCESS,EXTENT):
        audited=0
        for w,r in product(WIDTH,range(N_COPY)):
            saved=np.load(work/'scratch'/f'keys_{w}_{r}_{access}_{extent}.npz')
            U,T=saved['U'],saved['T']
            a,h=EXTENT[extent]
            for i in range(0,count,8):
                g=np.random.default_rng(child(first+i,881))
                g.uniform(.28,.62,(4,1))
                g.uniform(-.42,.42,(4,4))
                U0=np.concatenate([np.eye(4),g.dirichlet(np.ones(4)*2,size=10)])
                m=np.concatenate([[1.],g.uniform(.17,.245,len(U0))])
                c=np.concatenate([[0.],g.uniform(.06,.18,len(U0))])
                prior=np.full(4,.25)
                hit=np.concatenate([prior[None],m[1:,None]*(
                    prior+ACCESS[access]*(U0-prior))])
                assert np.all((0<=hit)&(hit<=.25))
                for kind,(xn,xy) in enumerate([(0,0),(1,0),(0,1)]):
                    lose=U[i,:,:,xn]
                    win=U[i,:,:,2+xy]
                    base=lose@prior
                    returns=lose@(.25-hit).T+win@hit.T-c
                    for j in range(4):
                        rules=a*np.eye(4)[j]+np.vstack([np.zeros(4),h*np.eye(4),-h*np.eye(4)])
                        net=returns[:,None,:]+(rules@hit.T)[None]-base[:,None,None]
                        fees=T[i,:,kind,j,:]
                        for direction in (-1,1):
                            margin=np.max(net-(fees+direction*CELL/2)[:,:,None]*m,-1)
                            assert (margin*direction<=1.e-10).all()
                        audited+=fees.size
        rows.append(dict(access=access,scope=extent,quotes=audited))
    print(rows)
    table(work,'keys_audit',rows)


def pooled(work):
    # Additional check without using even the slopes from the constant switch.
    rows=[]
    for a,name in enumerate(ARM):
        for access in ACCESS:
            errors=[]
            for w,r in product(WIDTH,range(N_COPY)):
                saved=np.load(work/'scratch'/f'keys_{w}_{r}_{access}_large.npz')
                u=saved['U'][:,a]
                t=saved['T'][:,a,1:]
                S=((t[:,:,:,1:5]-t[:,:,:,5:])/2).mean(1)
                d=(np.linalg.pinv(S,rcond=.012)@((t[:,1,:,0]-t[:,0,:,0])/2)[...,None])[...,0]
                truth=np.stack([u[:,:,1]-u[:,:,0],u[:,:,3]-u[:,:,2]],1)
                missed=((d[:,None,:,None]>GRID)!=(truth[...,None]>GRID)).mean()
                errors.append([abs(d[:,None,:]-truth).mean(),missed])
            diff,miss=np.mean(errors,0)
            rows.append(dict(history=name,access=access,error=diff,miss=miss))
    table(work,'keys_two',rows)


if __name__=='__main__':
    root=Path(sys.argv[1])
    check(root,*map(int,sys.argv[2:]))
    pooled(root)
