"""P7-C014. Replicate the teaching signals under paired changes to training.
Run python -B paired.py OUT 3. No cache or trajectory dumps.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import os
import sys

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'

import numpy as np
from scipy.stats import t
import torch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import consult as c

M=96
FITS=['A','B','C','D','E']
STAGES=c.STAGES
REF=[0,3]
FAMILY=['flexible','simple','second_only']
VARS='gross pay bid base gain changed refit_gain refit_order_agree second_chosen'.split()
SIGNALS='first second free'.split()


def panels(d):
    body=[]
    layers=[]
    # Four problems on identical terms for the two deployment buyers.
    for j in range(32,36):
        p,w,initial,later,ix,jx,coins,y=c.problem(d,8,j)
        early=initial.copy()
        early[p]=1-early[p]
        assert early.sum()==initial.sum()==8 and (early*initial).sum()==0
        g=c.rng(d,8,j,501)
        sx=g.integers(0,256,ix.shape)
        for col in (0,1):
            sx[:,8*col:8*(col+1)]=g.choice(p[:,col],(256,8))
        tx=g.integers(0,256,jx.shape)
        for mode in FITS:
            alt=mode in ['B','D']
            layers.append(c.init(c.rng(d,8,j,502 if alt else 1)))
            other=mode in ['C','D']
            body.append([p,w,early if mode=='E' else initial,later,
                         sx if other else ix,tx if other else jx,coins,y])
    p,w,first,later,i,k,coins,y=map(np.stack,zip(*body))
    net=[torch.nn.Parameter(torch.tensor(np.stack(rows),dtype=torch.float32))
         for rows in zip(*layers)]
    c.echo.train(net,i[:,None],first[:,None],[],None)

    def probe(time,net):
        # The readout for sale is the parent branch's call, including
        # the same random tie policy shared between matched copies.
        ballots=c.scores(net,p,w,later,coins[:,STAGES.index(time)],y)
        ballots=ballots.reshape(4,5,8,-1)
        full=c.echo.X[None].expand(20,-1,-1)
        raw,h,z=c.echo.apply(net,full)
        grams=[]
        for hidden in (h,z):
            a=hidden.numpy().astype(float)
            a-=a.mean(axis=1,keepdims=True)
            r=a@a.transpose(0,2,1)
            r/=np.sqrt((r*r).sum((1,2)))[:,None,None]
            grams.append(r.reshape(4,5,256,256))
        grams=np.stack(grams,axis=2)
        # Full catalogues for similarity. Evaluate the published reader
        # on the same batched group of paired items as c.scores.
        q,u,v=c.echo.apply(net,c.echo.X[torch.from_numpy(p.reshape(20,-1))])
        def test(x):
            a=x.reshape(4,5,8,2)
            return np.sign(a[...,1]-a[...,0])
        ans=np.stack([test((x.numpy().astype(float)**2).sum(-1)) for x in (u,v)]
                     +[test(q.numpy().clip(0,1))],axis=-1)
        votes=ballots[:,:,:,[2,3,1]]
        assert np.all((ans==0)|(ans==2*votes-1))
        right=ans*(2*ballots[:,:,:,0,None]-1)
        # The E accuracy refers to the original target as declared.
        true=.5+.5*right.mean(axis=(0,2))
        sim=(grams[:,0:1]*np.concatenate(
            [grams[:,1:],np.roll(grams[:,3:4],1,axis=0)],axis=1)).sum((-1,-2)).mean(0)
        agree=.5+.5*(ans[:,0:1]*ans[:,1:]).mean((0,2))
        ties=(ans==0).mean(axis=(0,2))
        return ballots,true,sim,agree,ties
    return c.echo.train(net,k[:,None],later[:,None],STAGES,probe)


def simplified(train,buyer,second):
    f=train[:,:,1]
    y=train[:,:,8+buyer]
    base=c.fit(train,buyer,'advice')[0]
    basic=(base[0,f]==y).mean()
    question=c.ask(train,'advice')
    accuracy=(question==y[:,:,None]).mean(1)
    score=np.maximum(accuracy,1-accuracy)
    best=1 if second else int(score[0].argmax())
    rule=np.array([[0,1,0,1]])
    if accuracy[0,best]<.5:
        rule=1-rule
    return base,rule,np.array([best]),score[:,best]-basic


def customers(train,cases):
    both=[]
    for buyer,data in enumerate(train):
        out=[]
        options=[c.fit(data,buyer,'advice'),
                 simplified(data,buyer,False),simplified(data,buyer,True)]
        for model in options:
            # Paid order is frozen before seeing the fallback.
            result=[]
            action=[]
            for idx in REF:
                test=cases[:,idx].reshape(1,-1,len(c.FIELDS))
                record,order=c.check(model,test,buyer,'advice')
                result.append(dict(zip(c.M,record[0])))
                action.append(order)
            vals=[(result[0][key]+result[1][key])/2
                  for key in ('advantage','frequency','price','base','gain','changed')]
            assert np.isclose(vals[4],vals[1]*(vals[0]-c.COST))
            out.append([*vals,result[1]['gain'],(action[0]==action[1]).mean(),
                        int(model[2][0]==1)])
        both.append(out)
    return np.array(both)


def district(index):
    d=2000000+index
    # Each buyer's earlier cases are completely separate from the four tests.
    prior=[np.concatenate([c.panel((d,8,j)) for j in (i,i+8)],axis=1)
           for i in (0,16)]
    rows=[]
    for stage,(cases,true,sim,agree,ties) in enumerate(panels(d)):
        customers0=customers([z[stage].reshape(1,-1,len(c.FIELDS)) for z in prior],cases)
        rows.append((true,sim,agree,ties,customers0))
    return tuple(map(np.stack,zip(*rows)))
def test_family(true,sim,agree,jobs):
    # Each entry compares within a district. A and D share the problem.
    current=true[:,:,REF].mean(2)
    first,second,raw=current[:,1].T
    p=lambda name: jobs[:,:,:,:,VARS.index(name)].mean(2)
    a=p('pay')
    flex,simple,only=p('gain')[:,1].T
    advantage=(2*c.R-1)*(current[:,:,1]-current[:,:,2])-c.COST
    return [
        ('free',raw,.44,.56),
        ('second',second,.58,None),
        ('first',first,None,.57),
        ('change',second-current[:,0,1],-.06,.06),
        ('excess',sim[:,1,2,1]-sim[:,1,4,1],.08,None),
        ('order',sim[:,1,2,0]-sim[:,1,2,1],.25,None),
        ('agree',agree[:,1,2,1],.54,.67),
        ('history',true[:,1,0,1]-true[:,1,4,1],.15,None),
        ('force_late',advantage[:,1],.03,None),
        ('force_early',advantage[:,0],None,-.10),
        ('adoption',a[:,1,0]-a[:,0,0],.50,None),
        ('gain',flex,.005,None),
        ('simple',simple-flex,.005,None),
        ('restricted',only-flex,.015,None)]


def write(folder,blocks):
    true,sim,agree,ties,jobs=map(np.stack,zip(*blocks))
    assert np.isfinite(sim).all() and sim.max()<=1+1e-8
    assert np.all((jobs[...,1]==0)|(jobs[...,1]==1))
    family=test_family(true,sim,agree,jobs)
    tests=[]
    for name,z,a,b in family:
        r=t.isf(.025/len(family),M-1)*z.std(ddof=1)/M**.5
        lo,hi=z.mean()-r,z.mean()+r
        ok=(a is None or lo>a) and (b is None or hi<b)
        tests.append([name,z.mean(),lo,hi,a,b,int(ok)])
        print(name,*np.round([z.mean(),lo,hi],6),int(ok))
    save=c.trial.write
    folder.mkdir(exist_ok=True,parents=True)
    save(folder/'tests.csv','name mean lo hi above below pass'.split(),tests)
    save(folder/'units.csv',['district',*[x[0] for x in family]],
         [[2000000+i,*row] for i,row in enumerate(zip(*[x[1] for x in family]))])
    save(folder/'checks.csv',['updates','fit',*SIGNALS,*[x+'_ties' for x in SIGNALS]],
         [[age,label,*body,*tie] for age,body0,tie0 in zip(STAGES,true.mean(0),ties.mean(0))
          for label,body,tie in zip(FITS,body0,tie0)])
    rows=[]
    for age,mat,allvotes in zip(STAGES,sim.mean(0),agree.mean(0)):
        for j,(name,x) in enumerate(zip(FITS[1:]+['unrelated'],mat)):
            row=allvotes[j] if j<len(allvotes) else [None]*3
            rows.append([age,name,*x,*row])
    save(folder/'similarity.csv',['updates','against_A','CKA_first','CKA_second',*SIGNALS],rows)
    save(folder/'buyers.csv',['updates','buyer','method',*VARS],
         [[age,buyer,name,*v] for age,s in zip(STAGES,jobs.mean(0))
          for buyer,p in zip(c.ROLES,s) for name,v in zip(FAMILY,p)])


if __name__=='__main__':
    workers=int(sys.argv[2])
    assert 1<=workers<=3
    with ProcessPoolExecutor(max_workers=workers) as pool:
        write(Path(sys.argv[1]),list(pool.map(district,range(M))))
