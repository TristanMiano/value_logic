"""Can the three-member mechanism travel? P7-C003, Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from adoption_tests import actual, pairs
from adopt import network, N, R, spectral, utility, best
from measure import table,contrasts

AGES=(0,1,4,16,64,128,256,512,896)
END=1024
START=2000
FILES=('axis','change','slow','current','two_way','serial')
FIELDS=('cleared','loss','safe','welfare','excess','deviation','commit','motion','radius','gain')


@njit
def run(y,A,L,owner,simul,h,order):
    z=np.zeros((len(AGES)+128,N,3))
    moves=np.zeros(len(z))
    z[0]=y
    k=1
    old=y.copy()
    for j in range(END):
        old[:]=y
        for member in order[j]:
            basis=old if simul else y
            start=basis[member].copy()
            best(basis,A,L,member,owner)
            for f in range(3):
                after=basis[member,f]
                basis[member,f]=start[f]
                y[member,f]=start[f]+h*(after-start[f])
        if j+1>896 or j+1==AGES[k]:
            z[k]=y
            moves[k]=np.sqrt(np.sum((old-y)**2)/N)
            k+=1
            if moves[k-1]<1.e-14:
                for s in range(k,len(z)):
                    z[s]=y
                break
    return z,moves


@njit
def gap(z,A,L):
    result=np.zeros(len(z))
    for r,y in enumerate(z):
        t=0.
        for i in range(N):
            old=y[i].copy()
            if best(y,A,L,i,False)>1.e-20:
                u=y[i].copy()
                # Diagonal traffic is always zero.
                change=-.5*((u-old)@(u+old))
                for j in range(N):
                    if j!=i:
                        x=old@y[j]
                        p=u@y[j]
                        change+=(p-x)*(.5*A[i,j]-.25*L[j,i]*(x+p))
                t+=change
                y[i]=old
        result[r]=t/N
    return np.maximum(result,0.)


def profile(k,label=0):
    L,c,v,_,_=network(k)
    if label:
        t=L+L.T
        c=np.divide(c*L+(c*L).T,t,out=np.zeros_like(c),where=t>0)
        L=t*.5
        mu,v=spectral(L*c)
        L/=mu
    L*=5
    x=np.zeros((N,3))
    x[:,0]=.1*v/v.max()
    return L,c,x


def score(k,mode,scale=1.e-6,level=5.,alpha=.1,physical=False):
    L,c,y=profile(k,mode=='two_way')
    L*=level/5.
    A=np.ascontiguousarray(c*L)
    rng=np.random.default_rng([801491,k])
    n=rng.standard_normal((N,2))
    order=rng.random((END,N)).argsort(axis=1)
    if mode!='axis':
        y[:,1:]=scale*n
    accepted=(utility(y,A,L)>1.e-12).all()
    y*=accepted
    simul=mode in ('slow','two_way')
    z,movement=run(y.copy(),A,L,mode=='current',simul,
                   alpha if simul or mode=='serial' else 1.,order)
    assert np.isfinite(z).all()
    assert (np.linalg.norm(z,axis=2)<R+1.e-8).all()
    g=gap(z,A,L)
    gain=utility(z,A,L)
    if physical:
        base=y*0.
        before=actual(base,L,c,base,c)
        for t in [0,6,-1]:
            assert np.allclose(actual(z[t],L,c,base,c)-before,gain[t],atol=1.e-10,rtol=0.)
        matter=z[-1]
        reference=0.
        for i in range(N):
            other=matter.copy()
            best(other,A,L,i,False)
            reference+=actual(other,L,c,base,c)[i]-before[i]-gain[-1,i]
        assert abs(reference/N-g[-1])<1.e-10
    loss=(gain< -1.e-8)
    bid=.5*(z*z).sum(axis=2)
    s=np.linalg.svd(z,compute_uv=False)
    measure=np.stack([np.full(len(z),float(accepted)),loss.mean(axis=1),
        ~loss.any(axis=1),gain.mean(axis=1),g,
        np.sqrt((s[:,1:]**2).sum(axis=1)/N),(bid>.05).mean(axis=1),movement,
        np.sqrt(bid*2).mean(axis=1),bid.mean(axis=1)],axis=1)
    late=measure[-128:].mean(axis=0)
    late[2]=measure[-128:,2].min()
    return np.vstack([measure[:len(AGES)],late])


def batch(work,modes):
    for mode in modes:
        scores=np.stack([score(k,mode,physical=(k%43==22))
                         for k in range(START,START+512)])
        np.save(work/f'order_{mode}.npy',scores)
        print(mode,flush=True)


def report(work):
    rows=[]
    series={}
    for mode in FILES:
        s=np.load(work/f'order_{mode}.npy')
        for label,part in [('both',s),('sparse',s[::2]),('dense',s[1::2])]:
            for age,item in zip(AGES+('late',),part.mean(axis=0)):
                rows.append(dict(mode=mode,sample=label,sweep=age,**dict(zip(FIELDS,item))))
        series[mode]=s[:,-1]
    table(work,'orders',rows)
    def q(mode,key='loss'):
        return pairs(series[mode][:,FIELDS.index(key)])
    contrasts(work,'orders_tests',[
        ('unravel',q('change'),'>',.06),
        ('extra',q('change')-q('axis'),'>',.04),
        ('repair',q('change')-q('slow'),'>',.04),
        ('stable',q('slow','safe')-q('change','safe'),'>',.20),
        ('reciprocal',q('two_way'),'<',.005)])


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2:]:
        batch(work,sys.argv[2:])
    else:
        report(work)
