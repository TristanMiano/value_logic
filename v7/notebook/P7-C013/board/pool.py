"""Can a committee stabilize a lesson? Does dissent reveal where to check?"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[v]='1'
import argparse
from pathlib import Path
import concurrent.futures
import numpy as np
import archive as A
from field import save,table,one_bound
from league import generate
from school import ENROLL,EXAM,FIT,TASKS,fingerprint
import teacher as T
from aggregate import group,means,reliability

WIDTH=64
COUNT=4
BUDGET=102
S=len(T.SCHOOLS)
PIECES=(8,26)
SYLLABUS=T.SCHOOLS.index('cover')


def reader(h,bits,tasks):
    c=T.ridge(h[:,:ENROLL],bits[:ENROLL],tasks[:ENROLL])
    pred=h[:,ENROLL:]@c[:,None]
    return pred,T.choose(pred,bits[ENROLL:])


def audit(h,acts,committee,votes,v,y):
    """Rank cases before consulting exact play. Uniform price, fixed budget by job."""
    legal=(v!=0)[None,:,:,None]
    masked=np.where(legal,h,-np.inf)
    best=np.max(masked,axis=2)
    before=T.play(acts,y)
    regret=y.max(1)-before
    assert np.all(regret>=0)
    near=np.partition(masked,-2,axis=2)[:,:,-2]-best
    weak=(h*T.blocks(v)[None,:,:,None]).sum(2)-best
    different=1-(votes==acts[None]).mean(0)
    spread=np.max(committee,0)-np.min(committee,0)
    spread=np.where(legal,spread,-np.inf).max(2)
    # Variation in levels need not affect rankings. Another score is
    # the average gain predicted by each voter's own alternative move.
    member_max=np.where(legal[None],committee,-np.inf).max(3)
    at_choice=np.take_along_axis(committee,acts[None,:,:,None,:],axis=3)[:,:,:,0,:]
    alternative=(member_max-at_choice).mean(0)
    assert np.all(alternative>=-1e-6)
    units={}
    for name,rank in [('tie',near),('weak',weak),('disagree',different),
                      ('spread',spread),('alternate',alternative),('ideal',regret)]:
        picks=np.argsort(-rank,axis=1,kind='stable')[:,:BUDGET]
        gained=np.take_along_axis(regret,picks,axis=1).sum((1,2))
        units[name]=gained/regret.sum((1,2))
    units['loss']=regret.mean((1,2))
    return units


def trial(q):
    n,i,path=q
    def key(k,b=n):
        return int(np.random.SeedSequence([113245,b,i,k]).generate_state(1)[0])
    mass=[]
    def draw(fh,size,rows,left,k,style=0):
        u,_,z,x,t=generate(size,rows,left,key(k,size),style)
        if n==size:
            fingerprint(u,fh)
            mass.append(t.sum((0,1)))
        return x,z
    with open(path,'wb') as fp:
        disc=draw(fp,8,1024,6,80)[1]
        greedy,_=A.select(disc,5)
        rr=np.random.default_rng(key(82,8))
        random=[A.ORDERS[j] for j in rr.choice(120,10,replace=False)]
        courses=T.curricula(greedy,random)
        draws=[draw(fp,n,ENROLL,7,84),draw(fp,n,EXAM//2,7,85,1),
               draw(fp,n,EXAM//2,7,86,-1)]
        x,words=[np.concatenate(z) for z in zip(*draws)]
        tasks=A.read(words,TASKS)
        v,y=words[ENROLL:],tasks[ENROLL:]
        raw=x[:ENROLL][words[:ENROLL]!=0]
        r=(x-raw.mean(0))/raw.std(0).clip(.01)
        rawgain=float(T.total(reader(r[None],words,tasks)[1],y,v)[0])
        results=[]
        summaries=[]
        for committee in range(2):
            layers=[]
            for z in range(COUNT):
                a=z+committee*COUNT
                features,bits=draw(fp,n,FIT,6,a)
                model=T.Trained(features,bits,courses,key(a+20),key(a+40),WIDTH)
                layers.append(model.read(x)[:2])
            out=[]
            for k in (0,1):
                h=[z[k] for z in layers]
                # Average the four unnormalized feature kernels.
                total=np.concatenate(h,axis=-1)
                pred,acts=reader(total,words,tasks)
                out.append((total[:,ENROLL:],acts))
                pred0,votes=map(np.stack,zip(*(reader(z,words,tasks) for z in h)))
                if k==1:
                    seen=audit(pred,acts,pred0,votes,v,y)
                    seen['benefit']=T.total(acts,y,v)
                    seen['single']=T.total(votes,y,v).mean(0)
                    for j,name in enumerate(T.SCHOOLS):
                        summaries.append(dict(n=n,i=i,teacher=name,committee=committee,
                                              raw=rawgain,**{tag:float(z[j]) for tag,z in seen.items()}))
                out.append((h[0][:,ENROLL:],votes[0]))
            results.append(out)
    stable=[]
    for j,((a,b),(c,d)) in enumerate(zip(*results)):
        vals=T.stable(a,c,b,d,v,y)
        for k,name in enumerate(T.SCHOOLS):
            stable.append(dict(n=n,i=i,w=WIDTH,teacher=name,layer=1+j//2,
                               change_type='pooled' if j%2==0 else 'individual',
                               **{tag:float(z[k]) for tag,z in vals.items()}))
    print(n,i,'ok',flush=True)
    return stable,summaries,np.sum(mass,0)


def combine(rows,out):
    hist=sum((r[0] for r in rows),[])
    reviews=sum((r[1] for r in rows),[])
    print('Nodes, terminals',np.sum([r[2] for r in rows],0))
    save(out/'pool_stability.csv',reliability(hist))
    report=[]
    for (n,t),data in group(reviews,['n','teacher']).items():
        report.append(dict(n=n,teacher=t,**{k:v for k,v in means(data).items()
                                            if k not in ('n','i','committee')}))
    save(out/'pool.csv',report)
    tests=[]
    units=[]
    for (n,i),data in group(reviews,['n','i']).items():
        win,cover,blank=[means([r for r in data if r['teacher']==tag])
                         for tag in ('win','cover','blank')]
        pairs=[r for r in hist if r['n']==n and r['i']==i and
               r['teacher']=='cover' and r['layer']==2]
        a,b=sorted(pairs,key=lambda r:r['change_type'])
        assert a['change_type']=='individual' and b['change_type']=='pooled'
        effects=[
            ('cover vs raw',cover['benefit']-cover['raw'],.01),
            ('cover vs win',cover['benefit']-win['benefit'],.01),
            ('cover vs blank',cover['benefit']-blank['benefit'],.01),
            ('cover vs individual',cover['benefit']-cover['single'],.001),
            ('disagreement reduction',a['exposed']-b['exposed'],.035),
            ('reward change reduction',a['realized']-b['realized'],.015),
            ('disagreement above random',cover['disagree']-BUDGET/EXAM,.015),
            ('predicted regret vs tie',cover['alternate']-cover['tie'],.01),
            ('predicted regret vs disagreement',cover['alternate']-cover['disagree'],.0)]
        units.append(dict(n=n,i=i,**{k:v for k,v,g in effects}))
    for n in PIECES:
        for name,_,g in effects:
            x=[r[name] for r in units if r['n']==n]
            lo,hi=one_bound(x,.025/(2*len(effects)),False)
            tests.append(dict(n=n,name=name,average=np.mean(x),low=lo,high=hi,
                              threshold=g,clears=int(lo>g)))
    table(out/'pool_blocks.csv',units)
    save(out/'pool_checks.csv',tests)
    print(sum(t['clears'] for t in tests),'of',len(tests))


def run():
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--out',type=Path,default=Path(__file__).parent/'tables')
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--pilot',action='store_true')
    args=p.parse_args()
    args.scratch.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    orders=range(1,3) if args.pilot else range(3040,3104)
    todo=[(n,i,args.scratch/f'prefix{n}_{i}.bin') for i in orders for n in PIECES]
    with concurrent.futures.ProcessPoolExecutor(args.workers) as pool:
        rows=list(pool.map(trial,todo))
    keys=np.concatenate([np.fromfile(path,dtype='V16') for _,_,path in todo])
    print('Prefix duplicates',len(keys)-len(np.unique(keys)),'of',len(keys))
    combine(rows,args.out)


if __name__=='__main__':
    run()
