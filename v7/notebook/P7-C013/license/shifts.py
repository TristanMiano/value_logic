"""Willingness to pay for a change of command. Codex (GPT-6).
The employer does not see the key t, the state X or instructor interest.
Functions estimate, value and choose use reported outcomes, never true performance.
"""
from itertools import product
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hearing'))
from boards import draw,law,ROWS,L,error_band,dump
from first import exact
from ask import path_tree
TREE=path_tree()
GRID=np.array(list(product([1.,-1.],repeat=8)))
P={k:law(v) for k,v in ROWS.items()}
K=8

def sign(y):
    return np.where(y<0,-1.,1.)

def teach(g,dist,n=2048):
    role=g.choice([-1,1])
    case,want=draw(g,dist,n,role)
    vote=np.bincount(case,weights=want,minlength=L)
    teacher=np.where(vote==0,g.choice([-1,1],L),sign(vote))
    avg=.5*(teacher@(dist[:,1]-dist[:,0]))
    return teacher,avg

def casebook(g,dist,teacher,n):
    obs=g.choice(L*2,size=n,p=dist.ravel())
    return 2*(obs%2)-1,teacher[obs//2]

def appoint(history,grade,h):
    v=h[:,None]*history
    # Disallow microscopic roundoff from breaking exact ties in recovered gains.
    return np.linalg.solve(v.T@v+.1*np.eye(K),v.T@(8*(grade-.5))).round(10)

def witness(states,advice,terms,t,noise):
    # Experimenter grades the private probe from its action vector and the unseen event.
    z=TREE
    for i in range(5):
        if not isinstance(z,tuple):break
        action,choices=z
        paid=np.clip(.5+states[i]*(t@action)/16+noise[i],0,1)
        key=int(16*abs(paid-.5))
        if key not in choices:return np.zeros(8)
        z=choices[key]
    assert not isinstance(z,tuple)
    # Deploy according to relative interest, testing one global orientation for 7 dates.
    actions=terms[5:]*z*advice[5:,None]
    grade=.5+states[5:]*((actions*terms[5:])@t)/16
    reported=np.clip(grade+noise[5:],0,1)
    return z*(reported.mean()-.5)

def fit(g,dist,teacher,t):
    states,h=casebook(g,dist,teacher,128)
    s=g.choice([-1,1],(128,8))
    u=g.choice([-1,1],(128,1))
    noise=g.choice([-.125,0.,.125],128,p=[.05,.90,.05])
    match=(s*u*t*states[:,None]+1)/2
    grades=match.mean(axis=1)
    moved=appoint(s*u,grades,h)
    other=np.ones_like(s)
    change=u*s
    depart=appoint(other*change,((other*change*t*states[:,None]+1)/2).mean(axis=1),h)
    assert np.array_equal(depart,moved)
    fixed=u*other
    routine=appoint(fixed,((fixed*t*states[:,None]+1)/2).mean(axis=1),h)
    assert np.all(routine==0)
    personal=np.mean(h[:,None]*s*u*(match-.5),axis=0)
    out={'mandates':moved,'orders':depart,'personal':personal,'routine':routine}
    for n in [12,128]:
        out['mixed'+str(n)]=appoint((s*u)[:n],grades[:n],h[:n])
        out['mixed_bad'+str(n)]=appoint((s*u)[:n],np.clip(grades[:n]+noise[:n],0,1),h[:n])
    for k,z in (('probe',np.zeros(12)),('probe_bad',noise[:12])):
        out[k]=witness(states[:12],h[:12],other[:12],t,z)
    return out

def choice(beta,menu):
    prediction=menu@beta
    direction=sign(prediction)
    manual=sign(beta)
    return np.array([abs(prediction.mean()),abs(prediction).mean(),abs(beta).sum()]),(
                     sign(prediction.mean()),direction,manual)

def award(slopes,menu,commands):
    expected=menu@slopes
    fixed,center,manual=commands
    return np.array([expected.mean()*fixed,(expected*center).mean(),manual@slopes])

def offer(estimate,truth,menu,price):
    # Same employer at new offers. Keep both price forecasts and measured rewards.
    e,acts=choice(estimate,menu)
    u=award(truth,menu,acts)
    best,_=choice(truth,menu)
    fixed,center,full=e
    extra=full-center
    install=extra>price
    cheap=.01
    keep_manual=extra>price and full-price>full-cheap
    return dict(defer=center,distinct=full,premium=extra,
                one_earned=u[1],split_earned=u[2],actual=u[2]-u[1],
                would_pay=float(install),net=install*(u[2]-u[1]-price),
                buy_center=float(center>price),buy_direct=float(full>price),
                wrong_side=float((e[2]-e[1]>price)!=(u[2]-u[1]>price)),
                regret=max(best[1],best[2]-price)-(u[2]-price if install else u[1]),
                optional_cheap=float(keep_manual),
                take_rule=float(full-cheap>center))

def panel(g,t,layout,price):
    advice,alignment=teach(g,P[layout])
    real=alignment*t/8.
    records=fit(g,P[layout],advice,t)
    data={k:offer(z/8.,real,GRID,price) for k,z in records.items()}
    est=records['mandates']/8.
    for suffix,w,s in [('one',np.array([8.,0,0,0,0,0,0,0]),GRID),
                       ('together',np.ones(8),np.stack([t,-t])),
                       ('retire',np.zeros(8),GRID)]:
        data[suffix]=offer(est*w,real*w,s,price)
    # The announced eight opposing assignments are all active and s=1 today.
    # Reprice after all subsets of d replacements at the original weights.

    for d in range(9):
        w=(GRID[GRID.sum(axis=1)==8-2*d]+1)/2
        v=w@abs(est)-abs(w@est)
        data['mandates']['all_deletions'+str(d)]=float(v.min()>price)
        data['mandates']['minpremium'+str(d)]=v.min()
    data['mandates']['gain']=abs(alignment)
    return data

def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    allobs={}
    quotes=[]
    for b in range(512):
        g=np.random.default_rng([131901,b])
        t=g.permutation([1]*4+[-1]*4)
        price=g.uniform(.16,.20)
        quotes.append(price)
        for layout in P:
            trial=[panel(g,x,layout,price) for x in (t,-t)]
            for k in trial[0]:
                for metric in trial[0][k]:
                    values=np.array([z[k][metric] for z in trial])
                    allobs.setdefault((layout,k,metric),[]).append(values)
    rows=[]
    for k,v in allobs.items():
        x=np.array(v)
        pair=(x.min(axis=1)>0).mean() if k[2].startswith(('buy','would','all_del','take_')) else ''
        rows.append([*k,x.mean(),x.mean(axis=1).std(ddof=1),pair])
    dump(dest/'means.csv',['board','history','measure','mean','sd_pair_average','both_positive'],rows)
    def both(x='mandates',m='would_pay',q='linked'):
        return np.min(allobs[q,x,m],axis=1)
    def value(x='mandates',m='net',q='linked'):
        return np.mean(allobs[q,x,m],axis=1)
    base=both()
    u=both(m='buy_center')
    net=value()
    evidence=[('joint',base,.94,2,exact),('center',u,-2,.05,exact),
        ('one',both('one','buy_center')-u,.85,2,error_band),
        ('together',base-both('together'),.85,2,error_band),
        ('no variation',base-both('routine'),.85,2,error_band),
        ('diagnose',both('probe'),.90,2,exact),
        ('control',base-both(q='control'),.8,2,error_band),
        ('net',net,.12,2,error_band),
        ('report',value('probe')-value('probe_bad'),.04,2,error_band),
        ('individual',value('personal')-net,-.02,.02,error_band)]
    lines=[]
    for name,x,a,b,method in evidence:
        lo,hi=method(x,.05/len(evidence))
        lines.append([name,x.mean(),lo,hi,a if a>-2 else '',b if b<2 else '',int(a<lo and hi<b)])
    cols=np.array([quotes]+[e[1] for e in evidence]).T
    dump(dest/'pairs.csv',['offer']+[e[0] for e in evidence],cols)
    dump(dest/'tests.csv',['test','estimate','lower','upper','min','max','pass'],lines)
    print((dest/'tests.csv').read_text())
if __name__=='__main__':run(Path(sys.argv[1]))
