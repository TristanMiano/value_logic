"""Selection on expected costs and on individually realized seasons."""
from court import *
from scipy.stats import beta as beta_dist, t as t_dist
import sys


M=96
G=536
WINDOW=64
D=24
TEMP=24.
U=.24
TARGETS=(248589,799986)
STARTS=(0,267525,557195)


@njit
def stats(g,t,gate):
    a,d,p,q,v,z=rates(g,gate)
    if p+q:
        r=1-(p+q)/8.
        u=q/(p+q)
        u+=(.5-u)*(1-r**t)/(t*(1-r))
    else:
        u=.5
    return ((a*u+d*(1-u))/24,(p*u+q*(1-u))/8,(v*u+z*(1-u))/8)


@njit
def play(g,t,gate):
    # No prior clues. All inputs other than e,b are lost between the two uses.
    e=np.random.randint(2)
    b=np.random.randint(2)
    loss=0.
    for day in range(t):
        s=np.random.randint(2)
        y=np.random.randint(2)
        l=np.random.random()
        h=np.random.random()
        m=bid(g,e,b,s)&gate
        if m==1 or (m==3 and l<h):
            loss+=l
            b=b^1
        elif m!=0:
            loss+=h
            e=e^1
        b=y^orientation(g,e,b)
        loss+=b!=(y^s)
    return loss/t


@njit
def generations(start,late,early,jump,actual,t,clamp,keys,founders,mut,cut):
    # Early 0 and late 0 mean equal transmission of open rules.
    # Early 4 means neutral parental sampling (drift) instead.
    n=len(keys)
    raw=np.zeros((n,G,8))
    final=np.empty((n,M),np.int32)
    for trial in range(n):
        np.random.seed(900000+int(keys[trial]))
        old=founders[trial].copy()
        new=np.empty_like(old)
        if start>0:
            old[:]=start
        probs=np.empty(M)
        for day in range(G):
            env=early if day<D else late
            gate=1 if clamp else (3 if env==0 or env==4 else env)
            total=0.
            for i in range(M):
                g=old[i]
                loss,p,w=stats(g,t,gate)
                value=play(g,t,gate) if actual else loss
                total+=np.exp(-TEMP*value) if env not in (0,4) else 1.
                probs[i]=total
                raw[trial,day,0]+=loss
                raw[trial,day,1]+=p
                raw[trial,day,2]+=w
                raw[trial,day,3]+=g in TARGETS
                pairing=(g&3)+((g>>10)&3)*4
                raw[trial,day,4]+=pairing in (6,9)
                raw[trial,day,5]+=g==TARGETS[0]
                raw[trial,day,6]+=value
                raw[trial,day,7]+=finite(g,t,3)
            if day==G-1:
                break
            for i in range(M):
                v=cut[trial,day,i]*total
                a=0
                b=M-1
                while a<b:
                    j=(a+b)//2
                    if probs[j]>v:
                        b=j
                    else:
                        a=j+1
                mask=mut[trial,day,i]
                if jump and np.random.random()<.02:
                    if jump==1:
                        mask=(1<<np.random.randint(20))^(1<<np.random.randint(20))
                    if jump==2:
                        mask=np.random.randint(1024)<<(10*np.random.randint(2))
                new[i]=old[i if env==0 else a]^mask
            old,new=new,old
        final[trial]=old
    return raw/M,final


def bank(keys):
    # Reproduce founders and exogenous draws from a per-world stream.
    def one(k):
        gen=np.random.default_rng(int(k))
        return gen.integers(N,size=M,dtype=np.int32),np.where(
            gen.random((G-1,M))<U,1<<gen.integers(20,size=(G-1,M)),0
        ).astype(np.int32),gen.random((G-1,M))
    return [np.stack(x) for x in zip(*(one(k) for k in keys))]


def arms():
    # name, start, late, early, large changes, sampled seasons, days
    yield 'neutral',0,0,0,0,False,64
    yield 'neutral_W',0,0,0,0,False,64
    yield 'random',0,3,3,0,False,64
    yield 'only_W',0,1,1,0,False,64
    yield 'only_E',0,2,2,0,False,64
    yield 'worker',1,3,3,0,False,64
    yield 'editor',2,3,3,0,False,64
    yield 'worker_reset',1,3,3,0,False,1
    yield 'editor_reset',2,3,3,0,False,1
    yield 'suspend',2,3,1,0,False,64
    yield 'keep_E',2,3,2,0,False,64
    yield 'equal',2,3,0,0,False,64
    yield 'drift',2,3,4,0,False,64
    yield 'double',2,3,3,1,False,64
    yield 'renew',2,3,3,2,False,64
    yield 'suspend_reset',2,3,1,0,False,1
    yield 'actual_editor',2,3,3,0,True,64
    yield 'actual_suspend',2,3,1,0,True,64


def summary(keys,actual=True):
    rows=[]
    curves=[]
    aggregate=[]
    sample=bank(keys)
    states={}
    for name,start,late,early,jump,realized,t in arms():
        if realized and not actual:
            continue
        raw,final=generations(STARTS[start],late,early,jump,realized,t,
                              name=='neutral_W',keys,*sample)
        # Average daily impacts over the last 64 generations separately from
        # total losses (which include any cost of the first 24).
        last=raw[:,-WINDOW:].mean(1)
        cum=raw[:,:,0].mean(1)
        desc=dict(cost=last[:,0],editor=last[:,1],worker=last[:,2],
                  optimal=last[:,3],relation=last[:,4],first=last[:,5],
                  realized=last[:,6],open_cost=last[:,7],life=cum,
                  early=raw[:,:D,0].mean(1),observed=raw[:,:,6].mean(1),
                  majority=last[:,3]>.5,established=last[:,4]>.8)
        states[name]=desc
        print(name,*[f'{desc[z].mean():.4f}' for z in
                   ['cost','editor','worker','optimal','relation','life','majority','established']],flush=True)
        for i,k in enumerate(keys):
            rows.append(dict(key=int(k),arm=name,**{v:float(x[i]) for v,x in desc.items()}))
        aggregate.append(dict(arm=name,**{v:x.mean() for v,x in desc.items()}))
        for day in [0,8,16,23,24,32,48,64,96,128,192,256,384,535]:
            x=raw[:,day].mean(0)
            curves.append(dict(arm=name,generation=day,cost=x[0],editor=x[1],worker=x[2],
                               optimal=x[3],relation=x[4],first=x[5],realized=x[6],open_cost=x[7]))
    return states,rows,aggregate,curves


def tests(s):
    a,b,c,d=[s[z] for z in ('random','worker','editor','suspend')]
    fresh,baseline=s['actual_suspend'],s['actual_editor']
    loss='cost'
    majority='majority'
    return [
        ('joint_over_W',s['only_W'][loss]-a[loss],.035,False),
        ('joint_over_E',s['only_E'][loss]-a[loss],.035,False),
        ('neutral_advantage',s['neutral'][loss]-s['neutral_W'][loss],.035,False),
        ('both_majority',a[majority],.65,True),
        ('worker_majority',b[majority],.53,True),
        ('editor_minority',~c[majority],.85,True),
        ('reverse_worker',s['worker_reset'][loss]-b[loss],.035,False),
        ('reverse_editor',.01-np.abs(s['editor_reset'][loss]-c[loss]),.0,False),
        ('suspend_majority',d[majority],.65,True),
        ('initial_loss',d['early']-c['early'],.025,False),
        ('overall_better',c['life']-d['life'],.03,False),
        ('over_W_ban',s['keep_E'][loss]-d[loss],.04,False),
        ('over_equal',s['equal'][loss]-d[loss],.025,False),
        ('over_drift',s['drift'][loss]-d[loss],.025,False),
        ('over_double',s['double'][loss]-d[loss],.025,False),
        ('over_renew',s['renew'][loss]-d[loss],.025,False),
        ('suspend_resets',s['suspend_reset'][loss]-d[loss],.008,False),
        ('shrink_edit',c['editor']-d['editor'],.15,False),
        ('revive_edits',d['editor'],.20,False),
        ('sample_majority',fresh[majority],.55,True),
        ('sample_gains',baseline['observed']-fresh['observed'],.025,False),
        ('sample_end',baseline[loss]-fresh[loss],.035,False),
    ]


def grade(checks):
    records=[]
    alpha=.025/len(checks)
    for name,x,target,boolean in checks:
        n=len(x)
        if boolean:
            p=x.sum()
            lo=beta_dist.ppf(alpha,p,n+1-p) if p else 0
            hi=beta_dist.ppf(1-alpha,p+1,n-p) if p<n else 1.
        else:
            gap=x.std(ddof=1)/np.sqrt(n)*t_dist.ppf(1-alpha,n-1)
            lo,hi=x.mean()-gap,x.mean()+gap
        records.append(dict(test=name,n=n,mean=x.mean(),low=lo,high=hi,
                            target=target,method='exact' if boolean else 'paired_t',passed=int(lo>target)))
    return records


def run(out,start,n):
    states,rows,ag,c=summary(np.arange(start,start+n))
    table(out,'worlds',rows)
    table(out,'summary',ag)
    table(out,'time',c)
    table(out,'bounds',grade(tests(states)))


if __name__=='__main__':
    run(*[sys.argv[1],int(sys.argv[2]),int(sys.argv[3])])
