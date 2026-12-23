"""Checks with independent game recursion, explicit assignments and U-centering."""
import itertools
import numpy as np
from ford import bids,board,JOBS
from play import aligned,deal,independent_prizes
from renew import market,quotes


def alternative(row,turn,total):
    if len(row)==0:
        return total
    values=[alternative(row[1:],-turn,total+turn*row[0]),
            alternative(row[:-1],-turn,total+turn*row[-1])]
    return (max if turn==1 else min)(values)


def check_rows():
    x=board(17000,32)
    y=bids(x,JOBS)
    for i,row in enumerate(x):
        for j,num in enumerate(JOBS):
            angle=num*np.pi/16
            values=row@(np.round([4096*np.cos(angle),4096*np.sin(angle)])/4096)
            left=alternative(values[1:],-1,values[0])
            right=alternative(values[:-1],-1,values[-1])
            assert np.array_equal(y[i,j],[left,right])
            assert max(left,right)<=sum(values[::2])-sum(values[1::2])
    assert np.array_equal(bids(x[:,::-1],JOBS),y[...,::-1])
    return y


def check_utility(y):
    # Direct integration under the two assignments.
    a=np.random.default_rng(17).random((2,2,1,len(y),len(JOBS)))>.5
    indicators=np.where(a,y[...,0],y[...,1])
    surveys=independent_prizes(a,y)
    for j in range(len(JOBS)):
        k=(j+8)%16
        left=indicators[0,:,0,:,j]
        right=indicators[1,:,0,:,k]
        for scenario in ['same','independent']:
            gains=[]
            for i,l in itertools.product(range(2),repeat=2):
                weight=(1 if i==l else -1)/2
                def prob(z):
                    return (np.clip(z,-2,2)+2)/4
                first,second=prob(left[i]),prob(right[l])
                combined=np.minimum(first,second) if scenario=='same' else first*second
                gains.append(weight*combined.mean())
            assert abs(sum(gains)-surveys[scenario][0,j])<1e-14
    for bits in itertools.product([0,1],repeat=4):
        h=np.array(bits,dtype=float).reshape(2,2,1,1,1)
        k=.5*(bits[0]*bits[2]+bits[1]*bits[3]-bits[0]*bits[3]-bits[1]*bits[2])
        assert deal(h,0).item()==k
        d=market(h,0)
        assert d[0,0]-d[0,1]==k and d[1,0]-d[1,1]==-k


def check_thresholds():
    for n in range(2,9):
        z=np.array(list(itertools.product([0,1],repeat=n)))
        rules=(z.sum(1)[:,None]>=np.arange(1,n+1)).astype(float)
        bc=np.concatenate([np.ones((len(z),1)),z],axis=1)
        residual=rules-bc@np.linalg.lstsq(bc,rules,rcond=None)[0]
        assert np.max(abs(residual.sum(1)))<1e-12
        # No proper threshold subset has a nonzero additive combination.
        for k in range(n):
            assert np.linalg.matrix_rank(np.delete(residual,k,axis=1),tol=1e-10)==n-1


def check_options():
    generator=np.random.default_rng(101)
    for i in range(32):
        menu=generator.integers(0,2,size=(2,2,2,32,1))
        results=market(menu,0).mean(-2)
        levy=generator.random()*.1
        made,signals=quotes(results,levy)
        assert abs(made.mean()-signals[0,0]+signals[1,0])<1e-14
        for r in range(2):
            payoff=[.5*(results[0,r,k,0]+results[1,r,j,0]-levy*(k+j))
                    for k,j in itertools.product(range(2),repeat=2)]
            assert abs(max(payoff)-max(payoff[0],payoff[-1])-signals[r,0])<1e-14


def check_cka():
    def u(x):
        d=x@x.T
        n=len(x)
        np.fill_diagonal(d,0)
        m=d.sum(1)
        c=d-(m[:,None]+m)/(n-2)+m.sum()/((n-1)*(n-2))
        np.fill_diagonal(c,0)
        return c
    g=np.random.default_rng(117)
    a=g.normal(size=(82,12))
    b=a[:,2:]*.7+g.normal(size=(82,10))
    want=(u(a)*u(b)).sum()/np.linalg.norm(u(a))/np.linalg.norm(u(b))
    np.testing.assert_allclose(aligned(a[None],b[None]),want)


if __name__=='__main__':
    check_utility(check_rows())
    check_options()
    check_thresholds()
    check_cka()
    print('PASS openings, parity, hurdles, assignments, information prices, threshold menus and CKA')
