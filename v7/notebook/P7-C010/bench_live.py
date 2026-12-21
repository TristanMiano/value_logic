"""Paid hearings in retirement. The new ledger is accurate in every arm."""
from pathlib import Path
from math import comb
import sys
import numpy as np
from base import table,grade,random,check_finite
from bench_fit import LEVELS,DUES,basic,loss,price,it,fixed
from bench_jobs import KEYS

T=128
B=2048


def reload(out,m):
    with np.load(out/'scratch'/f'bench_{m}.npz') as f:
        np.testing.assert_equal(f['keys'],KEYS)
        vals={tuple(map(int,name[1:].split('_'))):f[name] for name in f.files
              if name.startswith('v')}
        return f['p'],vals


def witness():
    # All hearings concern hidden fair bits. Tests are private and paired.
    # The witness either accepts a small reduction in own income to report
    # correctly, or follows a comparable contingent reward, otherwise chance.
    bit=np.array([0,0,1,1])
    coin=np.array([0,1,0,1])
    for opposed in (0,1):
        target=bit^opposed
        for required in (False,True):
            success=[]
            for stake in (0.,1.):
                ready=(stake*.5>.25)
                # A court subsidy .60 if correct, privately paid by the court.
                # Gross marginal value against a fair coin is half the stake.
                compelled=required and .60*.5>.25
                answer=bit if ready or compelled else coin
                order=answer^opposed
                success.append(1.20*np.mean(order==target))
            assert success[1]-success[0]==(0. if required else .60)
    return .60


def hearing(y,m,u0,mode='cash',b=B,n=T,stream=0):
    # Generate even unused hearings and keep streams for each role separate.
    # Within each arm the dates, buyers and roles receive independent panels.
    # The same key stream IDs need not pair every draw across interventions
    # (different multinomial consumption). Pair on buyer and history.
    assert y.shape==(len(KEYS),m+3)
    assert m%2==1
    seed=[random(r,43,m,stream) for r in range(2)]
    k=np.arange(m+1)
    coef=np.array([comb(m,i) for i in k],float)
    prices=np.empty((len(y),n+1,2))
    prices[:,0,0]=witness()
    prices[:,0,1]=.35 if mode=='start' else u0
    fees=np.zeros((len(y),n))
    for j in range(n):
        old=prices[:,j]
        use=old[:,1]>DUES
        if mode=='force':
            use=np.ones_like(use)
        else:
            fees[:,j]=DUES*use
        for r in range(2):
            p=np.clip(.5+.5*old[:,r,None],0.,1.)
            mass=coef*p**k*(1-p)**(m-k)
            np.testing.assert_allclose(mass.sum(1),1.,atol=1e-11)
            count=seed[r].multinomial(b,mass)
            # Correct direct scores are exactly tied: one comparison each way.
            ballot=(count*y[:,1:-1]).sum(1)/b
            frac={'small':.05,'large':.25}.get(mode,0.)
            if mode=='interrupt' and j==63:
                frac=1.
            if mode=='certificate':
                frac=1.
            # Divert the indicated share of authority to the direct record.
            # Exact mixing by lot when pricing the continuation.
            prices[:,j+1,r]=np.where(use,ballot*(1.-frac),0.)
    check_finite(prices)
    assert np.max(abs(prices))<=1.+1e-8
    if mode!='force':
        assert not np.any(np.diff(fees,axis=1)>0.)
    return prices,fees


def rate(prices,fees,extra=False):
    x=prices[:,-8:].min(1)
    act=x[:,0]>.2
    keep=x[:,1]>.2
    joint=act&keep
    ans=dict(act=act,keep=keep,joint=joint,
             pair=np.repeat(joint[::2]&joint[1::2],2),
             last=prices[:,-1,1]>DUES,fee=fees.sum(-1),
             minfee=x.min(-1),excess=(x.min(-1)-.2))
    if extra:
        for j in (0,1,4,8,16,32,64,96,128):
            w,a=prices[:,j].T
            ans.update({f'w{j}':w,f'a{j}':a,f'live{j}':a>DUES,
                        f'paid{j}':(a>.2)&(w>.2)})
    return ans


def replay(out,independent=False):
    for m in LEVELS:
        pure,fits=reload(out,m)
        for (w,h),y in fits.items():
            risk=loss(y,m)
            gain=float(price(m))+loss(pure,0)-risk
            stream=100000*(3+w)+h if independent else 0
            z,fees=hearing(y,m,gain,stream=stream)
            # The never-exposed baseline prices both roles at zero.
            assert y.shape[1]==m+3
            r=rate(z,fees,True)
            k=np.arange(m+1)
            slope=y[:,1:-1]@np.array([comb(m,i)*(2*i-m)/2**m for i in k])
            a=fixed(y,m,gain)
            h0=fixed(y,m,np.full(len(KEYS),.6))
            determ=(a>.2)&(h0>.2)
            r.update(advantage=gain,regret=risk,slope=slope,estimate=determ,
                     error=determ!=r['joint'],early=gain>DUES,
                     strong=(slope>1.),predmiss=(slope>1.)!=r['joint'])
            if not independent:
                np.savez_compressed(out/'scratch'/f'life{m}_{w}_{h}.npz',
                                p=z,initial=gain,pay=fees)
            yield (m,w,h,'cash'),r
            if (w,h)!=(24,1024):
                continue
            for j,mode in enumerate(('start','force','small','large','interrupt','certificate')):
                x,t=hearing(y,m,gain,mode,stream=stream+j+1 if independent else 0)
                if mode=='interrupt' and not independent:
                    assert np.array_equal(z[:,:64],x[:,:64])
                yield (m,w,h,mode),rate(x,t,True)
        print('done',m,flush=True)

def evaluate(out,independent=False):
    prefix='repanel' if independent else 'bench'
    bank={}
    rows=[]
    for (m,w,h,s),r in replay(out,independent):
        bank[m,w,h,s]=r
        row=dict(m=m,width=w,updates=h,mode=s)
        row.update({k:z.mean() for k,z in r.items()})
        for f in ('slope','regret','advantage','error','estimate','early','strong','predmiss'):
            if f not in row:
                row[f]=''
        for t in (10,50,90):
            row['min'+str(t)]=np.percentile(r['minfee'],t)
        rows.append(row)
    table(out,prefix,rows)
    def v(m=13,w=24,s='cash',k='joint'):
        return bank[m,w,1024 if w>0 else 0,s][k].reshape(-1,2).mean(1)
    tests=[]
    def ask(k,x,t):
        tests.append((k,x,'>',t))
    ask('joint',v(),.75)
    ask('short',v()-v(5),.70)
    ask('long',v()-v(31),.35)
    ask('pair',v(k='pair'),.55)
    ask('narrow',v()-v(w=1),.65)
    ask('linear',v()-v(w=-1),.70)
    ask('capacity',v(31,4)-v(31),.12)
    ask('skill4',v(31,4,k='regret')-v(31,k='regret'),.0002)
    ask('skill1',v(31,1,k='regret')-v(31,k='regret'),.002)
    ask('value',v(31,k='advantage')-v(k='advantage'),.002)
    ask('endowment',v(31,s='start')-v(31),.35)
    ask('large',v()-v(s='large'),.60)
    ask('small',v(s='small'),.65)
    ask('interrupt',v()-v(s='interrupt'),.70)
    ask('force',v(31,s='force',k='act'),.65)
    grade(out,prefix+'_tests',tests,KEYS[::2])


if __name__=='__main__':
    evaluate(Path(sys.argv[1]),'--independent' in sys.argv)
