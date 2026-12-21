"""P7-C008. Can effort alone teach a committee the reference of a guide?"""
import sys
import numpy as np
from pathlib import Path
from numba import njit, prange, set_num_threads
from scipy.optimize import linear_sum_assignment
from evidence import child, table, grade, stamp

BUDGETS=np.array([1,4,16,64,128])


@njit(cache=True)
def trials(seed, dictionary, budgets):
    n=len(dictionary)
    np.random.seed(seed)
    result=np.zeros((len(budgets),2,n,n))
    score=np.zeros((2,n,n))
    ranks=np.zeros((n,n),np.int32)
    first=np.zeros(n,np.int32)
    expected=(n-.5)*(n+1.)/2+n/2.
    idx=0
    for t in range(n*budgets[-1]):
        # One new ordering per letter, not per proposal.
        for h in range(n):
            for k in range(n):
                j=np.random.randint(0,k+1)
                ranks[h,k]=ranks[h,j]
                ranks[h,j]=k+1
        # The clerk, privately, tests rows up to the first failure.
        repaired=np.random.randint(2)
        checks=n*repaired
        for i in range(n-repaired):
            h=np.random.randint(n)
            checks+=ranks[h,dictionary[h]]
        # The learner receives only total effort. Full centered ranks or
        # first-column membership are crossed with the very same feedback.
        y=checks-expected
        for h in range(n):
            for k in range(n):
                r=ranks[h,k]
                score[0,h,k]+=y*(r-.5*(n+1))
                if r==1:
                    score[1,h,k]-=y
        if t+1==n*budgets[idx]:
            result[idx]=score
            idx+=1
    return result


@njit(parallel=True,cache=True)
def run_batch(seeds,truth,budgets):
    W,n=truth.shape
    out=np.empty((W,len(budgets),2,n,n))
    for w in prange(W):
        out[w]=trials(seeds[w],truth[w],budgets)
    return out


def train(keys,n,budgets=BUDGETS):
    truth=np.array([np.random.default_rng(child(k,n,910)).permutation(n) for k in keys])
    scores=run_batch(np.array([child(k,n,911) for k in keys]),truth,budgets)
    found=np.stack([linear_sum_assignment(-a)[1] for a in scores.reshape(-1,n,n)])
    return truth,found.reshape(len(keys),len(budgets),2,n)


def work_cases(root, n, k, truth, amount, validation):
    g=np.random.default_rng(child(root,n,k,922,int(validation)))
    # A common population of applications and scan order.
    count=k-g.integers(0,2,size=amount)
    order=np.argsort(g.random((amount,n)),axis=1)
    good=order<count[:,None]
    used=(np.cumsum(good,1)<k)&(np.cumsum(~good,1)<n-k+1)
    used=np.concatenate([np.ones((amount,1),bool),used[:,:-1]],axis=1)
    assert np.all(((used&good).sum(1)==k)==(count==k))
    letters=g.integers(n,size=good.shape)
    # Draw actual checking times by their conditional laws: rank of
    # a unique defect is uniform or, after a bad first try, 2,...,n.
    ordinary=g.integers(1,n+1,size=good.shape)
    fallback=g.integers(2,n+1,size=good.shape)
    def effort(visits):
        return (np.where(good,n,visits)*used).sum(1).mean()/n**2
    blind=effort(ordinary)
    def saving(dictionary):
        hit=(dictionary[letters]==truth[letters])
        return blind-effort(np.where(hit,1,fallback))
    return saving,blind


def evaluation(keys,n,truth,found):
    records={}
    for w,key in enumerate(keys):
        other=np.random.default_rng(child(key,n,927)).permutation(n)
        switch=np.random.default_rng(child(key,n,928)).permutation(n)
        for label,k in [('any',1),('half',n//2),('high',7*n//8)]:
            valid,_=work_cases(key,n,k,truth[w],128,True)
            value,blind=work_cases(key,n,k,truth[w],384,False)
            for item,d in [('whole',found[w,3,0]),('first',found[w,3,1]),
                           ('random',other),('known',truth[w])]:
                preview=valid(d); buy=preview>.12
                gross=value(d); net=float(buy)*(gross-.12)
                # New permutation of the *true* meanings relative to the
                # old predictions. Relabel the predictions instead, giving
                # identical matches on every realized letter.
                after=float(buy)*(value(switch[d])-.12)
                records.setdefault((label,item),[]).append(
                    [preview, float(buy), blind, gross, net, after])
    return {k:np.array(v) for k,v in records.items()}


def main(dest,keys):
    set_num_threads(6)
    learning=[]; transfer=[]; tests=[]
    for n in (32,64):
        truth,found=train(keys,n)
        hit=found==truth[:,None,None]
        stamp(dest,'guide_'+str(n),truth=truth,found=found)
        for b,scale in enumerate(BUDGETS):
            for i,how in enumerate(['whole','first']):
                mask=hit[:,b,i]
                learning.append(dict(size=n,blocks=len(keys),per=scale,cases=scale*n,
                                     method=how,entries=mask.mean(),entire=mask.all(-1).mean()))
        tests.append(('exact_'+str(n),hit[:,3,0].all(-1),'>',.85,True))
        x=evaluation(keys,n,truth,found)
        for (label,item),z in x.items():
            row=dict(size=n,blocks=len(keys),threshold=label,code=item)
            row.update(zip(('preview','buy','blind','gross','net','new_language'),z.mean(0)))
            transfer.append(row)
        print('size',n,'ready',flush=True)
    for b in (2,4):
        diff=hit[:,b].mean(-1)
        tests.append(('gain_'+str(BUDGETS[b]),diff[:,0]-diff[:,1],'>',.45 if b==2 else .40))
    a,b,c=[x[k,'whole'] for k in ('any','half','high')]
    tests.extend([('any_net',a[:,4],'>',.18), ('half_net',b[:,4],'>',.06),
                  ('first_gain',a[:,4]-x['any','first'][:,4],'>',.15),
                  ('any_keep',a[:,1],'>',.85,True), ('half_keep',b[:,1],'>',.85,True),
                  ('high_keep',c[:,1],'<',.15,True), ('high_gross',c[:,3],'>',.025),
                  ('switch',-a[:,5],'>',.07), ('random_keep',x['any','random'][:,1],'<',.15,True)])
    table(dest,'guide',learning)
    table(dest,'guide_transfer',transfer)
    grade(dest,'guide_tests',tests,keys)


if __name__=='__main__':
    main(Path(sys.argv[1]),np.arange(int(sys.argv[2]),int(sys.argv[2])+int(sys.argv[3])))
