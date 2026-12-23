"""C013 · Codex (GPT-6). Equal-price reports and realized-pay learners.
Batches inside a buyer are training. Out-of-sample grading uses fresh arms.
"""
import os
os.environ["OMP_NUM_THREADS"]="1"
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from rate import u,d,mu,F,W,sd,gauss,quadratic,dump,exact,error_band
from design import chance

def sign(x):
    return np.where(x>0,1,-1)

def reports(rng,m,h,ks):
    # Reuse teacher histories across options in the assignment study only.
    n=len(h)
    p=u+h[:,None]*d
    b=m//4
    z=rng.multinomial(m,np.broadcast_to(p[:,None,:],(n,max(ks),11)))
    match=((z@F.T)*h[:,None,None])/m-mu
    w=rng.normal(0,sd,match.shape)
    out={}
    for k in ks:
        assert b%k==0
        rep=b//k
        x=match[:,:k]+w[:,:k]/np.sqrt(rep)
        g,l=gauss(m,noise=sd**2/rep)
        out[str(k)]=sign(quadratic(x,g).mean(axis=1)-l)
    return out

def anchors(rng,h):
    # 12 direct moves, or 1 noisy score table on hand zero.
    raw=rng.multinomial(12,u+h[:,None]*d)
    q=np.log((u+d)/(u-d))
    table=h[:,None]*F[:,0]+rng.normal(0,sd,(len(h),11))
    return {"raw":sign(raw@q),"ref":sign(table@F[:,0])}

def check_panel(m):
    rng=np.random.default_rng(13032000+m)
    ks=sorted(set([1,2,4,8,16,m//4]))
    z={}
    pay={}
    for _ in range(64):
        h=rng.choice([-1,1],size=512)
        guess=reports(rng,m,h,ks)
        if m==256:guess.update(anchors(rng,h))
        for k,r in guess.items():
            z.setdefault(k,[]).append(r==h)
            # pay to the two agents maximizing opposite conventional rewards
            val=[]
            for side in (1,-1):
                action=np.where(side*r>0,0,5)
                val.append((side*(W[action]@(u+d))*h))
            pay.setdefault(k,[]).append(np.stack(val,axis=1))
    ans={k:np.concatenate(v).astype(float) for k,v in z.items()}
    pay={k:np.concatenate(v) for k,v in pay.items()}
    for k in ans:
        assert np.allclose(pay[k].mean(axis=1),.75*(ans[k]-.5))
    return ans,{k:v.mean(axis=0) for k,v in pay.items()}

def buyer(i):
    # Separate match histories for every player and offered method.
    rng=np.random.default_rng(np.random.SeedSequence([13033000,i]))
    side=1 if i%2==0 else -1
    n=2048
    out={"free":0.}
    for k in ['1','64','4','raw','ref']:
        h=rng.choice([-1,1],size=n)
        if k in ('raw','ref'):
            estimates=anchors(rng,h)
        else:
            estimates=reports(rng,256,h,[int(k)])
        action=np.where(side*estimates[k]>0,0,5)
        rival=rng.multinomial(1,u+h[:,None]*d).argmax(axis=1)
        out[k]=(side*W[action,rival]).mean()
    out['copy']=out['4']
    return [out[k] for k in ('free','1','64','4','raw','ref','copy')]

def answers(dest,cores):
    dest.mkdir(parents=True,exist_ok=True)
    tests=[]
    def test(label,v,lo,hi=1.1,rate=False):
        l,h=(exact if rate else error_band)(v,.05/11)
        tests.append([label,v.mean(),l,h,lo,hi if hi<=1 else "",int(l>lo and h<hi)])
    arms=[]
    for m in [64,256,1024]:
        a,pay=check_panel(m)
        for k,y in a.items():
            expect=chance(.25/int(k),int(k)) if k.isdigit() else ''
            arms.append([m,k,y.mean(),expect,*pay[k]])
        test(f"4 at {m}",a["4"],.8261,.8661,True)
        if m==256:
            actual=pay|{"free":np.zeros(2),"copy":pay['4']}
    for k,lo in zip((1,2,8,16,256),(.03,.003,.003,.03,.20)):
        test(f"4 less {k}",a["4"]-a[str(k)],lo)
    dump(dest/'allocated.csv',['m','teachers','accuracy','normal_prediction','W','opposed'],arms)
    # Freeze total and independent random streams; chunks do not determine seeds.
    with ProcessPoolExecutor(max_workers=cores) as pool:
        ledgers=np.array(list(pool.map(buyer,range(1280),chunksize=4)))
    names=np.array(['free','1','64','4','raw','ref','copy'])
    tables=[]
    both={}
    for tag,fees in [
        ('base',[0,.10,.10,.12,5,5,5]),
        ('raised',[0,.10,.10,.18,5,5,5]),
        ('sample',[0,.10,.10,.12,.03,5,5]),
        ('reference',[0,.10,.10,.12,5,.03,5]),
        ('duplicate',[0,.10,.10,.121,5,5,.12])]:
        # Unavailable methods lose to abstention by construction.
        picked=np.argmax(ledgers-np.array(fees),axis=1)
        ctrl=names[picked]
        xp=np.array([actual[name][i%2] for i,name in enumerate(ctrl)])-np.take(fees,picked)
        realized=ledgers[np.arange(len(ctrl)),picked]-np.take(fees,picked)
        both[tag]=np.all(ctrl.reshape(-1,2)==('ref' if tag=='reference' else '4'),axis=1).astype(float)
        tables.append([tag,*[(ctrl==x).mean() for x in names],both[tag].mean(),
                       xp.mean(),realized.mean(),(xp<0).mean()])
        if tag=='base': base=ctrl
        if tag=='duplicate':assert np.array_equal(ctrl,np.where(base=='4','copy',base))
    test('buy',both['base'],.30,rate=True)
    test('price',both['base']-both['raised'],.20)
    test('reference',both['reference'],.98,rate=True)
    dump(dest/'bids.csv',['offer',*names,'joint_target','assignment_net','practice_net','loses'],tables)
    dump(dest/'allocation_tests.csv',['target','mean','low','high','min','max','pass'],tests)
    print((dest/'allocation_tests.csv').read_text(),(dest/'bids.csv').read_text())

if __name__=='__main__':
    answers(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4)
