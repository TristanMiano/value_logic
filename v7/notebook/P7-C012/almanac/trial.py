"""P7-C012. Codex GPT-6. Predeclared trials of editing a single record.
Run from here. Give a private scratch path for saved decision surfaces.
"""
import argparse
from pathlib import Path
import csv
import numpy as np
from scipy.stats import t as student
from life import Buyer,City,learn,replace,t,shifts

N,M=32,48
SEED=1352400
# Width, architecture, early fee, side use, hidden depth
A=(0,'heads',.003,0.,1)
ARMS=dict(a=A,n=(*A[:2],.036,0.,1),e=(*A[:2],.080,0.,1),
          u=(*A[:3],1.,1),d=(0,'decode',.003,0.,1),du=(0,'decode',.003,1.,1),
          g=(0,'gate',.003,0.,1),
          mid=(*A[:2],.036,.35,1),thin=(*A[:2],.036,.35,1),
          flat=(*A[:2],.036,.35,1),
          h1=(1,'heads',.003,0.,1),h3=(3,'heads',.003,0.,1),
          h16=(16,'heads',.003,0.,1),s1=(1,'single',.003,0.,1),
          s3=(3,'single',.003,0.,1),s16=(16,'single',.003,0.,1),
          s8x2=(8,'single',.003,0.,2))


def teach(block,arm):
    width,kind,c,extra,depth=ARMS[arm]
    city=City(use=extra,spread={'flat':0.,'thin':.01}.get(arm,.08))
    net=Buyer(SEED+block,M,width,kind,depth)
    learn(net,replace(city,price=c),400)
    early=net().detach().numpy()
    learn(net,city,700)
    return net,early,city


def kernels(net):
    # Compare exactly the same six work inputs, including both blanks.
    for x in net(features=True):
        if net.kind=='single':x=x[:,::3]
        z=x.detach().numpy().astype(float)
        z=z-z.mean(1,keepdims=True)
        k=z@z.transpose(0,2,1)
        yield k/np.maximum(1e-12,np.linalg.norm(k,axis=(1,2),keepdims=True))


def run(out,start,end):
    out.mkdir(parents=True,exist_ok=True)
    for block in range(start,end):
        data={}
        for arm in ARMS:
            net,y0,city=teach(block,arm)
            data[arm]=net().detach().numpy()
            data[arm+'_early']=y0
            for i,k in enumerate(kernels(net)):
                data[arm+str(i)+'k']=k
        np.savez_compressed(out/('shifts%02d.npz'%block),**data)
        print(block,flush=True)


def cost(z,x):
    y=np.clip(z,-2.,2.)
    return ((z-y)**2+(y-x)**2)/8.


def decisions(a):
    z=np.asarray(a,float)
    return z[:,:,0].reshape(-1,3,2),.08*z[:,:4,1].reshape(-1,2,2),.016*z[:,1::2,2]


def ledger(a,extra=0.,price=.036,reload=.004):
    """Enumerate first and second work bids, charges and actual earnings.
    The calculations use fixed charges, no forced outages, and settle ties
    in favor of no edit. First-encounter law is independent of wages.
    """
    x,off,on=decisions(a)
    clear=off>price
    reopen=on>reload
    u=x[:,:2]
    v=x[:,2:]
    wage=np.array([.2,1.8])[None,:,None]
    first=np.where(clear,v,u)
    first_extra=np.where(clear,v[:,:,1:],u[:,:,1:])
    restore=np.where(clear,reopen[:,2:,None],reopen[:,:2,None])
    second=np.where(clear & ~restore,v[:,:,1:],u[:,:,1:])
    l1=cost(first,wage*[0.,1.])
    l2=.2*cost(second,wage)
    l3=extra*cost(first_extra,wage)
    avg=lambda z:(z*np.array([.3,.2])).sum((1,2))
    err=avg(l1+l2+l3)
    fees=avg(price*clear+reload*restore)
    total=err+fees
    # Counterfactual edits at the same duty and pay. A blank-to-mode rewrite
    # on selective policies has no access to records. Even off policy use
    # the most frequent normal fixed-price omitted wage and report its loss.
    pc=clear@np.array([.6,.4])
    prob=pc.mean(1)
    ph=pc[:,1]/np.maximum(pc.sum(1),1e-14)
    write=u[np.arange(len(a)),(ph>.5).astype(int),1,None,None]
    gap=.2*(cost(v[:,:,1:],wage)-cost(u[:,:,1:],wage))
    lift=avg(clear*gap)
    write_excess=avg(clear*.2*(cost(write,wage)-cost(u[:,:,1:],wage)))
    ideal=avg(clear*.2*cost(v[:,:,1:],wage))
    information=.064*prob*ph*(1.-ph)
    use=ideal-information
    assert use.min()>-1e-9
    f=clear[:,:,0]
    e=f.sum(1)
    selective=(e==1)&~clear[:,:,1].any(1)
    invert=(e==0)&(clear[:,:,1].sum(1)==1)&~reopen.any(1)
    h=f[:,1].astype(int)
    locked=np.arange(len(a))
    # Strict margins for all normal contracts. Check fees even at endpoints.
    margin=np.all(np.where(clear,off>.040,off<.032),axis=(1,2))
    low_reopen=(on[:,:2]<.002).all(1)
    loading=(on[:,2]>.006)&low_reopen
    no_read=(on[:,2]<.002)&low_reopen
    precise=np.abs(first-wage*[0.,1.]).max((1,2))<.05
    precise&=np.abs(second-wage).max((1,2))<.05
    if extra:
        precise&=np.abs(first_extra-wage).max((1,2))<.05
    code=selective&margin&precise&loading
    word=selective&margin&precise&no_read
    both=code|word
    robust=(~clear.any((1,2)))&margin&low_reopen&precise
    # Deny removal, or deny both administrative options entirely.
    full_earn=avg(cost(u,wage*[0,1])+(.2+extra)*cost(u[:,:,1:],wage))
    opposed=abs(u[locked,h,0]-(2*h-1)*1.6)<.10
    counter=(np.abs(v[:,0,1]-np.where(h,.2,1.8))<.10)
    return dict(loss=total,work=err,charges=fees,uneditable=full_earn,
                removing_both_hurts=full_earn-total>.01,reload_value=lift,
                perfect_information=information,implementation=use,
                synthetic_gap=write_excess,selective=selective,reads=prob*reopen[:,2],
                access=prob,active_clear=f.mean(1),
                none=(e==0),one=(e==1),all=(e==2),needed=clear[:,:,1].mean(1),
                invert=invert,near_middle=invert&(total<.029),
                robust=robust,precise=precise,code=code,word=word,any_code=both,
                code_hi=code&f[:,1],code_lo=code&f[:,0],paid_signal=code&opposed&counter,
                sign_pred=opposed&both,
                useless=(restore&~clear).any((1,2)),some=clear.any((1,2)),
                early_one=np.where(selective,2*h-1,0))


def detail(a,early,extra,spread=.08):
    v=ledger(a,extra)
    d=ledger(early,extra)
    v['switched']=(v['early_one']!=d['early_one'])
    v['old']=d['selective']
    v['samecode']=(~v['switched']) & v['selective']
    c=City(use=extra,spread=spread)
    z=t.tensor(a)
    typical=shifts(z,replace(c,spread=0.)).numpy()
    broad=shifts(z,c).numpy()
    out={k:np.mean(x) for k,x in v.items()}
    out.update(ordinary=typical.mean(),school=broad.mean())
    return out

# Estimate contrast = left - right at a given statistic. Primary directional
# predictions checked with two-sided simultaneous intervals.
TESTS=[
    ('a',None,'code',1,.36),
    ('a',None,'code_hi',1,.10),
    ('a',None,'code_lo',1,.10),
    ('a',None,'paid_signal',1,.33),
    ('a','e','code',1,.34),
    ('a','n','code',1,.28),
    ('e','a','loss',1,.0035),
    ('a','e','uneditable',1,.025),
    ('a','u','selective',1,.28),
    ('d',None,'word',1,.65),
    ('d','a','code',-1,-.25),
    ('du','u','selective',1,.65),
    ('du',None,'word',1,.70),
    ('g',None,'robust',1,.48),
    ('g',None,'some',1,.12),
    ('g','a','loss',-1,-.008),
    ('h3','g','some',-1,-.09),
    ('h16',None,'robust',1,.92),
    ('s16',None,'robust',1,.78),
    ('s16','s1','robust',1,.24),
    ('s8x2','s16','some',1,.05),
    ('mid',None,'near_middle',-1,.05),
    ('thin','mid','near_middle',1,.012),
    ('flat','thin','loss',1,.002),
]


def write(out,name,rows):
    with (out/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:'%.10g'%v if isinstance(v,(np.floating,float)) else v
                        for k,v in row.items()})


def summary(out,dest):
    dest.mkdir(parents=True,exist_ok=True)
    whole={a:[] for a in ARMS}
    rows,paired=[],[]
    for j in range(N):
        with np.load(out/('shifts%02d.npz'%j)) as z:
            for arm,spec in ARMS.items():
                a=z[arm]
                extra=spec[3]
                spread={'flat':0.,'thin':.01}.get(arm,.08)
                rec=detail(a,z[arm+'_early'],extra,spread)
                rows.append(dict(block=j,arm=arm,**rec))
                whole[arm].append(rec)
                if spec[0]:
                    x,e,r=decisions(a)
                    for i in range(spec[4]):
                        k=z[arm+str(i)+'k']
                        joint=np.sum(k[0::2]*k[1::2],axis=(1,2))
                        # Input-by-input comparison of work, then all admin orders.
                        work=np.clip(x[:,:2],-2,2)
                        rmse=np.sqrt(((work[::2]-work[1::2])**2).mean((1,2)))
                        decisions_m=np.column_stack(((e>.036).reshape(M,-1),r>.004))
                        same=np.all(decisions_m[::2]==decisions_m[1::2],1)
                        paired.append(dict(block=j,arm=arm,layer=i+1,cka=joint.mean(),
                                           q10=np.quantile(joint,.1),work_rmse=rmse.mean(),
                                           same_admin=same.mean()))
    table=[]
    for arm,blocks in whole.items():
        table.append(dict(arm=arm,**{k:np.mean([b[k] for b in blocks]) for k in blocks[0]}))
    rows2=[]
    q=student.ppf(1-.05/(2*len(TESTS)),N-1)
    for a,b,k,s,margin in TESTS:
        x=np.array([r[k] for r in whole[a]])
        if b is not None:x=x-np.array([r[k] for r in whole[b]])
        mu=x.mean()
        d=q*x.std(ddof=1)/np.sqrt(N)
        rows2.append(dict(left=a,right=b or '-',measure=k,direction='>' if s==1 else '<',
                          threshold=margin,estimate=mu,low=mu-d,high=mu+d,
                          passed=int(s*mu-d>s*margin)))
    write(dest,'blocks.csv',rows)
    write(dest,'policies.csv',table)
    write(dest,'tests.csv',rows2)
    write(dest,'pairs.csv',paired)
    print(sum(r['passed'] for r in rows2),len(rows2))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=['run','score'])
    p.add_argument('scratch',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=[0,N])
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    if a.task=='run':run(a.scratch,*a.blocks)
    else:summary(a.scratch,a.dest)
