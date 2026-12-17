"""What would remain of restoration without its public return?"""
from pathlib import Path
import sys
import numpy as np
from extremes import GRADED,CHANNELS,prepare,view,LOG,exact,plants,DESIGNS
from lagoon import start,play,SITES,SIZE
from summary import interval,table,contrasts

EDITS = ('unchanged','interaction','direct','reverse','only','fact','omit_both')


def operation(score,D,G):
    additive = np.outer(score@G/16,G)
    term = D*G
    pair = np.outer(score@term/16,term)
    demand = np.outer(score@D/16,D)
    variants = [score,score-pair,score-additive,score-2*pair,
                demand+pair,demand,score-pair-additive]
    np.testing.assert_allclose((score-pair)@term,0.,atol=1.e-10)
    np.testing.assert_allclose((score-additive)@G,0.,atol=1.e-10)
    assert len(EDITS)==len(variants)
    return variants


def rearing(k,raw,score,settings,name,menu=6):
    w,t = view(raw,k,'anonymous',menu,name)
    t = t._replace(flood=0.,birth=0.)
    D,G = w.traits[:,1],w.traits[:,2]
    cases = []
    for v in operation(score,D,G):
        h = start(k,1,dimensions=16)
        h.reward[:] = v/4.
        h.rate[:] = settings[:,0]
        h.explore[:] = settings[:,1]
        h.memory[:] = 0.
        h.slope[:] = 0.
        np.testing.assert_allclose(h.reward@w.sense.T,v)
        play(h,w,t,0,120)
        z = play(h,w,t,120,360)
        cases.append([z[0],z[3],z[2],z[5],z[6],h.fertility.mean()])
        np.testing.assert_allclose(z[3],z[10:]@G,atol=1.e-10)
    return np.array(cases)


def run(work,k):
    data = dict(np.load(work/'extreme'/f'x{k}.npz'))
    w = prepare(k,360,829)
    saved = {}
    for i,(label,tag,count) in enumerate(data['labels']):
        if label not in ('recovery','lost') or count!='6':
            continue
        for target in ('lost','recovery','depleted','irrelevant'):
            key = f'{label}_{tag}_{target}'
            s = data['storage'][i].astype(float)
            h = data['learned'][i].astype(float)
            saved[key] = rearing(k,w,s,h,target)
        if label=='recovery':
            saved[f'{label}_{tag}_two'] = rearing(k,w,s,h,'lost',2)
    np.savez(work/'extreme'/f'rear{k}.npz',**saved)


def score(work,ids):
    fixed = []
    trajectory, curves, unmade = [],[],[]
    stores = []
    for k in ids:
        with np.load(work/'extreme'/f'x{k}.npz') as store:
            labels = store['labels']
            stores.append((store['report'],store['values']))
    raw,val = [np.stack(v) for v in zip(*stores)]
    fields = {}
    for j,(name,tag,m) in enumerate(labels):
        for period in range(raw.shape[2]):
            cols = raw[:,j,period]
            data = dict(regime=name,channel=tag,options=int(m),day=600*(period+1))
            trajectory.append(dict(**data,**dict(zip(LOG,cols.mean(0))),
                                   **interval(cols[:,LOG.index('care')])))
        fields[name,tag,int(m)] = dict(zip(LOG,raw[:,j,-1].T))
        for h,count in enumerate(GRADED):
            e = val[:,j,h]
            curves.append(dict(regime=name,channel=tag,trained=int(m),offered=count,
                               own=e[:,1].mean(),**interval(e[:,0])))
    recording = []
    for k in ids:
        with np.load(work/'extreme'/f'rear{k}.npz') as f:
            recording.append(dict(f))
    for key in recording[0]:
        label,tag,target = key.split('_')
        x = np.stack([d[key] for d in recording])
        base = x[:,0]
        for j,op in enumerate(EDITS):
            y = x[:,j]
            unmade.append(dict(source=label,channel=tag,after=target,remove=op,
                               income=y[:,0].mean(),care=y[:,1].mean(),trade=y[:,2].mean(),
                               first=y[:,3].mean(),inverse=y[:,4].mean(),fertility=y[:,5].mean(),
                               **interval(base[:,1]-y[:,1])))
    for tag in ('cross','anonymous'):
        a = fields['recovery',tag,6]['care']
        fixed += [(tag+'_'+label,a-fields[key]['care'],'>',threshold) for label,key,threshold in [
            ('menu',('recovery',tag,2),.035),('channel',('recovery','plain',6),.035),
            ('incentive',('lost',tag,6),.08)]]
        x = np.stack([d['recovery_'+tag+'_lost'] for d in recording])
        fixed.append((tag+'_delete',x[:,0,1]-x[:,1,1],'>',.04))
    fixed += [('signed_cross',fields['recovery','anonymous',6]['joint'],'>',.06),
              ('meaning',fields['aligned','anonymous',6]['joint']-
               fields['conflict','anonymous',6]['joint'],'>',.17)]
    contrasts(work,'extremes',fixed,True)
    table(work,'extreme_time',trajectory)
    table(work,'extreme_arms',curves)
    table(work,'extreme_remove',unmade)


if __name__=='__main__':
    work = Path(sys.argv[1])
    if sys.argv[2]=='score':
        exact()
        score(work,range(200,264))
    else:
        for k in map(int,sys.argv[2:]):
            run(work,k)
