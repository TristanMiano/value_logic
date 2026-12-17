"""Check projections, relabeling, lack of look-ahead and the exact veto null."""
from itertools import product

import numpy as np

from beacon import (setup, evidence, WEEK, STUDY, CAL, AUDIT, FINAL, instructions,
                    ranks, teach_y, table_rules, center, LESSONS)
from switch import gate
from twins import twins, project
from silence import neutral


def forecasts(rng):
    for stations in (6,19,47):
        a=rng.normal(size=(100,stations))
        b=rng.normal(size=(100,stations))
        days=STUDY&(WEEK%2==0)
        cols,r=instructions(a,b,days,[13,301])
        m=center(a[days])
        n=center(b[days])
        n-=n.mean(1,keepdims=True)
        x,_,_=np.linalg.svd(m.T@n,full_matrices=False)
        assert np.isclose(abs(cols[:,LESSONS.index('cross')]@x[:,0]),1.)
        # Direct primal reduced rank ridge, independently of dual training
        coef=np.linalg.solve(m.T@m+4.*np.eye(stations),m.T@n)
        _,v=np.linalg.eigh(n.T@m@coef)
        left=coef@v[:,-1]
        assert np.isclose(abs(cols[:,LESSONS.index('transfer')]@left),np.linalg.norm(left))
        rows=table_rules(r,CAL,b)
        for j in range(len(LESSONS)):
            for i,s in enumerate([1,-1]):
                key=CAL&(r[:,j]==s)
                exp=ranks(b[key if key.any() else CAL].mean(0))
                assert np.allclose(exp,rows[j,i])
        raw=rng.integers(-1,2,(140,2,3*stations,5,5),dtype=np.int8)
        changed=raw.copy()
        changed[14*7:]=-raw[14*7:]
        key=[328,stations]
        x,bits,test,z,u=evidence(raw,key,'branch')
        fx,fb,fy,_,_=evidence(changed,key,'branch')
        for j in range(2):
            assert np.array_equal(bits[j][CAL],fb[j][CAL])
            assert np.allclose(table_rules(bits[j],CAL,test),table_rules(fb[j],CAL,fy))
        _,rb,_,_,_=evidence(raw,key,'partner')
        assert np.array_equal(rb,bits)
        assert np.array_equal(fy[FINAL],-test[FINAL])
    print('three direct teacher checks and future perturbations passed')


def counterfactual(rng):
    n=100
    f,g=rng.choice([-1,1],(2,n))
    t=rng.integers(-1,2,(n,7))
    for i in [0,1]:
        base=twins(t,f,g)
        old=teach_y(base,i)
        z=project(old,teach_y(base,1-i))
        assert np.array_equal(z[1],(old+teach_y(twins(t,f,-g),i))*.5)
        assert np.array_equal(z[2],(old+teach_y(twins(t,-f,g),i))*.5)
        both=np.mean([teach_y(twins(t,a*f,b*g),i) for a,b in product([1,-1],repeat=2)],0)
        assert np.array_equal(z[-1],both)
    for n in [2,4,6,8]:
        for _ in range(4):
            a,b=rng.integers(-8,9,(2,4,n))
            values=[]
            ps=[]
            for mask in map(np.array,product([False,True],repeat=n)):
                v=np.where(mask,a,b)
                ps.append(gate(v,np.where(mask,b,a)))
                values.append(v.sum(1).max())
            expected=(np.array(values)[None,:]>=np.array(values)[:,None]).mean(1)
            assert np.array_equal(ps,expected)
            assert np.mean(expected<=.05)<=.05
    for m in range(1,10):
        mu=np.mean([abs(sum(seq)) for seq in product([-1,1],repeat=m)])
        assert np.isclose(neutral(np.array([m,0]),m),mu*25/m)
    print('both counterfactual users, 16 full randomization supports and fair walks passed')


if __name__=='__main__':
    random=np.random.default_rng(81877)
    forecasts(random)
    counterfactual(random)
