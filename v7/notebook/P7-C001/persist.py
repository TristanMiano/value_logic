"""Record-level lower bounds and paired continuations for a greedy receipt learner."""
import sys
from pathlib import Path
import numpy as np
from numba import njit
from paths import load,commit
from renew import BATCH,M,FEE,TIMES,CONTRACTS,avg,outcome,quantiles,seedkey
from contracts import save,interval
from market import select

TARGETS=[(512,0),(64,1),(64,2),(64,4)]
TAPES=8
LATER=4096


def panel(z):
    R=int(z["repeats"])
    return [np.repeat(z[k],R,axis=0).reshape(-1,M+1) for k in ("m","t")]


def preferred(stat,order,m,t):
    count,w=np.moveaxis(stat,-1,0)
    s=2*w-BATCH*count
    den=2+BATCH*count
    forecast=s/den
    k=commit(forecast-m[:,M:],order)
    active=k<M
    r=k.clip(max=M-1)
    x=np.maximum(m[:,M]+FEE,np.where(np.arange(M)==r[:,None],-10,forecast).max(1))
    margin=select(s,r)-select(den,r)*x
    d=select(m,r)-x
    stable=np.where(active,1-np.exp(-2*d.clip(0)*margin.clip(0)),1.)
    gain=select(m,k)-m[:,M]-active*FEE
    held=select(t,k)-t[:,M]-active*FEE
    regret=(m[:,:M].max(1)-m[:,M]-FEE).clip(0)-gain
    return dict(choice=k,paid=active,stable=stable,gain=gain,held=held,regret=regret,
                strong=stable>.99,permanent=stable*(regret>.01),
                locked=stable*regret,absorb=(~active)&(regret>.01))


def vary(a,b,rule):
    disagree=a["choice"]!=b["choice"]
    diff=a["choice"]==0
    favor=b["choice"]==0
    locked=disagree*(a["stable"]+b["stable"]-1.).clip(0)
    saved=dict(diverge=disagree,from_win=diff,to_win=favor,
               swing=favor.astype(float)-diff,held=b["held"]-a["held"],
               gain=b["gain"]-a["gain"],material=disagree&(np.abs(a["gain"]-b["gain"])>.01))
    if rule=="greedy":
        saved.update(permanent=locked,lasting_loss=locked*(np.abs(a["gain"]-b["gain"])>.01))
    return saved


def states(z):
    m,t=panel(z)
    B=int(z["size"])
    R=int(z["repeats"])
    for j in (0,2,3,4,5,6):
        option=preferred(z["counts"][:,j],z["order"],m,t)
        a=z["action"][:,TIMES[j]:]
        if len(a[0]):
            assert np.array_equal(a[:,0],option["choice"])
        still=(a==option["choice"][:,None]).all(-1)
        data=dict(still=still,breach=(option["strong"] & ~still),**option)
        def split(k):
            return {key:v.reshape(B,R,2)[:,k::2].reshape(-1) for key,v in option.items()}
        plus=vary(split(0),split(1),"greedy")
        metrics={key:v.reshape(B,-1).mean(-1) for key,v in data.items() if key!="choice"}
        for k in ("diverge","permanent","lasting_loss","material"):
            metrics["replay_"+k]=plus[k].reshape(B,-1).mean(-1)
        yield int(TIMES[j]),metrics


@njit
def run(value,schedule,cdf,inc,order,random,rate,days,forced,explore):
    """Rank by posterior mean, ties to known outside then a private order."""
    stored=value.copy()
    n=len(value)
    accepted=np.zeros(n,np.int64)
    repeated=np.zeros(n,np.int64)
    prize=np.zeros(n)
    for i in range(n):
        for j in range(random.shape[1]):
            subsidy=rate if j<days else 0.
            if j<days and forced:
                k=0
            elif explore and j%10==0:
                k=order[i,(j//10)%M]
            else:
                best=inc[i]+FEE
                k=M
                for u in range(M):
                    a=order[i,u]
                    estimate=avg(stored[i,a,1],stored[i,a,0])
                    if a==0:
                        estimate+=subsidy
                    if estimate>best:
                        best=estimate
                        k=a
            if k<M:
                stored[i,k,1]+=outcome(cdf[i,k],random[i,j])
                stored[i,k,0]+=1
                prize[i]+=schedule[i,k]-FEE-inc[i]
                if k==0:
                    if j<days:
                        accepted[i]+=1
                    else:
                        repeated[i]+=1
    return stored,accepted,repeated,prize


def assess(opt,world,cdf,order,draw,rule="greedy",price=0.,days=0,forced=False):
    m,t=world
    value,used,another,net=run(opt,m,cdf,m[:,-1],order,draw,price,days,
                               forced,rule!="greedy")
    state=preferred(value,order,m,t)
    state.update(tested=used,renew=another,surplus=net/len(draw[0]))
    return state


def earlier(z,key,origin=BATCH):
    assert origin==32
    m,t=panel(z)
    base=z["counts"][:,0]
    gen=np.random.default_rng(key)
    # One Bernoulli component is assigned either success or failure. Hold 31 fixed.
    wins=gen.binomial(origin-1,.5+.5*m[:,0])
    rcpt=gen.binomial(origin,.5+.5*m[:,:2])
    starts=[]
    for high in (0,1):
        a=base.copy()
        a[:,0,1]=wins+high
        starts.append(a)
    for source in (1,0):
        a=base.copy()
        a[:,source,0]+=1
        a[:,source,1]+=rcpt[:,source]
        starts.append(a)
    B=int(z["size"])
    N=len(base)
    cdf=quantiles(m)
    for rule in ("greedy","refresh"):
        results={}
        for r in range(TAPES):
            rng=np.random.default_rng([int(key.entropy[1]),765425,11,r])
            # The same potential outcomes by date for the paired intervention.
            draw=rng.random((N,LATER))
            out=[assess(a,(m,t),cdf,z["order"],draw,rule) for a in starts]
            for j,label in ((0,"coin"),(2,"extra")):
                v=vary(out[j],out[j+1],rule)
                v["earned"]=out[j+1]["surplus"]-out[j]["surplus"]
                if label not in results:
                    results[label]={k:[] for k in v}
                for k,x in v.items():
                    results[label][k].append(x)
        for label,r in results.items():
            v={k:np.mean(x,axis=0).reshape(B,-1).mean(1) for k,x in r.items()}
            yield rule,label,v


def intervention(z,key):
    B=int(z["size"])
    m,t=panel(z)
    s=z["counts"][:,4]
    init=preferred(s,z["order"],m,t)
    # Qualifying diagnosis: would switch from a frozen refusal to a useful offer.
    low=~init["paid"]
    good=(m[:,0]-m[:,M]-FEE>.01)
    eligible=low&good
    cdf=quantiles(m)
    gen=np.random.default_rng(key)
    draw=gen.random((len(m),LATER+1024))
    n=s[:,:,0]*BATCH
    total=s[:,:,1]*2-n
    x=np.maximum(m[:,M]+FEE,(total[:,1:]/(n[:,1:]+2)).max(-1))
    need=((n[:,0]+2)*x-total[:,0]).clip(0)
    drift=m[:,0]-x
    for forced,price,days in [(False,d,16) for d in (0.,.02,.1,.25,.5)]+[
            (True,0.,d) for d in (1,16,128,1024)]:
        z1=assess(s,(m,t),cdf,z["order"],draw[:,:days+LATER],
                  price=price,days=days,forced=forced)
        pay=FEE if forced else price
        lock=(z1["choice"]==0)*z1["stable"]
        # Standard fee paid by the sponsor on assigned blocks. In the
        # discount condition, pay only the actual bonus on requested batches.
        d=days*BATCH
        lower=1-np.exp(-((d*drift-need).clip(0)**2)/(2*d))
        fields=dict(any=z1["tested"]>0,access=z1["tested"]/days,
                    renew=z1["renew"]/LATER,adopt=z1["choice"]==0,
                    stay=z1["choice"]==init["choice"],
                    locked=lock,raw_gain=z1["gain"]-init["gain"],
                    held=z1["held"]-init["held"],mean_surplus=z1["surplus"],
                    bonus=z1["tested"]*pay/(days+LATER),
                    before=init["gain"],after=z1["gain"])
        for label,idx in [("all",np.ones(len(s),bool)),("declined",low),
                          ("qualified",eligible),("initial_other",init["choice"]==1)]:
            if not idx.any():
                continue
            row=dict(intervention="assigned" if forced else "bonus",extra=price,
                     duration=days,subset=label,count=int(idx.sum()),
                     groups=int(idx.reshape(B,-1).any(1).sum()),
                     guaranteed=lower[idx].mean() if forced and label=="qualified" else "NA")
            yield row | {k:v[idx].mean() for k,v in fields.items()}


def summary(table):
    obs={k:v.mean() for k,v in table.items()}
    return obs


def work(dest,game,n,i):
    z=load(dest,game,n,i,"greedy")
    context=dict(game=game,n=n,q=CONTRACTS[i][1],role=CONTRACTS[i][0])
    a=[dict(**context,day=t,**summary(obs)) for t,obs in states(z)]
    b=[]
    for rule,key,metrics in earlier(z,seedkey(game,101,791,n,i)):
        for m,v in metrics.items():
            lo,hi=interval(v,alpha=.05)
            b.append(dict(**context,rule=rule,arm=key,metric=m,mean=v.mean(),lo=lo,hi=hi))
    c=[dict(**context,**r) for r in intervention(z,seedkey(game,101,792,n,i))]
    for stem,rows in [("long",a),("forks",b),("interventions",c)]:
        save(dest/f"{stem}_{game}_{n}_{i}.csv",rows)
    print(context,flush=True)


def report(src,dest):
    import csv
    for stem in ("long","forks","interventions"):
        rows=[]
        for game in ("lines","count"):
            for n,i in TARGETS:
                with open(src/f"{stem}_{game}_{n}_{i}.csv",newline="") as f:
                    rows+=list(csv.DictReader(f))
        save(dest/(stem+".csv"),rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        work(Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]))
