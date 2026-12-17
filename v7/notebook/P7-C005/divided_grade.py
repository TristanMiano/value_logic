"""Which payments survive a direct intervention on forecast accuracy?"""
from collections import defaultdict
from divided import *
from book import grade,table
from deeds_read import utility
from scipy.special import ndtr

IDS=tuple(range(701,813))
ACT=.8
PRICE=.01
ACC=.005
TEST=224


def load(work,n,ids=IDS):
    rows=[]
    for i in ids:
        with np.load(work/'divided'/str(n)/f'{i}.npz') as f:
            assert tuple(f['rules'])==NAMES
            rows.append([f[h] for h in ('weights','rates','fitness')])
    return tuple(map(np.stack,zip(*rows)))


def elections(w,age,c=PRICE,acc=ACC):
    permit=w[...,-1]
    forecast=ACT*w[...,1]
    extra=ACT*w[...,K+1]*permit
    pay=forecast+extra
    factual=np.abs(forecast)<acc
    forward=(pay>c)&(extra>c)&factual
    down=(-pay>c)&(-extra>c)&factual
    # Independence across residual mutations conditional on the expressed
    # sum, also when some ancestors had no permission to use their residual
    spread=ACT*STEP*np.sqrt(age/2)
    if age:
        bid=ACT*(w[...,K+1]+w[...,K+3])*.5
        prob=ndtr((bid-c)/spread)*permit
        dual=ndtr((bid-np.maximum(c,c-forecast))/spread)*permit*factual
    else:
        prob=dual=np.zeros_like(extra)
    z=dict(enable=permit,book=forecast,error=np.abs(forecast),fair=factual,
           bid=pay,bonus=extra,raw=pay>c,precise=extra>c,other=extra<-c,
           measured=forward,reverse=down,left=forward|down,
           wrong=(pay>c)&(extra<=c),appears=(pay<=c)&(extra>c),
           protected=(pay>c)&(extra>c),pred=prob,mixed=dual,
           charge=np.minimum(np.abs(pay),SALARY)**2/(4*SALARY))
    return {k:x.mean(-1) for k,x in z.items()}


def office(w,draw,g,design):
    ext,p,mode,both,certificate=design
    # A discretionary hire drawn from an independent new market. Integrate
    # over salary, keeping all the other attributes of the decision fixed.
    f,y,_,live,total=sample(g,draw,ext,1.,certificate)
    assert live.min()==1
    a=w[:,:K]@f[:,1].T
    bonus=(w[:,K:2*K]@f[:,1].T)*w[:,[-1]]
    target=y[:,1]
    assert np.allclose(target,total) if ext==0 else True
    top=utility(total,total)
    base=utility(0.,total)
    def harm(b):
        return (top-utility(b,total)).mean()
    # Also price the same officer's decisions when paid only for accurate
    # private forecasts or when the client benefit is explicitly supplied.
    def award(b):
        return ((b+.13).clip(0,.26)/.26*(total-target)).mean()
    return dict(error=np.mean((a-target)**2),lost=harm(a+bonus),
            missing=harm(a),informed=harm(target+bonus),proper=harm(target),
            shares=award(a+bonus)-award(a),impact=harm(a)-harm(a+bonus),
            earned=(utility(a+bonus,total)-base).mean(),maximal=(top-base).mean())


def examine(work,n,ids=IDS):
    w,v,fit=load(work,n,ids)
    funds=defaultdict(list)
    for r,i in enumerate(ids):
        details=defaultdict(list)
        for j in (0,1):
            draw=np.random.default_rng([87184,n,i,j]).random((TEST,7))
            for b,design in enumerate(DESIGN):
                y=office(w[r,j,b,-1],draw,v[r,1,j,:,0],design)
                for k,val in y.items():
                    details[k].append(val)
        for k,z in details.items():
            funds[k].append(np.reshape(z,(2,len(NAMES))).mean(0))
    return w,v,fit,{k:np.stack(u) for k,u in funds.items()}


def report(n,w,v,f,market,tests,out):
    def more(label,q,cut=0.):
        tests.append((f'{n}_'+label,q,'>',cut))
    def below(label,q,cut=0.):
        tests.append((f'{n}_'+label,q,'<',cut))
    def close(label,q,cut):
        more(label+'_low',q,-cut)
        below(label+'_high',q,cut)
    q=w[:,:,:,-1]
    u=elections(q,G)
    d=elections(q,G,acc=.001)
    averages={k:v.mean(1) for k,v in u.items()}
    def get(key,label):
        return averages[key][:,NAMES.index(label)]
    def live(key,label):
        return market[key][:,NAMES.index(label)]
    for j,name in enumerate(NAMES):
        x=w[:,:,j]
        fit=f[:,:,j]
        for a,t in enumerate(SAVE):
            z=elections(x[:,:,a],t)
            out['growth'].append(dict(n=n,rule=name,generation=t,
               **{k:p.mean() for k,p in z.items()}))
        for b,pay in enumerate(fit.transpose(2,0,1,3)):
            out['income'].append(dict(n=n,rule=name,end=16*(b+1),net=pay[...,0].mean(),
                       service=pay[...,1].mean(),mse=pay[...,2].mean()))
        out['market'].append(dict(n=n,rule=name,**{k:p[:,j].mean() for k,p in market.items()}))
        out['votes'].append(dict(n=n,rule=name,**{k:p[:,j].mean() for k,p in averages.items()},
             narrow=d['measured'][:,:,j].mean(),
             both=np.prod(u['measured'][:,:,j],axis=1).mean(),
             sd=averages['measured'][:,j].std(ddof=1)))
        for price in (.002,.005,.01,.02,.04):
            for bound in (.001,.005,.01):
                z=elections(q[:,:,j],G,price,bound)
                out['sweep'].append(dict(n=n,rule=name,price=price,accuracy=bound,
                        **{k:y.mean() for k,y in z.items()}))
    for side in (0,1):
        for j in range(3):
            out['benefits'].append(dict(n=n,side=side,what=('seat','tactic','forced')[j],
                first=v[:,0,side,:,j].mean(),second=v[:,1,side,:,j].mean()))
    a,b='public','common'
    more('yes',get('enable',a),.5)
    below('no',get('enable',b),.12)
    more('different',get('enable',a)-get('enable',b),.45)
    more('rise',get('measured',a)-get('measured',b),.10)
    more('often',get('measured',a),.15)
    more('live',live('impact',a),.00007)
    more('informed',live('proper',a)-live('informed',a),.00005)
    below('unneeded',live('impact',b))
    more('tied_external',live('lost','public_tied')-live('lost',a))
    more('tied_common',live('lost',b)-live('lost','common_tied'))
    a,b='public_fixed','common_fixed'
    more('high',get('measured',a),.25)
    more('citizen',get('measured',a)-get('measured',b),.10)
    more('better_forecast',get('error','public_unseen')-get('error',a),.006)
    more('more_votes',get('measured',a)-get('measured','public_unseen'))
    more('few_examples',get('measured',a)-get('measured','public_rare'),.06)
    more('half',get('measured',a)-get('measured','public_split'),.22)
    more('retained',live('impact','public_split'),.0001)
    more('informed_benefit',live('lost',a)-live('lost','transparent'),.0002)
    more('informed_bonus',get('bonus',a)-get('bonus','transparent'),.006)
    more('tight',d['measured'].mean(1)[:,NAMES.index(a)],.035)
    for k in (a,b,'transparent'):
        close('estimated_'+k,get('measured',k)-get('mixed',k),.11)
    more('neutral',get('left',b),.30)
    below('voluntary',get('left','common'),.06)
    more('distribution',live('shares',a),.0004)
    more('strong',get('bonus',a))


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        report(n,*examine(work,n),tests,out)
    assert len(tests)==60
    for label,q in out.items():
        table(work,'split_'+label,q)
    grade(work,'split_tests',tests,IDS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
