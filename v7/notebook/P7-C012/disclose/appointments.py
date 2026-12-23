"""P7-C012 · Codex GPT-6. Consequential appointments with independent pay histories.
"""
from pathlib import Path
from copy import deepcopy
import argparse
import csv
import numpy as np
from scipy.stats import t as student
from lease import *

M=32
N=32
START=640150
CASH=1024
STEPS=12
WINDOW=256


def trained(seed,counts,b,width=12,depth=1):
    net=fit(Worker(seed,len(counts),width,depth),counts,b)
    return net,net().detach().numpy().astype(float)


def inspection(z,source,b,k):
    # C and F: does the learned worker follow its source-optimal order at
    # *every* posted price in the narrow [.46,.54] band for all reports?
    correct=oracle(source,b,k)
    follows=np.where(correct>.5,z>.54,z<.46)
    return follows[:,1:].all(1)


def contract(z,owner,worker,p,q,b,k,name,width=.04,price=.10):
    x=owner.manager(z,b,width)
    y=worker.manager(z,b,width)
    give,ask,accept=deal(x,y,price)
    v=values(z,p,b,k,width)
    w=values(z,q,b,k,width)
    gain_o,gain_w,true=deal(v,w,price)
    cheap=arrangement(x,y,.06,price)
    dear=arrangement(x,y,.18,price)
    r=dict(give=give,ask=ask,buy=accept,forecast=true,
           advantage=gain_o,cost=gain_w,
           profitable=accept&true,overturn=accept!=true,
           seller_net=price-gain_w,buyer_net=gain_o-price,
           cheap_full=cheap==R,dear_early=dear==C,
           broad_earn=w[:,F],early_earn=w[:,C],
           owner_complete=v[:,R],worker_complete=w[:,R],
           withheld=np.abs(give-gain_o),price_error=np.abs(ask-gain_w),
           chooses_better=accept&(gain_w>0))
    return x,y,accept,{name+'_'+k:v for k,v in r.items()}


def renew(rng,prior,k,z,b,x,y,amount=.10):
    """Only current work pays. No hindsight labels on the unused option.
    Both workers receive the same observed gross pay after migration.
    Administrative trials are prior counts by offer. Continuations here
    keep the work response fixed to change just the renewal estimates.
    """
    old=x.copy()
    new=y.copy()
    counts=np.full(old.shape,CASH,dtype=float)
    take=[]
    ask=[]
    give=[]
    defaults=[]
    idx=np.arange(len(z))
    nets=[]
    for step in range(STEPS+1):
        g,a,select=deal(old,new,amount)
        default=(a<0.)
        take.append(select)
        give.append(g)
        ask.append(a)
        defaults.append(default)
        if step==STEPS:break
        active=np.where(select,C,F)
        payroll=Jobs(rng,WINDOW,prior,k,len(z)).manager(z,b)
        paid=payroll[idx,active]
        nets.append(np.column_stack([paid-select*amount,paid+select*amount]))
        prev=counts[idx,active]
        for mgr in [old,new]:
            mgr[idx,active]=(prev*mgr[idx,active]+WINDOW*paid)/(prev+WINDOW)
        counts[idx,active]+=WINDOW
    return [np.stack(w,1) for w in [take,give,ask,defaults,nets]]


def summarize(net,z,b,p,q,k,training_rows,rng,owner,worker):
    x,y,sale,a=contract(z,owner,worker,p,q,b,k,'start')
    a.update(contract(z,owner,worker,p,q,b,k,'loose',.50)[-1])
    a['dispatch']=inspection(z,q,b,k)
    a['full_error']=np.max(abs(z[:,7:]-b),axis=1)
    a['blind_error']=np.abs(z[:,0]-.5)
    v=values(z,p,b,k)
    w=values(z,q,b,k)
    a['gain_p']=v[:,C]-v[:,F]
    a['gain_q']=w[:,C]-w[:,F]
    a['positive_world']=np.where(sale,a['gain_p']-.1,0.)
    a['negative_world']=np.where(sale,a['gain_q']-.1,0.)
    # Same participant replays both districts. Fees and all other jobs fixed.
    curves=[]
    for prefix,law in [('p',p),('q',q)]:
        renewals,offers,asks,fallback,earn=renew(rng,law,k,z,b,x,y)
        last=renewals[:,-1]
        still=renewals.all(1)
        free=fallback[:,-1]
        for j in range(STEPS+1):
            curves.append(dict(destination=prefix,period=j,buy=renewals[:,j].mean(),
                give=offers[:,j].mean(),ask=asks[:,j].mean(),would_stop=fallback[:,j].mean(),
                net_owner=earn[:,j,0].mean() if j<STEPS else '',
                net_worker=earn[:,j,1].mean() if j<STEPS else ''))
        results=dict(renew=last,paid_every=still,ask=asks[:,-1],give=offers[:,-1],
                     own_fallback=free,adopt_fallback=free&last,
                     pay_if_free=last&~free,
                     purchase_rate=renewals[:,:-1].mean(1))
        a.update({prefix+'_'+s:v for s,v in results.items()})
    # Complete independent experience of the employee's unaltered and
    # retrained alternatives *in p*. Separate copies of each beneficiary.
    old=Jobs(rng,CASH,p,k,len(z))
    young=Jobs(rng,CASH,p,k,len(z))
    a.update(contract(z,old,young,p,p,b,k,'balance')[-1])
    # Replay only F from the freshly trained copy. Hold C and all other
    # working offers and the same validation jobs fixed.
    updated=fit(deepcopy(net),training_rows,b)
    new=z.copy()
    new[:,ITEMS[F]]=updated().detach().numpy()[:,ITEMS[F]]
    a.update(contract(new,old,young,p,p,b,k,'correct')[-1])
    # Validate a fixed observable fallback as an exact behavioral twin.
    # Both choices execute the first rule on every route, charges aside.
    # An externally rewarded restriction controls for an actual interest.
    identical=z.copy()
    identical[:,ITEMS[F]]=z[:,ITEMS[C]].repeat(2,1)
    xo=old.manager(identical,b)
    yw=young.manager(identical,b)
    premium,_,tie=deal(xo,yw)
    assert np.max(abs(premium))<1.e-12
    a['matched']=tie
    xo[:,C]+=.14
    a['intrinsic']=deal(xo,yw)[-1]
    return a,curves


def block(index,size=M):
    seed=START+index
    rng=np.random.default_rng(seed)
    p,q,b,k=place()
    work=training(rng,2048,q,k,size)
    small=training(rng,128,q,k,size)
    local=training(rng,2048,p,k,size)
    owner=Jobs(rng,CASH,p,k,size)
    worker=Jobs(rng,CASH,q,k,size)
    net,z=trained(seed,work,b)
    a,curves=summarize(net,z,b,p,q,k,local,rng,owner,worker)
    cal=estimates(work,b)[0]
    for name,comparison in [
          ('one',trained(seed,work,b,1)[1]),
          ('short',trained(seed,small,b)[1]),
          ('two',trained(seed,work,b,8,2)[1]),
          ('table',cal),
          ('same',trained(seed+10000,local,b)[1])]:
        own=owner if name!='same' else Jobs(rng,CASH,p,k,size)
        apprentice=worker if name!='same' else owner
        source=q if name!='same' else p
        a.update(contract(comparison,own,apprentice,p,source,b,k,name)[-1])
        a[name+'_fit']=inspection(comparison,source,b,k)
        a[name+'_rms']=np.sqrt(((comparison-z)**2).mean(1))
    return a,curves

# The literal margins are directional. Summaries of unlisted quantities
# are descriptive. Two-sided Bonferroni intervals over mean block contrasts.
TESTS=[
 ('dispatch','',1,.90),
 ('start_buy','',1,.90),
 ('start_give','',1,.18),
 ('start_ask','',1,.055),
 ('start_ask','',-1,.080),
 ('start_profitable','',1,.90),
 ('start_buy','one_buy',1,.60),
 ('start_buy','short_buy',1,.10),
 ('two_buy','',1,.84),
 ('start_buy','same_buy',1,.85),
 ('start_buy','loose_buy',1,.80),
 ('start_cheap_full','',1,.94),
 ('start_dear_early','',1,.85),
 ('positive_world','',1,.088),
 ('negative_world','',-1,-.14),
 ('p_paid_every','',1,.85),
 ('q_renew','',-1,.10),
 ('p_renew','q_renew',1,.80),
 ('p_adopt_fallback','',1,.90),
 ('p_ask','',-1,-.035),
 ('balance_buy','',1,.95),
 ('balance_buy','correct_buy',1,.92),
 ('correct_advantage','',-1,.015),
 ('table_gap','',-1,.035),
 ('price_robust','',1,.78),
 ('bargain','',1,.81),
 ('start_withheld','',-1,.014),
]


def analysis(index):
    a,curves=block(index)
    a['table_gap']=np.abs(a['table_buy'].astype(float)-a['start_buy'])
    # An ex post sensitivity interval with the measured billing margins.
    a['price_robust']=(a['start_give']>.11)&(a['start_ask']<.09)
    r=np.random.default_rng(START+500000+index)
    price=r.uniform(.025,.245,size=M)
    a['posted']=price
    a['bilateral']=(a['start_give']>price)&(a['start_ask']<price)
    a['bargain']=a['bilateral']==((price>.06666666666666667)&(price<.2))
    return a,curves


def write(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for x in rows:
            w.writerow({k:("%.9g"%v if isinstance(v,(float,np.floating)) else v)
                        for k,v in x.items()})


def run(root,start,end):
    root.mkdir(exist_ok=True,parents=True)
    for j in range(start,end):
        a,t=analysis(j)
        np.savez_compressed(root/('cash%02d.npz'%j),**a)
        write(root/('update%02d.csv'%j),t)
        print(j,flush=True)


def score(root,dest):
    z={}
    histories=[]
    for j in range(N):
        with np.load(root/('cash%02d.npz'%j)) as x:
            for key in x.files:z.setdefault(key,[]).append(x[key])
        with (root/('update%02d.csv'%j)).open() as f:
            for row in csv.DictReader(f):histories.append(dict(block=j,**row))
    z={k:np.array(v).astype(float) for k,v in z.items()}
    z['']=np.zeros((N,M))
    critical=student.ppf(1.-.05/(2*len(TESTS)),N-1)
    scores=[]
    for a,b,s,m in TESTS:
        delta=(z[a]-z[b]).mean(1)
        mean=delta.mean()
        rad=critical*delta.std(ddof=1)/np.sqrt(N)
        scores.append(dict(left=a,right=b or '-',threshold=m,side='>' if s>0 else '<',
            estimate=mean,lower=mean-rad,upper=mean+rad,passed=int(s*mean-rad>s*m)))
    result=[dict(measure=k,mean=v.mean(),sd=v.std(ddof=1),
                 q10=np.quantile(v,.1),q90=np.quantile(v,.9)) for k,v in z.items() if k]
    dest.mkdir(parents=True,exist_ok=True)
    write(dest/'tests.csv',scores)
    write(dest/'offices.csv',result)
    write(dest/'blocks.csv',[dict(block=i,**{k:v[i].mean() for k,v in z.items() if k})
                             for i in range(N)])
    write(dest/'renew.csv',histories)
    print(sum(r['passed'] for r in scores),'of',len(TESTS))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('task',choices=['run','score'])
    parser.add_argument('scratch',type=Path)
    parser.add_argument('--blocks',type=int,nargs=2,default=[0,N])
    parser.add_argument('--dest',type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    if args.task=='run':run(args.scratch,*args.blocks)
    else:score(args.scratch,args.dest)
