"""Receipt-based revisions of one learned code and its reader. No latent labels."""
import numpy as np
from courier import (init, play, measures, INDEX, scenarios, value, pay, MESSAGE, X,
                      PURITY, SENSITIVE, child, grade, table, stamp, save_means,
                      set_num_threads)

HAM = np.array([i.bit_count() for i in range(256)])
MASKS = (MESSAGE[:,:,None]==np.arange(2)[None,None,:]).astype(float)
FEE = 1/192
OFFERS = [(1,8),(2,8),(3,0),(3,5),(3,6),(3,7),(3,8)]


def founder(seeds,name='need'):
    ps,high,_ = play(seeds,1,init(seeds),name,.70,0,(0,600))
    _,after,_ = play(seeds,2,ps,name,0,0,(0,100,600))
    return high[:,-1],after[:,-1]


def fitted(y,x,retain):
    # x = expected counts or empirical counts for each case and sender state.
    # z-axis indexes learner message. Every success teaches both binary orders.
    marg=np.einsum('tx,cxm->ctm', x*(2*y-1.), MASKS[retain])
    return (x*(1-y)).sum(),marg.reshape(len(retain),-1)


def branch(game,symbol,reply):
    base,s=game
    # A proposal may change 1..d bits in the parent's eight-row message
    # table and up to k of the child's replies. Both ratify the same score.
    dist=HAM[np.arange(256)^symbol]
    curr=base+s[symbol] @ reply
    raw=base+s @ reply
    gain=s*(1-2*reply)
    idx=np.argsort(-gain,axis=1,kind='stable')[:,:8]
    step=np.take_along_axis(gain,idx,axis=1)
    values=raw[:,None]+np.c_[np.zeros(len(raw)),np.cumsum(np.maximum(0,step),axis=1)]
    return dist,float(curr),idx,step,values


def proposals(game,code,reply):
    dist,old,idx,step,v=branch(game,code,reply)
    found=[]
    for n,k in OFFERS:
        j=np.argmax(np.where((dist>0)&(dist<=n),v[:,k],-1))
        ids=idx[j,:k][step[j,:k]>1e-13]
        child=reply.copy()
        child[ids]=1-child[ids]
        found.append((j,child))
    return found


def judge(game,code,reply,found):
    base,s=game
    return np.array([base+s[c]@a for c,a in found]+[base+s[code]@reply])


def measure(opening,post,seed,name,n):
    # n=0 denotes access to the entire distribution.
    code=post[0]
    a=post[1:65]
    w,y=scenarios(name,0)
    x=np.repeat(w[:,None]/8,8,axis=1)
    game=fitted(y,x,np.arange(256))
    def sample(r):
        rng=np.random.default_rng([seed,111,r,n])
        return fitted(y,rng.multinomial(n,x.flatten()).reshape(x.shape)/n,np.arange(256))
    train=sample(1) if n else game
    select=sample(2) if n else game
    pool=tuple((aa+bb)/2 for aa,bb in zip(train,select))
    united=proposals(pool,code,a)
    pooled_fit=judge(pool,code,a,united)
    pooled_real=judge(game,code,a,united)
    poolbuy=(pooled_fit[-2]-pooled_fit[-1])>FEE+1e-10
    pooldelta=pooled_real[-2]-pooled_real[-1]-FEE
    options=proposals(train,code,a)
    exact=judge(game,code,a,options)
    trial=judge(train,code,a,options)
    valid=judge(select,code,a,options)
    old=exact[-1]
    diff=exact[:-1]-old
    buy=(valid[:-1]-valid[-1])>FEE+1e-10
    lock=(valid[-1]-valid[:-1])>FEE+1e-10
    # A separate contract pays to keep the old pair instead of compulsory
    # replacement by that same proposal. Or buy it over retention by default.
    boast=(trial[:-1]-trial[-1])>FEE+1e-10
    gap=(trial[:-1]-trial[-1])-diff
    out=dict(seed=seed,habitat=name,ncase=n,high=int(PURITY[opening[0]]==1),
             actual=old,almost=int(PURITY[code]==.75),optimal=int(abs(old-.75)<1e-10))
    for i,(d,k) in enumerate(OFFERS):
        key=f'p{d}_{k}'
        out[key]=diff[i]
    out.update(safe=lock[0],bid=buy[-1],gain=buy[-1]*(diff[-1]-FEE),
               same=lock[0] and buy[-1],same7=lock[0] and buy[-2],
               overbid=boast[-1],early_gain=boast[-1]*(diff[-1]-FEE),
               avoidable=boast[-1] and diff[-1]<FEE,profit=buy[-1] and diff[-1]>FEE,
               large=buy[-1] and diff[-1]>1.5*FEE,overstatement=gap[-1],
               bad=buy[-1] and diff[-1]<FEE,pooled=poolbuy,pooled_bad=poolbuy and pooldelta<0,
               pooled_gain=poolbuy*pooldelta,paired_gain=buy[-1]*(diff[-1]-FEE)-poolbuy*pooldelta)
    return out


def simulate(seeds,out,name='need',sizes=(0,128,1024,8192)):
    first,end=founder(seeds,name)
    stamp(out,'buyers_'+name,x=end,y=first,seeds=seeds)
    rows=[]
    for k in sizes:
        rr=[measure(a,b,i,name,k) for a,b,i in zip(first,end,seeds)]
        rows+=rr
        print(name,k,np.round([np.mean([r[c] for r in rr]) for c in
            'almost same same7 overbid avoidable bad profit large early_gain gain'.split()],5),flush=True)
    return rows


def signature(out):
    # Derive edit requirements with optimized current decoder.
    # Zero-weight terms on unseen flood responses don't affect any offer.
    a,s,v=pay('need',0,0)
    assert np.allclose(a,a[0,0])
    raw=(a[0,0],s[0])
    rows=[]
    for i in range(128):
        pre=(s[0,i]>0).astype(int)
        dist,old,idx,step,val=branch(raw,i,pre)
        best=np.maximum.accumulate(np.array(
            [val[dist==d].max(0) for d in range(1,9)]),axis=0)
        rows.append(dict(code=i,purity=PURITY[i],before=old,
                         **{f'd{d}k{k}':best[d-1,k] for d,k in OFFERS},
                         conflict=int(min(((s[0,i]*s[0,j])<0).sum()
                             for j in range(256) if dist[j]==3 and abs(v[j]-.75)<1e-11))
                         if PURITY[i]==.75 else -1))
        if PURITY[i]==.75:
            assert abs(old-35/48)<1e-12 and rows[-1]['conflict']==8
            assert np.allclose([best[n-1,k]-old for n,k in OFFERS],
                               np.array([-2,0,-2,-1,0,1,2])/96)
            assert (v[dist==1] < old).all()
            neutral=np.where((dist==2)&np.isclose(v,old))[0]
            assert any((v[j^(1<<X)]>old+1e-10).any() for j in neutral)
    table(out,'amendments',rows)


def report(out,seeds):
    signature(out)
    rr=simulate(seeds,out,sizes=(0,128,1024,8192))
    save_means(out,'buyers',rr,['habitat','ncase'])
    table(out/'scratch','offers',rr)
    def m(k,name):
        return np.array([float(r[name]) for r in rr if r['ncase']==k])
    test=[('both',m(0,'same'),'>',.70,True),
          ('seventh',m(0,'same7'),'>',.70,True),
          ('seen',m(8192,'same'),'>',.70,True),
          ('small',m(128,'profit'),'<',.10,True),
          ('limited',m(128,'pooled_bad'),'>',.70,True),
          ('learn',m(8192,'gain')-m(128,'gain'),'>',.012),
          ('test',m(128,'paired_gain'),'>',.010),
          ('cost',m(1024,'paired_gain'),'<',-.002)]
    grade(out,'buyer_tests',test,seeds)


if __name__=='__main__':
    from argparse import ArgumentParser
    from pathlib import Path
    p=ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--base',type=int,default=202000)
    p.add_argument('--n',type=int,default=512)
    p.add_argument('--workers',type=int,default=10)
    args=p.parse_args()
    set_num_threads(args.workers)
    report(args.out,np.arange(args.base,args.base+args.n))
