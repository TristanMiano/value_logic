"""Additional checks and retrospective summaries. Run python -B audit.py OUT.
Needs votes.csv and earlier tables in OUT. No fresh outcomes.
"""
from pathlib import Path
from math import comb
import csv
import sys
import numpy as np

import regatta as g
import one
import loss
from regatta import dump


def recurrence(H,x,y,n):
    """Integer coefficients for the return and expected-regret calculation.
    h_k=H^k P(S_k=0). Return 2 H^(n+1) times regret at n.
    """
    c=H-x-y
    prev,now=0,1
    result=x+y
    for k in range(n):
        result=H*result-(x-y)**2*now
        num=(2*k+1)*c*now-k*(c*c-4*x*y)*prev
        assert num%(k+1)==0
        prev,now=now,num//(k+1)
    if n<=40:
        assert now==sum(comb(n,2*j)*comb(2*j,j)*(x*y)**j*c**(n-2*j)
                        for j in range(1+n//2))
    return result


def repeated(dest):
    groups=[(500,0,500,0),(993,0,0,1),(3,0,3,0)]
    H=sum(sum(v) for v in groups)
    assert H==2000
    out=[]
    for n,sign in zip((1,40,400,2000),(-1,1,-1,1)):
        raw=sum(x*(H-x)**n for row in groups for x in row)
        comp=sum(recurrence(H,a+c,b+d,n) for a,b,c,d in groups)
        assert (comp-raw)*sign>0
        denom=2*H**(n+1)
        out.append([n,raw/denom,comp/denom,(comp-raw)/denom])
    dump(dest/'reversals.csv','n raw grouped difference',out)


def loops(H,u,v,steps=1024):
    # Constant coefficient h_n of (a z + c + b / z)^n.
    # Its ordinary generating function is ((1-ct)^2-4ab t^2)^(-1/2)
    # by the binomial series. Differentiate and compare coefficients.
    a=u/H
    b=v/H
    c=1-a-b
    h=np.empty((steps+1,len(u)))
    h[0]=1
    h[1]=c
    for n in range(1,steps):
        h[n+1]=((2*n+1)*c*h[n]-n*(c*c-4*a*b)*h[n-1])/(n+1)
    assert h.min()>-1e-9
    loss0=(a+b)*.5
    curve=loss0-.5*(a-b)**2*(np.cumsum(h,axis=0)-h)
    assert (curve-b).min()>-1e-9
    for i,(x,y) in enumerate(zip(u,v)):
        for n in (0,1,8,16,128):
            assert abs(curve[n,i]-recurrence(H,int(x),int(y),n)/(2*H**(n+1)))<1e-9
    return curve


def crossover(dest):
    # Reconstruct the actual report tables and average over possible
    # training histories and tie priorities. No new river.
    H=loss.H
    pairs=g.MENUS[0]
    rows=[]
    for i in range(loss.N):
        win=loss.fresh(1000+i)[0]
        _,trained,errors,_=loss.code(win)
        diff=win[:,pairs[:,0]]-win[:,pairs[:,1]]
        hist=np.eye(g.A,dtype=int)[trained].T
        plus=(hist@(diff==1)).ravel()
        minus=(hist@(diff==-1)).ravel()
        x=np.maximum(plus,minus)
        y=np.minimum(plus,minus)
        assert y.sum()==errors
        rows.append(np.column_stack([x,y]))
    states=np.stack(rows)
    key,link=np.unique(states.reshape(-1,2),axis=0,return_inverse=True)
    link=link.reshape(loss.N,-1)
    counts=np.array([np.bincount(l,minlength=len(key)) for l in link])
    u,v=key.T
    exp=counts@loops(H,u,v).T/len(pairs)
    raw=exp[:,0,None]*(1-1/H)**np.arange(exp.shape[1])
    condition=(((H-u-v)**2>=4*u*v)[link]).all(axis=1)
    delta=(u-v)**2-u-v
    early=(delta[link].sum(1)>0)
    mix=(v[link].sum(1)>0)
    assert np.array_equal(early,exp[:,1]+1e-10<raw[:,1])
    assert np.all(np.diff(exp,axis=1)<1e-9)
    assert np.all(np.diff((exp/raw)[condition],axis=1,n=2)>-1e-6)
    assert np.array_equal((exp[:,-1]>raw[:,-1]),mix)
    later=exp>raw+1e-12
    assert not later[~mix].any()
    first=np.argmax(later[mix],axis=1)
    assert np.all(first>0)
    assert np.all(later[mix].sum(1)==exp.shape[1]-first)
    gap=exp.mean(0)-raw.mean(0)
    point=np.where(gap>1e-12)[0][0]
    # Independently check each crossing by exact integer comparison.
    from functools import cache
    @cache
    def contrast(j,n):
        x,y=map(int,key[j])
        return recurrence(H,x,y,int(n))-(x+y)*(H-1)**int(n)
    def integer_gap(row,n):
        return sum(int(row[j])*contrast(int(j),int(n)) for j in np.nonzero(row)[0])
    assert condition.all() and early.all()
    for row,n in zip(counts[mix],first):
        assert integer_gap(row,n-1)<=0<integer_gap(row,n)
    row=counts.sum(0)
    assert integer_gap(row,point-1)<=0<integer_gap(row,point)
    sel=[1,16,128,point-1,point,1024]
    dump(dest/'crossover.csv','trials raw compressed compressed_better',
         [[int(n),raw[:,n].mean(),exp[:,n].mean(),int((exp[:,n]<raw[:,n]).sum())]
          for n in sel])
    dump(dest/'uniform.csv','conditions early mixed rivers q0 q25 q50 q75 q100',
         [[int(condition.sum()),int(early.sum()),int(mix.sum()),loss.N,
           *np.quantile(first,[0,.25,.5,.75,1])]])


def counsel(dest):
    # Ideal demand profile with separate random tie rules and with common
    # tie rules. Recover what nominal disagreement is possible at exact values.
    rec=[]
    chosen=g.mixtures()[35:36]
    for law in (1,2):
        values=[]
        for i in range(g.N):
            pupil,f,o=g.river(law,i)
            msg=np.vstack((g.recommend(f,o),g.recommend(f,o,chosen)))
            a,b,c=g.gross(pupil,msg,g.MENUS)
            # A known noiseless copy of each recommendation, decoded first.
            # Refining its partition by the message itself adds no value.
            aliases=np.vstack([np.unique(g.A*w+w,return_inverse=True)[1].reshape(-1)
                               for w in msg])
            for v,repeated in zip((a,b,c),g.gross(pupil,aliases,g.MENUS)):
                assert np.allclose(v,repeated)
            assert np.allclose(b.mean(axis=(0,2)),1.5*a.mean(axis=(0,2)))
            line=[]
            for v in (a,b,c):
                x,y=np.rint(v[:2]*g.T).astype(int)
                top=x==x.max(0)
                bot=y==y.max(0)
                fee=np.minimum(1,np.minimum(x.max(0),y.max(0))*4/g.T)
                both=(top&bot).sum(0)
                count=top.sum(0)*bot.sum(0)
                shared=(top|bot).sum(0)
                line.append([fee.mean(),(fee*(both>0)).mean(),(fee*(both/shared)).mean(),
                             (fee*(both/count)).mean(),(fee*(both==count)).mean()])
            values.append(line)
        rec.extend([[law,k,*item] for k,item in zip((2,3,6),np.mean(values,axis=0))])
    dump(dest/'ideal.csv','law boats both can_share same_priority private_priority forced',rec)
def beliefs(dest):
    totals=[]
    menus=[]
    idx=np.array(one.ALL_PAIRS)
    for i in range(one.N):
        ticks,rank=one.middle(i)
        report,order=list(one.reports(ticks,rank))[-1]
        values=np.stack((rank,5-rank))[:,:,order]
        raw=one.prices(one.records(i),values,report,4)
        n=np.array(one.STEPS)[:,None,None]
        cents=(200*raw+5*n)//(10*n)
        exact=one.estimate(raw,4)
        quote=one.estimate(cents,4)
        # Hearing for its own sake, paid permission, substitution and exit
        # are algebraic controls. Each active transfer adds 4 cents.
        taste=one.estimate(cents+4,4)
        wage=one.estimate(cents+4,4)
        assert np.array_equal(taste,wage)
        assert np.array_equal(taste-4,quote)
        # Nonnegative values after clipping would break this signed design.
        assert np.array_equal(one.estimate(cents-4,4),quote-4)
        lines=[]
        for j,t in enumerate(one.STEPS):
            d=np.abs(quote[j])
            e=np.abs(exact[j])*10
            lines.append([(d>=2).sum(),(d==2).sum(),(d>2).sum(),(d>=2).any(),
                          (e>=t).sum(),(e==t).sum(),(e>t).sum(),(e>=t).any(),
                          (quote[j]==2).sum(),(quote[j]==-2).sum()])
        totals.append(lines)
        u=one.REPLIES@rank
        v=rank.sum(0)-u
        gain=u[:,idx].max(-1)+v[:,idx].max(-1)-rank.sum(0)[idx].max(-1)
        mean=gain.sum(1).argmax()
        fast_code=(ticks.argmax(1)<3).astype(int)
        p=fast_code@rank
        q=rank.sum(0)-p
        a=p[idx].max(-1)+q[idx].max(-1)-rank.sum(0)[idx].max(-1)
        col=one.QUARTETS.index(tuple(order[:4]))
        rows=[]
        for j in (0,col):
            part=gain[:,one.ENTRY[j]]
            # Same tie order as the earlier study, fixing the available boats.
            z=(361*part.min(-1)+part.sum(-1)).argmax()
            for r in (a[one.ENTRY[j]],part[mean],part[z]):
                rows.append([r.min()>0,r.min()/60,r.mean()/60])
        menus.append(rows)
    dump(dest/'local.csv','n missed ties wrong cases exact_missed exact_ties exact_wrong exact_cases plus minus',
         [[n,*row] for n,row in zip(one.STEPS,np.sum(totals,axis=0))])
    menu=np.array(menus)
    dump(dest/'quartet.csv','boats instructor positive minimum average',
         [[boats,name,int(menu[:,3*j+k,0].sum()),*menu[:,3*j+k,1:].mean(0)]
          for j,boats in enumerate(('first','selected')) for k,name in enumerate(one.SCHOOLS)])


def voting(dest):
    with (dest/'votes.csv').open(encoding='utf-8') as f:
        rows=list(csv.DictReader(f))
    names=list(rows[0])[4:]
    def amount(age,p,c,offer):
        r,=[r for r in rows if (r['age'],r['previous'],r['change'],r['contract'])==
            (str(age),str(p),str(c),offer)]
        return np.array([float(r[j]) for j in names])
    out=[]
    for age in (16,128,384):
        for offer in ('ordinary','binding','free','hostile','bind_hostile','raw','trial','reuse'):
            same,change=[np.mean([amount(age,p,c,offer) for p in (0,1)],axis=0) for c in (0,1)]
            out.append([age,offer,*((3*same+change)/4)])
    dump(dest/'summary.csv','age offer '+' '.join(names),out)


def main(dest):
    for stage in (repeated,crossover,counsel,beliefs,voting):
        print(stage.__name__,flush=True)
        stage(dest)


if __name__=='__main__':
    main(Path(sys.argv[1]))
