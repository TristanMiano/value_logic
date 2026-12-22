"""P7-C010. Intervene on the stored features, price the memory, test the forecast."""
import sys
from pathlib import Path
import numpy as np
from base import check_finite,random,table,grade
from trial_score import examine
from fresh_archive import KEYS
from trial import file,WIDTHS,AGES,BATCH
from archive import (DEFAULT,OBLIGATIONS,RIGHT,plan,qualify,compare,get,
                     probes,features,loadw,operator,draws,values,CAND,
                     PRICE,maps,NEW,TYPES)
from mlp import init,pack,torch

OFFER=.0005
DIRECT=np.array([[1.,0.],[0.,1.],[0.,0.]])
MIX=np.array([.10,.45,.45])
SOURCES=(-1,0,128,1024)


def versions(src,w,keys):
    fs={}
    for j in SOURCES:
        if j<0:
            params=pack([init(random(int(k),32,w),(9,w,w,1)) for k in keys])
        else:
            params,used=loadw(file(src,keys[0],w,j))
            np.testing.assert_equal(keys,used)
        with torch.no_grad():
            fs[j]=features(params,keys,weather=True,full=True)
    return fs


def reference(src,w):
    # Conditional mean response from earlier C010 trial. Normalize the scale
    # of each response first. No fresh pilot contributes to these predictions.
    vectors={j:[] for j in SOURCES}
    for i in range(0,len(KEYS),BATCH):
        keys=KEYS[i:i+BATCH]-1000
        for j,f in versions(src,w,keys).items():
            B=get(f)[1]
            vectors[j].append(B/B[:,0,0,None,None])
    return {j:np.concatenate(vals).mean(0) for j,vals in vectors.items()}


def corrected(last,feat,actual):
    # Compute intervention on readout independently of the predicted quotes.
    h,m,_,_,a,g=feat
    b,k=operator(h,a,'whiten')
    _,m0,w,bias,_,_=last
    score=values(m0,w,bias)
    z=score[:,0].reshape(len(w),4)@RIGHT.T/2.
    v=z[:,:2]
    idx,cost,q=actual
    both=idx==len(CAND)+1
    u=CAND[np.clip(idx-1,0,len(CAND)-1)]
    rhs=-v
    double=np.linalg.solve(k,rhs[...,None])[...,0]
    single=u*((rhs*u).sum(1)/np.einsum('bi,bij,bj->b',u,k,u))[:,None]
    d=np.where(both[:,None],double,np.where((idx>0)[:,None],single,0.))
    dw=np.einsum('bij,bj->bi',b,d)
    inc=np.einsum('bcij,bj->bci',m-h.mean(1)[:,None,None,:],dw)
    y=score+.5*inc.reshape(score.shape)
    np.testing.assert_allclose(y[:,0].reshape(len(w),4)@RIGHT.T/2.,q[:,0],
                               atol=3e-8)
    return examine(y,g)


def stats(src,refs,w,keys):
    fs=versions(src,w,keys)
    last=fs[1024]
    z=get(last)[0]
    n=len(z)
    peer=np.arange(n)^1
    pr=draws(keys)
    code=np.repeat(DIRECT[None],n,axis=0)
    for menu,roles in enumerate((DEFAULT,OBLIGATIONS)):
        fixed=plan(z,code,pr,roles)
        direct_cost=plan(z,code,MIX[None],roles)[1][np.arange(n),fixed[0]]
        seen={}
        for j in SOURCES:
            B=get(fs[j])[1]
            actual=plan(z,B,pr,roles)
            idx,cost,q=actual
            ref=np.broadcast_to(refs[j],B.shape)
            rule=corrected(last,fs[j],actual)
            np.testing.assert_equal(rule['keep'],qualify(q))
            rehearsed=cost.min(-1)
            # Evaluate chosen experiments on population weights, not costs
            # optimized anew for a buyer with access to population weights.
            true=plan(z,B,MIX[None],roles)[1][np.arange(n),idx]
            rec=dict(primary=qualify(q),full=rule['firm'],
                     invert=rule['conflict'],monotone=rule['monotone'],
                     joint=rule['joint'],standing=rule['standing'],power=rule['power'],
                     direct_cost=direct_cost,direct_approval=qualify(fixed[2]),
                     one=(idx>0)&(idx<=len(CAND)),cost=true,rehearsal=rehearsed,
                     scale=B[:,1,1]/B[:,0,0],b0=B[:,2,0],b1=B[:,2,1])
            seen[j]=rec
            def save(label,guess):
                for t,r in compare(actual,guess).items():
                    if t not in ('true','count'):
                        rec[label+'_'+t]=r
            # Price rivals: preserve all current quotes, fixed direct-feature
            # learning, another pilot's metric, or old cohort's mean metric.
            save('frozen',(np.zeros(n,int),None,np.repeat(z[:,None,:],len(NEW),axis=1)))
            save('direct',fixed)
            save('peer',plan(z,B[peer],pr,roles))
            save('avg',plan(z,ref,pr,roles))
            for bits in (0,6,8,10):
                old,ans,good=probes(z,B,bits)
                guess=plan(old,ans,pr,roles)
                tag='bits'+str(bits)
                rec[tag+'_fit']=good
                save(tag,guess)
                if bits==0:
                    np.testing.assert_allclose(guess[2],q,atol=1e-8)
        for j,r in seen.items():
            if j==1024:
                continue
            end=seen[1024]
            delta=end['rehearsal']-r['rehearsal']
            buy=delta>OFFER
            r.update(buy=buy,demand=delta,
                     gain=buy*(end['cost']-r['cost']-OFFER),
                     change=buy*(r['primary'].astype(float)-end['primary']),
                     keepLate=(~buy)&end['primary'])
        for j,r in seen.items():
            yield (w,j,menu),r

def evaluate(src,out):
    bank={}
    for w in WIDTHS:
        refs=reference(src,w)
        for i in range(0,len(KEYS),BATCH):
            for tag,r in stats(out,refs,w,KEYS[i:i+BATCH]):
                bank.setdefault(tag,[]).append(r)
        print(w,flush=True)
    rows=[]
    for (w,j,menu),parts in bank.items():
        x={k:np.concatenate([p[k] for p in parts]).astype(float) for k in parts[0]}
        for v in x.values():
            check_finite(v)
        bank[w,j,menu]=x
        row=dict(width=w,age=j,market=menu)
        for f in ('buy','demand','gain','change','keepLate'):
            row[f]=x[f].mean() if j!=1024 else ''
        row.update({k:p.mean() for k,p in x.items()})
        rows.append(row)
    table(out,'archive',rows)
    def v(j,key='primary',w=128,m=1):
        return bank[w,j,m][key].reshape(-1,2).mean(1)
    def b(key,w=32):
        return v(1024,key,w=w)
    tests=[]
    def ask(k,x,t,sign='>'):
        tests.append((k,x,sign,t))
    ask('history',v(128)-v(1024),.25)
    ask('full',v(128,'full',m=0)-v(1024,'full',m=0),.25)
    ask('history32',v(128,w=32)-v(1024,w=32),.18)
    ask('initial',v(-1)-v(1024),.25)
    ask('buy',v(128,'buy'),.30)
    ask('gain',v(128,'gain'),.00010)
    ask('close',b('bits10_close'),.90)
    ask('price',b('bits10_diff'),.009,'<')
    for t in ('peer','avg'):
        ask(t,b(t+'_diff')-b('bits10_diff'),.012)
    ask('qualify',b('bits10_high'),.10,'<')
    ask('jointavg',b('avg_high')-b('bits10_high'),.20)
    ask('accuracy',b('bits6_diff')-b('bits10_diff'),.012)
    ask('narrow',b('bits10_diff',8),.015,'<')
    grade(out,'archive_tests',tests,KEYS[::2])


if __name__=='__main__':
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
