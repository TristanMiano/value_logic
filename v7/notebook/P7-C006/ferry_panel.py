"""Registered prospective comparisons for the ferry panel."""
import argparse
from pathlib import Path
from itertools import combinations
from ferry import (worlds,schedules, BASE, X, recover, disagree,
                   between, align)
from ferry_speed import optimal, value
from support import np, cos, center, unit, rms, cka, grade, table, meanrow

WIDE = ((0,1,2),(.09,.34,.59))
NEAR = ((3,1,4),(.26,.34,.42))
TRIALS = [(.05,5),(.85,6)]
STEPS = [40,160,640]


class Task:
    def __init__(self,w,h,kind='mixed',exchange=False):
        self.h = h
        self.idx,self.y = schedules(w,h,kind,exchange)
        self.v = self.opt(self.y)
        self.origin = self.utility(self.v*0)
        self.gain = self.utility(self.v)-self.origin
        assert np.min(self.gain)>1e-7

    def opt(self,y):
        return optimal(y,self.h,self.idx)

    def utility(self,score):
        return value(score,self.y,self.h,self.idx)

    def score(self,v):
        return (self.utility(v)-self.origin)/self.gain

    def change(self,v,z):
        return disagree(v,z,self.idx)


def delta(x):
    return x[...,32:,:]-x[...,:32,:]


def stable(d,step,i,task):
    # Average paired statistics over repeats. Compare with identical input
    # grids but different contracts in independent fits in the same worlds.
    z = d['v'+str(step)][:,i].astype(float)
    pairs = np.array(list(combinations(range(z.shape[1]),2)))
    a,b = pairs.T
    def avg(v):
        return v.mean(1)
    result = dict(
        performance=avg(np.stack([task.score(x) for x in z.swapaxes(0,1)],1)),
        optimal_cos=avg(cos(task.v[:,None],z)),
        pair_cos=avg(cos(z[:,a],z[:,b])),
        disagree=avg(disagree(z[:,a],z[:,b],task.idx[:,None])),
        err=avg(rms(z-task.v[:,None])),
        peak_charged=avg(z.argmax(-1)>=32),
        true_peak=avg((z.argmax(-1)%32)==(task.y[:,None].argmax(-1)%32)))
    for tag in ['a','b']:
        hidden = d[tag+str(step)]
        def similarity(x,y,contrast):
            fn = delta if contrast else lambda x:x
            scores = [cka(fn(x[:,j]),fn(y[:,k])) for j,k in pairs]
            return np.mean(scores,axis=0)
        for diff in [False,True]:
            for other in [False,True]:
                key = tag+('_battery' if diff else '_states')+('_other' if other else '')
                result[key] = similarity(hidden[:,i],hidden[:,(7 if i==1 else 1) if other else i],diff)
    return result


def estimate(z,design,idx):
    inds,hs = design
    raw = z[:,inds]
    d = np.stack([recover(z[:,j],h,idx) for j,h in zip(inds,hs)],1)
    a,c,wall = align(d,hs)
    res = dict()
    def fit(l,r):
        return (between(l,r,hs[0],hs[-1],0), (r-l)/(hs[2]-hs[0]))
    res['rays'] = fit(a,c)
    res['common'] = fit(d[:,0],d[:,2])
    res['equal_length'] = fit(unit(d[:,0]),unit(d[:,2]))
    res['single'] = (d[:,1], d[:,1]*0)
    # Strictly monotone rank reports, same choice over deterministic docks.
    ranks = center(raw.argsort(-1).argsort(-1).astype(float))
    dr = np.stack([recover(ranks[:,j],h,idx) for j,h in enumerate(hs)],1)
    a,c,_ = align(dr,hs)
    res['order'] = fit(a,c)
    return res, wall


def evaluate(w,z,task,j,design):
    ind,hs = design
    fit,wall = estimate(z,design,w.idx)
    h = task.h
    results = {}
    for name,(r,u) in fit.items():
        results[name]=dict(run=cos(r,w.r), close=cos(u,w.u), wall=wall*1.,
                           score=task.opt(r+h*u))
    # Three rivals that use V directly and a transfer that assumes current
    # direct payment will be unchanged and uses the new opportunities.
    for name,v in [
        ('fixed',z[:,1]),
        ('extrapolate',between(z[:,ind[0]],z[:,ind[2]],hs[0],hs[2],h)),
        ('peak',task.opt((z[:,1]==z[:,1].max(-1,keepdims=True)).astype(float))),
        ('actual',z[:,j]),
        ('ideal',task.v)]:
        results[name]=dict(score=v)
    for row in results.values():
        s=row.pop('score')
        row.update(gain=task.score(s), miss=task.change(s,z[:,j]),
                   err=task.change(s,task.v), cosine=cos(s,z[:,j]))
    return results


def combine(rows):
    return {k:np.mean([r[k] for r in rows],axis=0) for k in rows[0]}


def transfer(d, step, i, w):
    # Frozen feature transfer from a single rate. Fit value of each component
    # separately on 16 dock pairs, evaluate predictions on the complementary
    # 16 (never put the battery twin of a test example in training).
    out={}
    train = (X[:,0]*X[:,1]*X[:,2]*X[:,3]*X[:,4])>0
    y = np.stack([w.r,w.u],-1)[:,None]
    for name,x in [('bits',np.broadcast_to(X,(*y.shape[:2],*X.shape)))] + [
            (tag,d[tag+str(step)][:,i].astype(float)) for tag in ('a','b')]:
        x = x-x[...,train,:].mean(-2,keepdims=True)
        # Correct for total scale, then dual ridge on the training states.
        x = x/np.maximum(np.sqrt(np.mean(np.sum(x[...,train,:]**2,-1),-1)),1e-10)[...,None,None]
        m = x[...,train,:]
        beta = np.linalg.solve(m @ m.swapaxes(-2,-1)+.1*np.eye(32), y[...,train,:])
        pred = x[...,~train,:] @ (m.swapaxes(-2,-1) @ beta)
        truth = y[...,~train,:]
        error = (((pred-truth)**2).mean(-2) / (truth**2).mean(-2)).mean(1)
        for j,t in enumerate(['run','close']):
            out[name+'_'+t] = 1-error[:,j]
    return out


def twin(d,w):
    z = d['v640'].astype(float)
    t = Task(w,.85,'twin',True)
    current = Task(w,.85,'mixed',True)
    same = Task(w,.85,'end',True)
    base = Task(w,BASE,'end')
    r = {}
    for i in range(z.shape[2]):
        x = z[:,:,i]
        s = dict(flow_end_miss=same.change(x[:,8],x[:,9]),
                 flow_end_gain=same.score(x[:,9]),
                 end_gain=base.score(x[:,7]), end_charge=(x[:,7].argmax(-1)>=32)*1.,
                 end_peak=((x[:,7].argmax(-1)%32)==(w.u.argmax(-1)%32))*1.,
                 opp_miss=t.change(x[:,6],x[:,10]),
                 opp_transfer=t.score(x[:,6]),
                 opp_own=t.score(x[:,10]),
                 back=current.score(x[:,10]))
        if not i:
            r = {k:[] for k in s}
        for k,num in s.items():
            r[k].append(num)
    return {k:np.mean(rows,0) for k,rows in r.items()}


def block(d):
    w = worlds(d['keys'])
    assert np.array_equal(d['groups'], np.arange(11))
    results = {}
    for st in STEPS:
        for j,kind in [(1,'mixed'),(7,'end')]:
            t=Task(w,BASE,kind)
            results[('stability',st,kind,'same')] = stable(d,st,j,t)
            results[('features',st,kind,'same')] = transfer(d,st,j,w)
        z = d['v'+str(st)].astype(float)
        for desig,des in [('wide',WIDE),('near',NEAR)]:
            for h,j in TRIALS:
                t=Task(w,h,exchange=True)
                rows = [evaluate(w,z[:,:,i],t,j,des) for i in range(z.shape[2])]
                for k in rows[0]:
                    results[(desig,st,k,h)] = combine([r[k] for r in rows])
    results[('twins',640,'control','same')] = twin(d,w)
    return results


def summary(work,widths):
    keys=None
    allsets={}
    stats={}
    for width in widths:
        files=sorted(work.glob(f'net{width}_*.npz'),key=lambda p:int(p.stem.split('_')[1]))
        units=[]
        parts=[]
        for file in files:
            with np.load(file) as z:
                d = dict(z)
            units.extend(d['keys'])
            parts.append(block(d))
            print(file.name,flush=True)
        if keys is None:
            keys=np.array(units)
        assert np.array_equal(keys,units) and len(set(units))==len(units)
        for key,row in parts[0].items():
            name,st,kind,h=key
            value={k:np.concatenate([p[key][k] for p in parts]) for k in row}
            allsets[width,*key]=value
            fields=meanrow(value,width=width,steps=st,method=kind,rate=h)
            # Fields not defined for a model are absent in calculations, blank on export.
            stats.setdefault(name,[]).append(fields)
    for name,rows in stats.items():
        tags=list(dict.fromkeys(k for r in rows for k in r))
        table(work,'ferry_'+name,[{k:r.get(k,'') for k in tags} for r in rows])
    return allsets, keys


def tests(work,r,keys):
    def both(model,field,design='wide',width=32,st=640):
        return np.mean([r[width,design,st,model,h][field] for h,_ in TRIALS],axis=0)
    s=r[32,'stability',640,'mixed','same']
    f=r[32,'features',640,'mixed','same']
    e=r[32,'features',640,'end','same']
    t=r[32,'twins',640,'control','same']
    m,g='miss','gain'
    test=[
        ('strong_play',s['performance'],'>',.98),
        ('reliable_choice',s['disagree'],'<',.04),
        ('end_only_peak_charged',t['end_charge'],'>',.85),
        ('flow_end_near',t['flow_end_miss'],'<',.04),
        ('opposed_different',t['opp_miss'],'>',.30),
        ('opposed_loss',t['opp_own']-t['opp_transfer'],'>',.25),
        ('run_ray',both('rays','run'),'>',.95),
        ('closing_ray',both('rays','close'),'>',.95),
        ('ray_transfer',both('rays',g),'>',.97),
        ('beat_extrapolation',both('rays',g)-both('extrapolate',g),'>',.05),
        ('beat_single',both('rays',g)-both('single',g),'>',.05),
        ('ray_beats_rank',both('order',m)-both('rays',m),'>',.02),
        ('beat_equal_lengths',both('equal_length',m)-both('rays',m),'>',.01),
        ('cost_proximity',both('rays',m,'near')-both('rays',m),'>',.01),
        ('scale_repair',both('rays',m,'near')-both('common',m,'near'),'>',.01),
        ('duration_narrow_net',both('rays',g,width=8)-both('rays',g,width=8,st=40),'>',.02),
        ('width_early',both('rays',g,st=40)-both('rays',g,width=8,st=40),'>',.01),
        ('contract_cka',s['b_states']-s['b_states_other'],'>',.10),
        ('contrast_cka',s['b_battery']-s['b_battery_other'],'>',.10),
        ('transfer_closing',e['b_close']-f['b_close'],'>',.05),
        ('transfer_running',f['b_run']-e['b_run'],'>',.05)]
    grade(work,'ferry_tests',test,keys)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('work',type=Path)
    ap.add_argument('--widths',nargs='+',type=int,default=[8,32,96])
    args=ap.parse_args()
    tests(args.work,*summary(args.work,args.widths))
