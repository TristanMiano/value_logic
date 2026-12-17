"""Independent small-case checks for station decisions and temporal parsing."""
from itertools import product, combinations
import numpy as np
from harbor import rules, unordered, gain, positions
from river import pool, HOUR


def serve(seq,b):
    # direct coupled finite stocks, without an absorbing random walk
    def run(stock):
        pickups=returns=0
        for j in seq:
            if j==-1 and stock>0:
                pickups+=1
                stock-=1
            if j==1 and stock<2*b+1:
                returns+=1
                stock+=1
        return np.array([pickups,-returns])
    return run(b+1)-run(b)


def compare_orders():
    count=0
    b=np.arange(5)
    all_orders=np.zeros((11,11,5,2))
    counts=np.zeros((11,11))
    for n in range(11):
        for seq in product([-1,1],repeat=n):
            i,j=seq.count(-1),seq.count(1)
            counts[i,j]+=1
            v=np.array([serve(seq,int(z)) for z in b])
            all_orders[i,j]+=v
            assert (v.sum(1)<=1).all() and (v>=0).all()
            t=np.arange(n,dtype='i8')
            day=0*t
            y,num=pool(day,day,t,day,np.array(seq,dtype='i8'),1,
                       np.array([n//2,HOUR]),b)
            assert tuple(num[0,0,0,1])==(i,j)
            assert tuple(num[0,0,0,0])==(seq[:n//2].count(-1),seq[:n//2].count(1))
            assert np.array_equal(y[0,0,0,1],v[:,1]-v[:,0])
            count+=1
    for k in b:
        target=all_orders[:,:,k]
        assert np.allclose(target,unordered(10,k+1)*counts[:,:,None],atol=2e-12,rtol=0.)
    print('direct stock and exchangeable order',count,len(b))


def pairs():
    rng=np.random.default_rng(99481)
    for _ in range(1000):
        n=rng.integers(3,8)
        y=rng.integers(0,5,size=(n,2))/8
        scores=y*np.array([1,-1])
        own,team,opp,gm=rules(y,y)
        idx=np.array(list(combinations(range(n),2)))
        d=scores[idx[:,0]]-scores[idx[:,1]]
        selfgain=abs(d).mean(0)*50
        teamgain=max(abs(d.sum(1)).mean(),abs(d[:,0]-d[:,1]).mean())*25
        x=gain(dict(team=team,own=own),y[None])
        assert np.allclose(x['own'][0],selfgain)
        assert np.isclose(x['team'].mean(),teamgain)
        assert x['team'].min()>=-1e-10
        assert own.shape==(2,n)
        assert teamgain>=selfgain.mean()*.5-1e-10
        z=np.abs(d.sum(1))-np.abs(d[:,0]-d[:,1])
        assert np.isclose(selfgain.mean()-teamgain,25*min(z.clip(0).mean(),(-z).clip(0).mean()))
        a=rng.integers(-3,4,size=n)
        delta=rng.uniform(-1,1,size=n)
        direct=(np.sign(a[idx[:,0]]-a[idx[:,1]])*(delta[idx[:,0]]-delta[idx[:,1]])).mean()
        assert np.isclose(positions(a)@delta,direct)
    print('explicit offers',1000)


if __name__=='__main__':
    compare_orders()
    pairs()
