"""Test competing valuation rules for long optional records with all paths."""
from ledger_test import *
from pathlib import Path
from office_run import output
import argparse,time
H=6
SCHED=np.array([[0,0,0,0,0,0],[1,1,1,1,1,1],[0,1,0,1,0,1],
                [1,0,1,0,1,0],[2,2,2,2,2,2]])
RULES=['raw','center','change','start','base','single']
START,END=354120,354152


def table(k,schedule):
    return 4*np.repeat(SCHED[schedule,k],4**k)[:,None]+np.arange(4)[None,:]


def squeeze(m,h,base):
    r=read(m,h,TEST[:1])[:,1,0]
    v=(r-base[0])/max(.0001,base[1]-base[0])
    return m.source(tens(2*np.clip(v,0,1)-1))


@torch.no_grad()
def branch(m,z,schedule,kind):
    a=[]
    w=z.copy()
    if isinstance(m,Learner):
        h=m.source(tens(z))
        base=read(m,m.source(tens(np.array([-1.,1.]))),TEST[:1])[:,1,0]
    for j in range(H+1):
        y=fair(z,TEST)
        p=r=None
        if j<H:
            ix=table(j,schedule)
            bills,v=reference(z)
            p=np.take_along_axis(bills,ix,axis=1)
            z=np.take_along_axis(v,ix,axis=1).ravel()
        if kind=='exact':
            u,r=y,p
        elif kind=='linear':
            likelihood,slopes=m
            ave=TEST.mean(1)
            u=np.clip(ave+w[:,None,None]*(slopes@(TEST-ave[:,None]).T),0,1)
            if j<H:
                high=(1+w[:,None])*.5*likelihood[1][ix]
                r=high+(1-w[:,None])*.5*likelihood[0][ix]
                w=np.clip(2*high/np.maximum(1.e-10,r)-1,-1,1).ravel()
        else:
            u=read(m,h,TEST)
            if j<H:
                r=np.take_along_axis(belief(m,h),ix,axis=1)
                h=m.step(h.repeat_interleave(4,dim=0),tens(CODE[ix.ravel()]))
                if kind=='back':
                    h=squeeze(m,h,base)
        a.append((y,p,u,r))
    return a


def avg(x,p):
    return (x.reshape(-1,4)*p).sum(1)


def val(u):
    return .5*(u**2).mean((1,2))


def choose(a,fee,rule,oracle=False,true_transition=False):
    H0=len(a)-1
    choices={}
    y0,p0,u0,r0=a[0]
    endstyle=rule in ('raw','start','base')
    for j in reversed(range(H0+1)):
        y,p,u,r=a[j]
        if oracle:
            u=y
        if oracle or true_transition:
            r=p
        if endstyle:
            if rule=='raw':
                terminal=val(u)
            elif rule=='base':
                terminal=val(u-TEST.mean(1))
            else:
                terminal=val(u-np.repeat(y0 if oracle else u0,4**j,axis=0))
        else:
            terminal=np.zeros(len(y))
        if j==H0:
            next_value=terminal
        else:
            next_gain=avg(next_value,r) if rule!='single' else 0.
            future=next_gain-np.repeat(fee[:,j],4**j)
            if not endstyle:
                t=prev.reshape(-1,4,2,2)
                center=u if rule=='change' else (t*r[:,:,None,None]).sum(1)
                future+=avg(val((t-center[:,None,:,:]).reshape(-1,2,2)),r)
            choices[j]=future>terminal+1.e-13
            next_value=np.maximum(terminal,future)
            if not endstyle:
                next_value=next_value.clip(0,.125)
        prev=u
    return choices,next_value


def settle(a,fee,policy):
    H0=len(a)-1
    for j in reversed(range(H0+1)):
        y,p,u,r=a[j]
        optimal=val(y)
        cost=val(y-u)
        if j==H0:
            total=optimal
            regret=cost
            n=np.zeros_like(cost)
            paid=n.copy()
        else:
            book=policy[j]
            f=np.repeat(fee[:,j],4**j)
            total=np.where(book,avg(total,p)-f,optimal)
            regret=np.where(book,avg(regret,p),cost)
            n=np.where(book,1+avg(n,p),0)
            paid=np.where(book,f+avg(paid,p),0)
    benefit=total-val(a[0][0])
    return dict(gain=benefit-regret,ideal=benefit,loss=regret,times=n,spend=paid)


def assess(m,kind,seed,n=16):
    g=np.random.default_rng(seed+57433)
    sch=np.repeat(np.arange(len(SCHED)),n)
    z=g.uniform(-1,1,len(sch))
    fee=g.uniform(.001,.012,(len(z),H))
    a=branch(m,z,sch,kind)
    o,v=choose(a,fee,'start',True)
    assert np.max(abs(v-choose(a,fee,'center',True)[1]))<1.e-10
    star=settle(a,fee,o)['ideal']
    assert abs(v-star).max()<1.e-10
    informative=sch<4
    out=dict(opt=star[informative].mean())
    for rule in RULES:
        pol,_=choose(a,fee,rule)
        b=settle(a,fee,pol)
        for key,result in b.items():
            out[rule+'_'+key]=result[informative].mean()
        out[rule+'_blind']=b['gain'][~informative].mean()
        out[rule+'_blind_buy']=pol[0][~informative].mean()
        out[rule+'_book']=pol[0][informative].mean()
        out[rule+'_regret']=np.mean(star[informative]-b['ideal'][informative])
        truth=choose(a,fee,rule,true_transition=True)[0]
        out[rule+'_accurate']=settle(a,fee,truth)['gain'][informative].mean()
        assert np.all(b['ideal']<=star+1.e-8)
    # Independent non-adaptive verdict paths to expose drift even on states
    # the learned policy ceased buying. Weight by true record probabilities.
    mass=np.ones(len(z))
    for j,(y,p,u,r) in enumerate(a):
        out['mae'+str(j)]=mass@abs(y-u).mean((1,2))/len(z)
        if j<H:
            mass=(mass[:,None]*p).ravel()
    return out


def run(seed,folder,steps=4800,verbose=False):
    f=folder/f'stops{seed}.csv'
    if f.is_file():
        return
    start=time.monotonic()
    rows=[]
    for kind in ['one','both','many','back','linear','exact']:
        if kind=='one':
            m=train(seed,steps=steps)
        elif kind=='both':
            m=train(seed,steps=steps,tilt=True,replay=True)
        elif kind=='many':
            m=train(seed,d=8,steps=steps)
        elif kind=='linear':
            m=fit_linear(seed,steps,384)
        elif kind=='exact':
            m=None
        r=assess(m,kind,seed)
        if verbose:
            print(kind,*(round(r[k],6) for k in ['opt','mae6']+[j+'_gain' for j in RULES]
                         +[j+'_blind_buy' for j in ('raw','center','start')]),flush=True)
        rows.append(dict(seed=seed,arm=kind,**r))
    output(f,rows)
    print('finished',seed,round(time.monotonic()-start,2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--steps',type=int,default=4800)
    p.add_argument('--verbose',action='store_true')
    a=p.parse_args()
    a.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(a.start,a.end):
        run(seed,a.folder,a.steps,a.verbose)
