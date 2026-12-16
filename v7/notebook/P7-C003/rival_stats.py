"""When publishers vote to appoint each other. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from measure import table,contrasts
from report_stats import pair,gap
from retire_stats import KEYS,TRUTH

N=128
B=np.tile([1,-1],N)
R=np.arange(2*N)
CASH=.02*B[:,None]*KEYS[None,:]
COST=.001
SCALE=.05


def full(heads,policy):
    prop=gap(policy).clip(-SCALE,SCALE)
    use=(prop+SCALE)/(2*SCALE)
    rebate=(SCALE**2-prop**2)/(4*SCALE)
    result={k:(use*gap(estimate)+rebate).mean((1,2)) for k,estimate in heads.items()}
    result['quality']=.5+.5*(use*(TRUTH[:,None]-TRUTH[None,:])).mean((1,2))
    return result


def fetch(folder,j):
    with np.load(folder/'delegates'/f'dialect_{j}.npz') as z:
        y=np.where(B[:,None,None]==1,z['pos1024'],z['neg1024'])
        return y[:,:,0],y[:,:,1]


def pairvote(row,accept,tag):
    ok=accept.reshape(-1,2).all(1)
    both=np.repeat(ok,2)
    q=row['quality']
    return dict(price=row['manager'].mean(),accept=accept.mean(),
             pairs=ok.mean(),expense=(both*(COST-row['cash'])).mean(),
             accuracy=(both*q).mean(),gain=(both*(row[tag]-COST)).mean(),
             potential=q.mean(),loss=(COST-row['cash']).mean(),
             cuts=(accept&(row['cash']<0)).mean(),
             veto=((~accept)&(row['manager']>COST)).mean(),
             both=ok,effect=both*q)


def trials(heads,candidate,g,source,j):
    # Independently priced examples of the candidate's actions. Both
    # courses' consequences can be valued by using the same offer.
    logs=[]
    actual=g[source]['manager']
    accurate=g[source]['quality']
    gold=(actual>COST).reshape(N,2).all(1)
    best=(gold*pair(actual-COST)).mean()
    for size in [4,16,64,256]:
        rng=np.random.default_rng([37833,size])
        records=[]
        for _ in range(48):
            i=rng.integers(36,size=(2*N,size))
            l=rng.integers(36,size=(2*N,size))
            bill=rng.uniform(-SCALE,SCALE,size=(2*N,size))
            v=lambda x:x[R[:,None],i]-x[R[:,None],l]
            accept=(v(candidate)>bill).astype(float)-(v(CASH)>bill)
            priced=accept*(v(heads['manager'])-bill)
            take=(priced.mean(1)>COST).reshape(N,2).all(1)
            records.append([take.mean(),(take&~gold).mean(),(~take&gold).mean(),
                      (take*pair(actual-COST)).mean(),(take*pair(accurate)).mean(),
                      (take*pair(COST-g[source]['cash'])).mean()])
        share,error,miss,net,q,loss=np.mean(records,0)
        logs.append(dict(job=j,selected=source,size=size,draws=len(records),share=share,
                  error=error,miss=miss,gain=net,full=best,effect=q,loss=loss))
    return logs


def run(folder):
    rows=[]
    tests={}
    finite=[]
    for j,wrong in [(4,13),(5,13),(13,4),(0,12),(1,12),(12,0)]:
        a,b=fetch(folder,j)
        v=fetch(folder,wrong)[0]
        # Row 'opposite' is a reversed grouped candidate for mixed jobs.
        # The primary causal comparison uses j=4 and matched j=13.
        rival=a[R^1]
        pool=.5*(a+rival)
        assert np.array_equal(pool[::2],pool[1::2])
        heads=dict(manager=a,cash=CASH,forecast=b)
        # Accuracy rule scores signed correctness only.
        options=dict(rival=rival,common=pool,opposite=v[R^1],
                     neutral=np.zeros_like(a),own=a,cash=CASH,
                     accuracy=np.tile(TRUTH,(2*N,1))*.8,
                     random=np.where((np.random.default_rng(389370).random((2*N,1))>.5),
                                     rival,v[R^1]))
        comp={key:full(heads,y) for key,y in options.items()}
        assert np.allclose(comp['cash']['quality'],.5)
        for k in heads:
            if k in comp:
                assert all(np.all(comp[k][k]>=t[k]-1.e-12) for t in comp.values())
        for baseline in ('cash','neutral','own','accuracy'):
            for who in heads:
                ref=comp[baseline]
                g={tag:{field:s-ref[field] for field,s in q.items()}
                                   for tag,q in comp.items()}
                for tag in ('rival','common','opposite','neutral','accuracy','own','random'):
                    accept=g[tag][who]>COST
                    d=pairvote(g[tag],accept,who)
                    kind=dict(job=j,free=baseline,judge=who,selected=tag)
                    rows.append(dict(**kind,**{k:s for k,s in d.items() if np.isscalar(s)}))
                    if baseline=='cash':
                        tests[j,who,tag]=(accept,d['both'],d['effect'])
                        if who=='manager' and tag in ['rival','common'] and j in (4,5,0,1):
                            finite+=trials(heads,options[tag],g,tag,j)
    side=lambda j,h,t:tests[j,h,t]
    a,ok,x=side(4,'manager','rival')
    contrasts(folder,'rival_tests',[
      ('two',ok,'>',.15),('pool',side(4,'manager','common')[1],'>',.5),
      ('trade',ok.astype(float)-side(5,'manager','rival')[1],'>',.15),
      ('authority',pair(a.astype(float)-side(4,'forecast','rival')[0]),'>',.20),
      ('opponent',pair(a.astype(float)-side(4,'manager','opposite')[0]),'>',.20),
      ('benefit',pair(x),'>',.02)])
    table(folder,'rival_votes',rows)
    table(folder,'rival_examples',finite)


if __name__=='__main__':
    run(Path(sys.argv[1]))
