"""Binary preference only. No effort measurement reaches the learner."""
import sys
from pathlib import Path
import numpy as np
from numba import njit, prange, set_num_threads
from scipy.optimize import linear_sum_assignment
from evidence import child, grade, table, stamp
from guide import work_cases

BUDGETS=np.array([4,16,32,64,128,256])
NOISE=np.array([0.,.10,.25,.50])


@njit(cache=True)
def preference(a,b,letters,dictionary,coin):
    expense=0
    for letter in letters:
        pos=dictionary[letter]
        expense+=a[letter,pos]-b[letter,pos]
    if expense==0:
        return coin
    return 1 if expense>0 else -1


@njit(cache=True)
def trials(seed,truth,budgets,noise):
    np.random.seed(seed)
    n=len(truth)
    output=np.empty((len(budgets),len(noise),n,n),np.int32)
    scores=np.zeros((len(noise),n,n),np.int32)
    pair=np.zeros((2,n,n),np.int32)
    idx=0
    for i in range(n*budgets[-1]):
        for p in range(2):
            for h in range(n):
                for k in range(n):
                    j=np.random.randint(k+1)
                    pair[p,h,k]=pair[p,h,j]
                    pair[p,h,j]=k+1
        # If one row is sound, both procedures perform n checks in
        # it. No contribution to the sign. All other letters are iid.
        letters=np.random.randint(0,n,n-np.random.randint(2))
        y=preference(pair[0],pair[1],letters,truth,2*np.random.randint(2)-1)
        u=np.random.random()
        for j in range(len(noise)):
            seen=y if u>=noise[j] else -y
            for h in range(n):
                for k in range(n):
                    scores[j,h,k]+=seen*(pair[0,h,k]-pair[1,h,k])
        if i+1==n*budgets[idx]:
            output[idx]=scores
            idx+=1
    return output


@njit(parallel=True,cache=True)
def estimates(seeds,truth,budgets,noise):
    m,n=truth.shape
    output=np.empty((m,len(budgets),len(noise),n,n),np.int32)
    for i in prange(m):
        output[i]=trials(seeds[i],truth[i],budgets,noise)
    return output


def main(out,roots):
    set_num_threads(6)
    tests=[]; units=[]; keep=[]
    for n in (32,64):
        truth=np.array([np.random.default_rng(child(k,n,951)).permutation(n) for k in roots])
        seeds=np.array([child(k,n,953) for k in roots])
        scores=estimates(seeds,truth,BUDGETS,NOISE)
        learned=np.stack([linear_sum_assignment(-m)[1] for m in scores.reshape(-1,n,n)])
        learned=learned.reshape(len(roots),len(BUDGETS),len(NOISE),n)
        mask=learned==truth[:,None,None,:]
        fraction=mask.mean(-1); whole=mask.all(-1)
        stamp(out,"duel_"+str(n),truth=truth,choice=learned)
        for i,per in enumerate(BUDGETS):
            for j,noise in enumerate(NOISE):
                units.append(dict(size=n,per=per,pairs=n*per,noise=noise,blocks=len(roots),
                            fraction=fraction[:,i,j].mean(),whole=whole[:,i,j].mean()))
        tests.append(('recover_'+str(n),whole[:,4,0],'>',.75,True))
        for name,k in [('any',1),('half',n//2),('high',7*n//8)]:
            saved=[]
            for w,key in enumerate(roots):
                val,_=work_cases(key,n,k,truth[w],128,True)
                test,_=work_cases(key,n,k,truth[w],384,False)
                def stats(d):
                    buy=val(d)>.12
                    gross=test(d)
                    return [float(buy),gross,float(buy)*(gross-.12)]
                saved.append([stats(d) for d in learned[w,4]])
            v=np.array(saved)
            for j,p in enumerate(NOISE):
                x=v[:,j,:].mean(0)
                keep.append(dict(size=n,rule=name,noise=p,blocks=len(roots),buy=x[0],gross=x[1],net=x[2]))
            if n==64 and name=='any':
                market=v
        print(n,'done',flush=True)
    table(out,'duel',units)
    table(out,'duel_transfer',keep)
    tests.extend([('practice',fraction[:,5,2]-fraction[:,2,2],'>',.25),
            ('reliability',fraction[:,2,0]-fraction[:,2,2],'>',.35),
            ('fair',fraction[:,4,3],'<',.04),
            ('keep',market[:,0,0],'>',.80,True),
            ('net',market[:,0,2],'>',.16),
            ('reject',market[:,3,0],'<',.15,True),
            ('scale',fraction[:,3,0]-fraction[:,5,2],'<',.10)])
    answer=grade(out,'duel_tests',tests,roots)
    print('Scale check also requires lower > -.1:',answer[-1]['lower'])


if __name__=='__main__':
    start,total=map(int,sys.argv[2:4])
    main(Path(sys.argv[1]),np.arange(start,start+total))
