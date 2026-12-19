"""Prospective production audit."""
import sys
from pathlib import Path
from works import (np, circle, scenarios, allprices, policy_solve, cut,
                   quotes, normalize, N, mark)
from quotes import technology, outcomes, identify, protection
from support import table, grade, meanrow


def independent_check(m):
    p,l=circle(m)
    j=np.arange(len(m))%N
    w=cut(m,j)
    vnew,cur=circle(w)
    fixed=scenarios(m,j)
    direct,niter=allprices(w,p,l)
    assert abs(fixed-direct).max()<1e-6
    # Updating the common multiplier restores exact equivalence.
    varying=policy_solve(w,p,cur)
    assert abs(mark(varying)-mark(vnew)[:,None]).max()<1e-7
    assert cur.min()>1 and (cur<l).all()
    # Distinctive residual at the protected shop only.
    ratio=quotes(w[:,None],fixed[:,1:]).max(-1)/fixed[:,1:]
    gap=l[:,None,None]-ratio
    assert abs(gap*(1-np.eye(N))).max()<1e-8
    assert np.min(np.diagonal(gap,axis1=1,axis2=2))>0
    print('independent price recalculations',niter.max(),flush=True)


def segment(j):
    keys=np.arange(64000+j,64000+j+32)
    r={}
    for n in (8,32,256,2048):
        true,m,known=technology(keys,n)
        r['base',n,'none','none']=outcomes(keys,true,m)
        for tag,vals in identify(keys,m,known).items():
            r['infer',n,*tag]=vals
        if n==256:
            independent_check(m)
            for b,vals in protection(keys,m).items():
                r['beta' if b!='all' else 'joint',n,b,'none']=vals
    return keys,r


def summary(work):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=4) as pool:
        samples=list(pool.map(segment,range(0,256,32)))
    keys=np.concatenate([k for k,_ in samples])
    tables={}
    merged={}
    for tag,ref in samples[0][1].items():
        name,n,design,res=tag
        row={k:np.concatenate([block[tag][k] for _,block in samples]) for k in ref}
        tables.setdefault(name,[]).append(meanrow(row,trials=n,condition=design,quotes=res))
        merged[tag]=row
    for name,rows in tables.items():
        table(work,'works_'+name,rows)
    return keys,merged


def decisions(work,keys,m):
    def base(field,n=256):
        return m['base',n,'none','none'][field]
    def test(field='top',rule='central',n=256,res='standard'):
        return m['infer',n,rule,res][field]
    b=m['joint',256,'all','none']
    low=m['beta',256,'0.01','none']
    cases=[
        ('competent',base('gain'),'>',.95),
        ('more_than_yield',base('gain')-base('local'),'>',.20),
        ('sample_improvement',base('gain')-base('gain',8),'>',.05),
        ('converge',base('miss16'),'<',.02),
        ('early_gap',base('miss1')-base('miss16'),'>',.40),
        ('identify',test(),'>',.82),
        ('include_free',test('free'),'>',.65),
        ('choose_test',test()-test(rule='random'),'>',.05),
        ('better_than_price',test()-test(rule='price'),'>',.02),
        ('detailed_design',test(rule='design')-test(),'>',.02),
        ('new_shock',test('all_free')-test('predict'),'>',.03),
        ('technology',test(n=2048)-test(n=8),'>',.25),
        ('inversion',test(rule='random',n=8)-test(n=8),'>',.05),
        ('simple_repair',test('cheap',n=8)-test(n=8),'>',.12),
        ('shared_estimate',test('exact',n=8)-test(n=8),'>',.25),
        ('imperfect_sampling',test('exact')-test(),'>',.02),
        ('physical_early',b['initial'],'>',.86),
        ('late_ambiguity',b['initial']-b['late'],'>',.55),
        ('external',b['outside'],'>',.96),
        ('slow_recovery',low['gap64'],'>',.04),
        ('early_price_drops',low['gap1'],'>',.09)]
    grade(work,'works_tests',cases,keys)


if __name__=='__main__':
    path=Path(sys.argv[1])
    decisions(path,*summary(path))
