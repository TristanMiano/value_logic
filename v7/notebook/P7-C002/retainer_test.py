"""Assess paid choice of teaching criterion from earlier validation income."""
from pathlib import Path
import sys
import numpy as np

from retainer import OPTIONS,COST,COMPARE,TEST,TRAIN,PRI,evidence
from school import save


def audit():
    # Generate feasible, arbitrary conditional means preserving the public
    # default. Check formula against interval integration in the two bands.
    rng=np.random.default_rng(764246)
    mean=PRI[np.arange(4000)%2,None,None]
    u=rng.random((len(mean),2,2))
    v=np.stack(((3*mean-u)/2,u),axis=-1)
    _,b=evidence(v,v)
    assert np.max(abs(b[0]-b[1]))<1e-12
    c=(np.arange(3000)+.5)/3000.
    gap=0.
    for i in range(120):
        for j in [0,1]:
            theta=v[i,j,(c>=.5).astype(int)]
            yes=np.maximum(0.,theta[:,1]-c)
            no=np.maximum(0.,theta[:,0]-c)
            direct=((yes+2*no)/3-np.maximum(0.,mean[i,0,0]-c)).mean()
            gap=max(gap,abs(b[1,i,j]-direct))
    assert gap<1.e-7
    print("Max pricing gap on 240 direct integrals",gap)


def extract(work,hidden):
    with np.load(work/f'retainer_market_{hidden}.npz') as d:
        paths=d['log'].astype(float)
        rates=d['rates']
        n=int(d['size'])*2
        total=len(rates)*n
        ix=np.arange(total)
        fee=np.array([0.,0.,COST,COST])[:,None]
        raw=paths[:,:,0].mean(0)
        net=raw-fee
        method=d['best']
        chosen=net[method,ix]
        assert np.array_equal(method,(d['observed']-fee).argmax(0))
        rec=(method>=2)
        same=np.repeat(rec[::2]==rec[1::2],2)
        both=np.repeat(rec[::2]&rec[1::2],2)
        pairchoice=np.repeat(method[::2]==method[1::2],2)
        best=net.max(0)
        supply=np.stack([net[i] for i in range(4)])
        income=supply[:2].max(0)
        square=supply[2:].max(0)
        trial=d['judge']
        fit=d['learn']
        a=paths[:,:,2]
        selected=a[:,method,ix]
        same_question=np.repeat(((selected[:,::2]==selected[:,1::2])&
            (selected[:,::2]<2)).mean(0),2)
        info=dict(learn=fit[0],fit_fees=fit[2],trials=trial[0],observed=trial[1],
                  test_fees=trial[2],charged=rec.astype(float)*COST,
                  accept=rec,same_goal=same,both=both,same_combination=pairchoice,
                  same_question=same_question,chosen=chosen,
                  chosen_cash=paths[:,:,1].mean(0)[method,ix]-rec*COST,
                  best=best,better_than_incumbent=chosen>net[0],
                  loses=chosen<net[0],regret=best-chosen,
                  best_design=(square>income),wrong_family=((square>income)!=rec),
                  all_net=(TRAIN*fit[0]+COMPARE*trial[0]+TEST*chosen)/(TRAIN+COMPARE+TEST),
                  income_anchor=d['anchor'][0],square_anchor=d['anchor'][1],
                  income_switch=d['disagree'][0],square_switch=d['disagree'][1])
        for j,name in enumerate(OPTIONS):
            info['fixed_'+name]=d['fixed'][j]
            info['validation_'+name]=d['observed'][j]
            info['share_'+name]=(method==j)
            info['value_'+name]=raw[j]
            info['net_'+name]=net[j]
            info['buy_'+name]=(paths[:,j,2]<2).mean(0)
        return {float(rate):{k:np.asarray(t[i*n:(i+1)*n],dtype=float) for k,t in info.items()}
                for i,rate in enumerate(rates)}


def tests(all_data):
    def one(j,name,x,m,cmp='>='):
        v=x.mean()
        pair=x.reshape(-1,80,2).mean(2)
        return dict(test=j,stat=name,observed=v,target=m,relation=cmp,
                    met=int({'>=':v>=m,'>':v>m,'<':v<m,'abs<':abs(v)<m}[cmp]),
                    se=np.sqrt(pair.var(axis=1,ddof=1).sum()/80)/len(pair))
    v=all_data[1][.5]
    yield one(1,'single_repair',v['value_income_actions']-v['value_income_estimates'],.0003)
    yield one(1,'single_gap',v['value_income_actions']-v['value_square_actions'],.0004,'abs<')
    d=all_data[8]
    strong=lambda m:np.concatenate([d[x][m] for x in [.12,.88]])
    yield one(2,'same_record',strong('fixed_income_actions')-strong('fixed_income_estimates'),.0002)
    yield one(2,'square_extra',strong('value_square_estimates')-strong('value_income_actions'),.00015)
    yield one(3,'net',strong('chosen')-strong('net_income_estimates'),.0003)
    yield one(4,'min_paid',strong('accept'),.25)
    yield one(4,'max_paid',strong('accept'),.8,'<')
    yield one(4,'both',strong('both'),0.,'>')
    yield one(4,'distinct',strong('same_goal'),1.,'<')
    yield one(5,'switch',np.concatenate([v['income_switch'] for v in d.values()]),.05)
    u=d[.5]
    yield one(6,'prior_only',u['fixed_income_actions']-u['income_anchor'],.0001)


def main(work,out):
    audit()
    all_data={j:extract(work,j) for j in [1,8]}
    rows=[]
    for j,d in all_data.items():
        for r,m in d.items():
            s={k:x.mean() for k,x in m.items()}
            best=max(s['net_'+a] for a in OPTIONS)
            rows.append(dict(width=j,rate=r,**s,best_fixed=best,selection=s["chosen"]-best))
    save(out/'retention.csv',rows)
    save(out/'retention_test.csv',tests(all_data))


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
