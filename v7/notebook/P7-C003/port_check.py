"""Independent direct integration of final votes and belief witnesses.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import csv
import numpy as np
from measure import table


def run(folder):
    with (folder/'tables/port.csv').open() as f:
        ref=list(csv.DictReader(f))
    with (folder/'tables/pivotal.csv').open() as f:
        adversary=list(csv.DictReader(f))
    rows=[]
    for run in [4,5,13]:
        orientation=-1 if run==13 else 1
        h=np.load(folder/'port'/f'dialect_{run}.npz')
        ballot={}
        for n in (1,4,7,10,13,16,19):
            # Construct each actual lesson. Count decoded votes and
            # correct reports without using the aggregate type formula.
            key=np.arange(20)<n
            programs=[]
            for p in range(n+1):
                for q in range(21-n):
                    msg=np.ones(20,dtype=bool)
                    msg[p:n]=False
                    msg[n:n+q]=False
                    programs.append([msg.mean()*2-1,(msg==key).mean()*2-1])
            m,a=np.asarray(programs).T
            def delta(y):
                return y[:,None]-y
            t=delta(a)*.15*orientation
            scores=[]
            precision=[]
            change=[]
            for side,code in [(1,'yes'),(-1,'no')]:
                cash=delta(.20*m*side)
                table_in=h[f'{code}{n}_'][int(side==-1)::2]
                # Integrate over the signed interval where the two actual
                # policies disagree. The conditional price is the midpoint.
                top=np.clip(t,-.05,.05)
                bot=np.clip(cash,-.05,.05)
                signed=(top-bot)/.1
                charge=(top+bot)/2
                score=[]
                for y in table_in[:,:,0]:
                    score.append(np.mean((delta(y)-charge)*signed)-.001)
                scores.append(score)
                cost=.001-np.mean((cash-charge)*signed)
                change.append(np.mean(.5*delta(a)*signed))
                # Literal coherent and pair-dependent least-error witnesses.
                wt=(signed.sum(1)-signed.sum(0))/signed.size
                offset=cost*wt/(wt@wt)
                def sq(x):
                    return np.mean(x*x)
                eps=cost*signed/sq(signed)
                assert abs(np.mean(delta(offset)*signed)-cost)<1.e-11
                assert abs(np.mean(eps*signed)-cost)<1.e-11
                precision.append([cost,sq(delta(offset)),sq(eps),cost**2/abs(signed).mean()])
            ballot[n]=np.asarray(scores),np.asarray(precision),np.mean(change)
        for n in (10,13,16,19):
            for weight in ([1.] if n==10 else [1.,0.,.5]):
                u,v=ballot[n],ballot[20-n]
                bid=weight*u[0]+(1.-weight)*v[0]
                yes=(bid>0).all(0)
                actual=n if weight else 20-n
                entry,=[r for r in ref if int(r['job'])==run and int(r['yes'])==actual
                    and int(r['guidance'])==orientation and int(r['complement'])==int(weight==.5)
                    and r['who']=='actor']
                effect=yes.mean()*(weight*u[2]+(1.-weight)*v[2])
                assert abs(float(entry['gain'])-effect)<1.e-10
                assert abs(float(entry['both'])-yes.mean())<1.e-10
                record,=[r for r in adversary if int(r['job'])==run and int(r['yes'])==n
                         and float(r['weight'])==weight and float(r['slack'])==0]
                # For the combined law the squared dual norms add.
                dual=lambda x:x[:,0,None]**2/x[:,1:]
                norm=weight*dual(u[1])+(1-weight)*dual(v[1])
                target=weight*u[1][:,0]+(1-weight)*v[1][:,0]
                radius=target[:,None]/np.sqrt(norm)
                expected=np.array([[float(record[name+s]) for name in ['threshold','per','fee']]
                                   for s in ['A','B']])
                err=np.max(abs(radius-expected))
                assert err<1.e-10
                rows.append(dict(job=run,yes=n,weight=weight,count=int(yes.sum()),
                             effect=effect,min_margin=np.min(abs(bid)),
                             error_under_1e_10=int(err<1.e-10)))
        h.close()
    table(folder,'port_check',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
