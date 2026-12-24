"""Would more calls to an adviser both entrench it and finance replacing it?"""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[v]='1'
from pathlib import Path
import argparse
import time
import numpy as np
from league import generate
from field import WIN,LOST,table,save,one_bound
from archive import read,reward,scores,covered,implications,ORDERS

# Order pairs and their exact opposite. U ordinary, T a scrambling.
U=(0,1,2,3,4)
T=(2,0,4,1,3)
R=(0,3,2,1,4)
PAIRS=[U,T,R]+[o for o in ORDERS if o < o[::-1] and o not in (U,T,R)]
assert len(PAIRS)==60 and len(set(PAIRS))==60
RANKS=np.array([[WIN,LOST]]+[[reward(u),reward(u[::-1])] for u in PAIRS],np.float32)
QUESTIONS=tuple(range(1,31))
NAMES=['coarse','order','scramble','inside']
BUYS=np.array([0,8,32,128,512])
FEES=(.01,.48,None)
DAYS=np.array([1,16,128,4096,65536])
COVER=[tuple((i+t)%5 for t in (0,1,3,2,4)) for i in range(5)]
assert covered(COVER+[u[::-1] for u in COVER])==set(QUESTIONS)


def known():
    """Certified binary answers from observed grades. No test labels needed."""
    force=np.full((len(RANKS),25,30),np.nan)
    for j,rules in enumerate(RANKS):
        for ix in range(25):
            reports=np.array(divmod(ix,5))/4
            yes=np.zeros(30,bool)
            no=np.zeros(30,bool)
            for u,v in zip(rules,reports):
                for threshold in set(u):
                    w=sum(1<<i for i,x in enumerate(u) if x>=threshold)
                    if v>=threshold:
                        yes |= np.bitwise_and(QUESTIONS,w)==w
                    else:
                        no |= np.bitwise_and(QUESTIONS,w)==QUESTIONS
            force[j,ix,yes]=1
            force[j,ix,no]=0
    return force


CERT=known()


def public(u):
    grades=np.rint(scores(u,RANKS.reshape(-1,5))*4).astype(np.int32)
    cell=5*grades[:,::2]+grades[:,1::2]
    return cell


def cases(u):
    values,counts=np.unique(u[u!=0],return_counts=True)
    ids=public(values)
    target=np.c_[np.ones(len(values)),read(values,QUESTIONS)]
    # Aggregate all 30 yes counts and total cases by pair and grades.
    rows=np.zeros((len(RANKS),25,31))
    for j in range(len(RANKS)):
        np.add.at(rows[j],ids[:,j],counts[:,None]*target)
    return rows


def ledger(r):
    z=np.zeros((len(RANKS),25,31))
    parts=[z]
    for a,b in zip(BUYS,BUYS[1:]):
        parts.append(parts[-1]+cases(r[a:b]))
    return np.stack(parts)


def price(fit,test,trace=False):
    # fit is bank x pair x 25 cells x (count and 30 tasks)
    n=test[...,0:1]
    wins=test[...,1:]
    denom=n.sum((-1,-2))*30
    assert (denom==denom[0]).all()
    p=(fit[...,1:]+.5)/(fit[...,0:1]+1)
    p=np.where(np.isfinite(CERT),CERT,p)
    mistakes=np.where(p>.5,n-wins,wins)
    results=[]
    for c in FEES:
        if c is None:
            uncertainty=np.minimum(p,1-p)
            query=(n*2*uncertainty).sum((-1,-2))/denom
            error=(mistakes*(1-2*uncertainty)).sum((-1,-2))/denom
            cost=(n*uncertainty**2).sum((-1,-2))/denom+error
            square=(wins*(1-p)**2+(n-wins)*p**2).sum((-1,-2))/denom
            assert np.allclose(cost,square)
            results.append(np.stack((cost,query,error)) if trace else cost)
            continue
        inquire=np.minimum(p,1-p)>=c
        query=(n*inquire).sum((-1,-2))/denom
        error=(mistakes*(~inquire)).sum((-1,-2))/denom
        cost=c*query+error
        results.append(np.stack((cost,query,error)) if trace else cost)
    return np.array(results)


def choose(forecast,truth,menu,indices,fee):
    # Shape: inspection-price x bank x pair, shared across purchase horizons.
    f=forecast[fee][np.ix_(indices,menu)]
    t=truth[fee][np.ix_(indices,menu)]
    fees=np.where(np.array(menu)==0,0.,1.)[None,:]
    setup=fees+BUYS[indices,None]
    total=f[None]+setup[None]/DAYS[:,None,None]
    actual=t[None]+setup[None]/DAYS[:,None,None]
    h,v=np.unravel_index(total.reshape(len(DAYS),-1).argmin(1),f.shape)
    realized=actual[np.arange(len(DAYS)),h,v]
    best=actual.min((1,2))
    return np.array(menu)[v],BUYS[indices][h],realized,realized-best


def environment(seed,n,terms,style=0):
    a,b,p,_,t=generate(n,terms,6,seed,style)
    return p,t.sum((0,1)),a


def trial(n,block,history=4,exams=2048,hashfile=None):
    def seed(x):
        return int(np.random.SeedSequence([757301,n,block,x]).generate_state(1)[0])
    bank=[]
    cost=[]
    data=[]
    cases_count=np.zeros(2,np.int64)
    for j in range(history):
        u,z,x=environment(seed(j),n,1024)
        train,test=u[:512],u[512:]
        a=ledger(train)
        b=cases(test)
        bank.append(a[-1]+b)
        cost.append(price(a,b))
        data.append(x)
        cases_count+=z
    forecast=np.mean(cost,0)
    combined=np.sum(bank,axis=0)
    # A customer with access to complete historical records forecasts
    # the value of that service by training on all but each cohort.
    raw_estimate=np.mean([price((combined-b)[None],b) for b in bank],axis=0)
    trial,z,x=environment(seed(100),n,512+exams)
    data.append(x)
    cases_count+=z
    train,test=trial[:512],trial[512:]
    current=ledger(train)
    checks=cases(test)
    inspect=price(current,checks,True)
    actual=inspect[:,0]
    prior=price(combined[None],checks)
    # Exposure to changes of the prefix policy.
    changed,z,x=environment(seed(101),n,exams//2,1)
    data.append(x)
    cases_count+=z
    different=price(current,cases(changed))
    if hashfile is not None:
        import hashlib
        with hashfile.open('wb') as fh:
            for array in data:
                views=[np.rot90(array,k,(1,2)) for k in range(4)]
                views+=[z[:,::-1] for z in views]
                for k in range(len(array)):
                    canon=min(z[k].tobytes() for z in views)
                    fh.write(hashlib.blake2b(canon,digest_size=16).digest())
    record=dict(n=n,block=block,nodes=cases_count[0],terminal=cases_count[1])
    for j,u in enumerate((U,T)):
        yes,no=implications(test,covered([u,u[::-1]]))
        valid=test!=0
        unknown=np.bitwise_count(~(yes[valid]|no[valid])).mean()/30
        assert np.allclose(inspect[:,1,0,j+1],unknown) and np.all(inspect[:,2,0,j+1]==0)
    for f,name in enumerate(('low','high','uniform')):
        index=np.arange(len(BUYS))
        modes={'trial':[0,1,2], 'all':list(range(len(RANKS)))}
        for label,menu in modes.items():
            picked,bought,charge,regret=choose(forecast,actual,menu,index,f)
            old,untrained,_,_=choose(forecast,actual,menu,np.array([0]),f)
            assert np.all(untrained==0)
            free=raw_estimate[f,0,menu][None,:]+(np.asarray(menu)[None,:]!=0)/DAYS[:,None]
            winner=np.asarray(menu)[free.argmin(1)]
            prefix=name+label
            for j,period in enumerate(DAYS):
                z=prefix+str(period)
                record[z+'choice']=picked[j]
                record[z+'buy']=bought[j]
                record[z+'cost']=charge[j]
                record[z+'regret']=regret[j]
                record[z+'unlearned']=int(old[j]==1)
                record[z+'incumbent']=int(picked[j]==1)
                record[z+'alternative']=int(picked[j]>1)
                record[z+'raw']=int(winner[j]==1)
                record[z+'rawcost']=prior[f,0,winner[j]]+int(winner[j]!=0)/period
                record[z+'tension']=int(charge[j]>5/period)
                # Remaining with a physical order reader trained optimally
                # in hindsight for that period costs at least this much.
                control=np.min(actual[f,:,1]+(1+BUYS)/period)
                record[z+'delta']=control-charge[j]
            record[prefix+'path']=int(picked[0]==0 and picked[1]==1 and picked[-1]>1)
        for k,who in enumerate(NAMES):
            for j,length in enumerate(BUYS):
                z=name+who+str(length)
                record[z]=actual[f,j,k]
                record[z+'probe']=inspect[f,1,j,k]
                record[z+'error']=inspect[f,2,j,k]
                record[z+'prefix']=different[f,j,k]
        # Optimal realized risk over the 60 complementary pairs,
        # separately without or with records. Excludes setup cost.
        for j in (0,-1):
            score=actual[f,j,1:]
            record[name+'best'+str(j)]=score.min()
            record[name+'position'+str(j)]=1+int((score<score[0]-1e-12).sum())
    # New recipients of the answer face the same cell-specific uncertainty.
    # Aggregate equilibrium probabilities using the finite deployment roster.
    for j,name in enumerate(NAMES):
        mass=checks[j,:,0:1]
        mask=~np.isfinite(CERT[j])
        n=sum(mass).item()*30
        theta=checks[j,:,1:]/np.maximum(1,mass)
        common=theta*(1-theta)
        w=mask*mass
        denominator=w.sum()
        assert denominator>0
        old=(2*common*w).sum()/denominator
        gain=(common*(1-2*theta)**2*w).sum()/denominator
        assert gain>0
        record[name+'unresolved']=denominator/n
        record[name+'old']=old
        record[name+'switch']=(common*w).sum()/denominator
        record[name+'gain']=gain
        record[name+'threshold']=2*(.48-old)/gain
        # A three-vote rule under each possible correct answer.
        maj=theta**3+3*(1-theta)*theta**2
        rate=(w*(maj*(1-theta)+(1-maj)*theta)).sum()/denominator
        assert abs(old-gain-rate)<1e-10
    return record
def dates(row):
    return {'n':row['n'],'block':row['block'],
            **{k:v for k,v in row.items() if k.endswith(('path','threshold','gain','old'))}}


def summarize(rows,out):
    contrast=[]
    units=[]
    markets=[]
    mechanisms=[]
    revisions=[]
    for n in (8,26):
        d=[x for x in rows if x['n']==n]
        m={k:np.array([r[k] for r in d],float) for k in d[0]}
        def avg(prefix,names):
            return {k:m[prefix+k].mean() for k in names}
        for f in ('low','high','uniform'):
            for label in ('trial','all'):
                for ncall in DAYS:
                    z=f+label+str(ncall)
                    markets.append(dict(n=n,fee=f,menu=label,uses=ncall,
                                        **avg(z,('incumbent','alternative','buy','cost','regret',
                                                 'unlearned','raw','rawcost','tension','delta'))))
            for j in NAMES:
                for b in BUYS:
                    z=f+j+str(b)
                    mechanisms.append(dict(n=n,fee=f,teacher=j,sample=b,mean=m[z].mean(),
                                           **avg(z,('probe','error','prefix'))))
        for j in NAMES:
            revisions.append(dict(n=n,teacher=j,**avg(j,('unresolved','old','switch',
                                                           'gain','threshold'))))
        tests=[
            ('informed long shift',m['highallpath'],.77 if n==8 else .55,True),
            ('cheap inspection preserves',m['lowall65536incumbent'],.78,True),
            ('no records preserves',m['highall65536unlearned'],.78,True),
            ('order early advantage',m['highscramble0']-m['highorder0'],.10,False),
            ('cheap order advantage',m['lowscramble512']-m['loworder512'],.001,False),
            ('rate for revised orders',m['ordergain'],.02,False),
            ('revision threshold below 15',15-m['orderthreshold'],1.,False),
            ('scramble threshold above 15',m['scramblethreshold']-15,2.,False),
            ('extra capacity resolves',m['highall128tension'],.8,True)]
        if n==8:
            tests.extend([
                ('trial switch',m['hightrialpath'],.78,True),
                ('scramble late advantage',m['highorder512']-m['highscramble512'],.002,False),
                ('larger menu economic gain',m['highall65536delta'],.001,False),
                ('trial economic gain',m['hightrial65536delta'],.001,False)])
        else:
            tests.append(('weak late advantage',
                          .0015-(m['highorder512']-m['highscramble512']),0,False))
        for name,x,gate,exact in tests:
            lo,hi=one_bound(x,.025/23,exact)
            contrast.append(dict(n=n,name=name,exact=int(exact),gate=gate,value=x.mean(),
                                 low=lo,high=hi,clears=int(lo>gate)))
        for x in d:
            k=dates(x)
            for name in ('hightrial','highall','lowall','uniformall'):
                for j in (16,65536):
                    for item in ('choice','buy','delta'):
                        z=name+str(j)+item
                        k[z]=x[z]
            for key in ('highorder0','highscramble0','highorder512','highscramble512',
                        'loworder512','lowscramble512','highall128tension','highall65536unlearned'):
                k[key]=x[key]
            units.append(k)
    assert len(contrast)==23
    save(out/'uses_checks.csv',contrast)
    save(out/'uses_market.csv',markets)
    save(out/'uses_rates.csv',mechanisms)
    save(out/'revision.csv',revisions)
    table(out/'uses_blocks.csv',units)
    print(sum(t['clears'] for t in contrast),'of',len(contrast),'tests')
    print('Nodes',sum(x['nodes'] for x in rows),'terminals',sum(x['terminal'] for x in rows))


def sample(entry):
    n,i,filename=entry
    result=trial(n,i,hashfile=filename)
    if i%8==0:
        print('done',n,i,flush=True)
    return result


def run():
    import concurrent.futures
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--out',type=Path,default=Path(__file__).parent/'tables')
    p.add_argument('--workers',type=int,default=1)
    p.add_argument('--pilot', action='store_true')
    args=p.parse_args()
    args.scratch.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    indices=range(2) if args.pilot else range(880,944)
    todo=[(n,i,args.scratch/f'uses{n}_{i}.bin') for i in indices for n in (8,26)]
    if args.workers==1:
        results=list(map(sample,todo))
    else:
        with concurrent.futures.ProcessPoolExecutor(args.workers) as pool:
            results=list(pool.map(sample,todo))
    keys=np.concatenate([np.fromfile(k,dtype='V16') for _,_,k in todo])
    print('Prefix duplicates',len(keys)-len(np.unique(keys)),'of',len(keys))
    summarize(results,args.out)


if __name__=='__main__':
    run()
