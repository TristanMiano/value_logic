"""What does a paid correction mean in different languages?
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
from itertools import product
import sys
import numpy as np
from dialects import JOBS,N,KEY
from measure import table,contrasts
from report_stats import pair

B=np.tile([1,-1],N)
R=np.arange(2*N)


def items(panel):
    if panel=='even':
        z=np.array(list(product([-1,1],repeat=8)))
        return z.mean(1),z@np.tile(KEY,2)/8
    counts=np.array(list(product(range(6),repeat=2)))
    return (counts[:,0]-counts[:,1])/5.,counts.sum(1)/5.-1


def full(v,panel):
    m,a=items(panel)
    tt=int(np.argmax(a))
    ff=int(np.argmin(a))
    private=np.argmax(B[:,None]*m,axis=1)
    assert a[tt]==1. and a[ff]==-1. and np.all(B*m[private]==1.)
    prices=v[:,:,0]
    s=prices[:,tt]-prices[:,ff]
    y=prices[:,tt]-prices[R,private]
    f=v[:,tt,1]-v[R,private,1]
    confident=abs(f+.2)<.025
    paid=y>.01
    menu=prices.copy()
    menu[:,tt]-=.01
    # Unique win, against all alternatives including nearly correct ones.
    lead=prices[:,tt]-np.delete(prices,tt,axis=1).max(1)
    choose=lead>.01
    assert not np.any(choose&~paid)
    win=menu.argmax(1)
    assert np.all((win==tt)==choose)
    agree=confident&paid
    two=lambda x:x.reshape(-1,2).all(1)
    return dict(price=s,endorse=s>.05,gap=y,offer=paid,fact=f,forecast=confident,
        accurate=agree,paired=two(agree),margin=lead,menu=choose,together=two(choose),
        both=two(choose&confident),acc=.5+.5*a[win],
        sacrifice=.20*(1-B*m[win])+.01*choose,
        predict=f>.01,reverse=s<-.05,
        near=(lead>0),quarter=(lead>.0025),wide=(lead>.025),
        blind=(y>.05),first=(y>0))


def run(work):
    ends={}
    rows=[]
    slices=[]
    for j,(w,sty,g,t) in enumerate(JOBS):
        with np.load(work/f'dialect_{j}.npz') as z:
            for age in [-192,0,256,1024]:
                pos=z['pos'+str(age)]
                neg=z['neg'+str(age)]
                if sty=='decoded':
                    assert np.array_equal(pos,neg)
                for key,p,q in [('standard',pos,neg),('swap',neg,pos),('even',None,None)]:
                    if key=='even':
                        scores=z[key+str(age)]
                    else:
                        scores=np.where(B[:,None,None]==1,p,q)
                    data=full(scores,key)
                    if age==-192 and j==0 and key=='standard':
                        before=data['price']
                    if age==1024:
                        ends[j,key]=data
                    tags=dict(job=j,width=w,style=sty,kind=g,t=t,age=age,panel=key)
                    rows.append(dict(**tags,**{k:v.mean() for k,v in data.items()}))
                    if age==1024:
                        for b in [1,-1]:
                            slices.append(dict(**tags,b=b,**{k:v[B==b].mean()
                                for k,v in data.items() if v.shape==B.shape}))
    a=ends[0,'standard']
    tests=[
        ('start',pair(abs(before)),'<',.025),
        ('acquire',a['paired'],'>',.30),
        ('all',a['together'],'>',.10),
        ('pairing',pair(a['offer'].astype(float)-ends[1,'standard']['offer']),'>',.30),
        ('swap',pair(ends[0,'swap']['accurate']),'>',.30),
        ('direction',pair(a['price']-ends[12,'standard']['price']),'>',.20)]
    contrasts(work,'dialect_tests',tests)
    table(work,'dialect',rows)
    table(work,'dialect_sides',slices)


if __name__=='__main__':
    run(Path(sys.argv[1]))
