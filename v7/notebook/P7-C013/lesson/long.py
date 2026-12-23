"""Approximating two returns over long contracts. P7-C013, Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtr
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump,error_band,exact
P,B,C=.5,.40,.25
G=B-C
A,D=G*P,C*(1-P)
L,M=1024,1024
KEY=135301

def design(t,triangle):
    p=(len(t)-t) if triangle else np.ones(len(t))
    p=p/p.sum()
    x=t/len(t)
    a,b=p@x,p@(x*x)
    w=p*(b-a*x)/(b-a*a)
    assert abs(w.sum()-1)<1e-10 and abs(w@t)<1e-8
    return w

def profile(l,k,regime):
    t=np.arange(l)
    if regime=='short':f=np.where(t*3<=2*l,27/8,0)
    elif regime=='long':f=np.where(t*3>2*l,27/19,0)
    else:f=np.ones(l)
    h=k*f/l**2
    assert np.max(h)<1
    return t,h

def pop(l,k,regime,triangle):
    t,h=profile(l,k,regime)
    w=design(t,triangle)
    q=1-h
    H=np.divide(-q*np.expm1(t*np.log1p(-h)),h,out=t.astype(float),where=h>0)
    pay=w@(A*(1+H)-D)
    skip=w@np.maximum(0,A*H-q*D)
    return [pay,skip,C+pay-skip,C+pay-max(skip,0),np.mean(t-H),
            -np.expm1(t*np.log1p(-h)).mean()]

def lost(rng,count,h,t):
    # For each cell sample the number interrupted, then the date of the
    # first missed performance for each interrupted contract.
    s=np.log1p(-h)
    prob=-np.expm1(t*s)
    dropped=rng.binomial(count,prob)
    at=np.repeat(np.arange(count.size),dropped.ravel())
    dates=at%len(t)
    u=rng.random(len(at))*prob[dates]
    # number of still-completed later dates, before first missed date
    survived=(np.log1p(-u)/s[dates]).astype(int)
    assert np.all((survived>=0)&(survived<t[dates]))
    def total(w):
        return np.bincount(at,weights=w,minlength=count.size).reshape(count.shape)
    return total(t[dates]-survived),total(survived==0),dropped

def history(k,r,regime):
    t,h=profile(L,k,regime)
    seed=[KEY,k,r]
    m=np.random.default_rng(seed+[0]).binomial(r,P,(M,L))
    rng=np.random.default_rng(seed+[1+int(regime=='long')])
    miss_g,_,drop_g=lost(rng,m,h,t)
    miss_b,first_b,drop_b=lost(rng,r-m,h,t)
    # Net returns with optimal continuation. Receipt after accepting reveals
    # the type. After declining one can first try on the next date if live.
    good_days=t*m-miss_g
    play=(G*(m+good_days)-C*(r-m))/r
    q=1-h
    next_h=np.divide(-np.expm1(t*np.log1p(-h)),h,out=t.astype(float),where=h>0)
    later=A*next_h>D
    wait=(G*good_days-C*(r-m-first_b))/r*later
    # Adjust both labels on the same history. Only their conditional means
    # are required. The correction does not use the known probability P.
    phat=m.sum(1)/(L*r)
    change=(m/r-phat[:,None])*(B+G*t)
    extra={'lost':(miss_g+miss_b).mean(1)/r,'interrupt':(drop_g+drop_b).mean(1)/r,
           'current':B*phat,'current_pay':B*phat>C}
    return play,wait,change,extra

def fit(observed,triangle):
    play,wait,change,extra=observed
    w=design(np.arange(L),triangle)
    baseline=play@w
    refuse=wait@w
    delta=change@w
    bid=baseline-refuse+C
    out=dict(extra,ordinary=bid,ordinary_pay=bid>C)
    for k,y,s in [('raw',baseline,refuse),('adjust',baseline-delta,refuse-delta)]:
        # Near-zero roundoff is treated as indifference.
        price=C+y-np.maximum(s,0)
        out[k+'_exit']=price
        out[k+'_play']=y
        out[k+'_skip']=s
        out[k+'_pay']=price>C+1e-10
    return out

def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    fits={}
    configs=[(k,r,'uniform') for k in (4,16) for r in (1,8,64,1024)]
    configs.extend((k,r,'uniform') for k in (0,8) for r in (1,64))
    configs.extend([(10,512,'uniform'),(5,256,'short'),(5,256,'long')])
    stats=[]
    for k,r,v in configs:
        hist=history(k,r,v)
        for tri in ((False,True) if k==10 else (False,)):
            result=fit(hist,tri)
            key=(k,r,'weight' if tri else v)
            fits[key]=result
            for label,data in result.items():
                stats.append([*key,label,data.mean(),data.std(ddof=1)])
    dump(dest/'means.csv',['lambda','r','schedule','metric','mean','sd'],stats)
    reference=[]
    for l in (20,64,256,1024,4096,16384):
        for k,r,v in fits:
            row=[l,k,v,*pop(l,k,v,v=='weight')]
            if row not in reference:reference.append(row)
    dump(dest/'population.csv',['l','lambda','schedule','play','skip','bid','exit','lost',
         'interrupt'],reference)
    get=lambda k,r,s,v='uniform':fits[k,r,v][s]
    tests=[]
    def enter(tag,x,lo,hi=2,binary=True):
        interval=exact if binary else error_band
        a,b=interval(x,.05/14)
        tests.append((tag,x,x.mean(),a,b,lo,hi,int(a>lo and b<hi)))
    for k in (4,16):enter('ordinary'+str(k),get(k,1,'ordinary_pay'),.98)
    for k in (4,16):enter('half'+str(k),get(k,1,'raw_pay'),.39,.61)
    for k in (4,16):
        e=(get(k,64,'adjust_pay')*1.-get(k,64,'raw_pay'))*np.sign(k-8)
        enter('scale'+str(k),e,.28,binary=False)
    enter('low',~get(4,64,'adjust_pay'),.94)
    enter('high',get(16,64,'adjust_pay'),.94)
    for k in (4,16):
        p=ndtr((A-D+A*k/12)/(G*np.sqrt(8*P*(1-P)/15)))
        enter('normal'+str(k),get(k,1024,'raw_pay'),p-.11,p+.11)
    enter('weight',get(10,512,'adjust_pay')&~get(10,512,'adjust_pay','weight'),.84)
    for tag,a,b in [('adjust_exit',.105,2),('ordinary',-.01,.01),('lost',-.04,.04)]:
        enter(tag,get(5,256,tag,'long')-get(5,256,tag,'short'),a,b,False)
    assert len(tests)==14
    rows=[[t[0],*t[2:]] for t in tests]
    dump(dest/'tests.csv',['test','mean','lower','upper','goal_low','goal_high','clear'],rows)
    dump(dest/'observed.csv',[t[0] for t in tests],np.stack([t[1] for t in tests],axis=1).astype(float))
    print((dest/'tests.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]))
