"""Consequences of restoring just the directional part of a shared rule."""
from pathlib import Path
import sys
from collections import defaultdict
import numpy as np
from gate_eval import KEYS,POLICY,RUNS,PER
from gate import H,L,TITLES,ROLES,GATES,NAMES
from book import grade,table


def read_file(work,i):
    with np.load(work/'gate_play'/f'{i}.npz') as z:
        assert tuple(z['policies'])==POLICY
        return {k:z[k] for k in ('priority','time','games','branches')}


def main(work):
    all_rows=[read_file(work,i) for i in KEYS]
    x={k:np.stack([a[k] for a in all_rows]) for k in all_rows[0]}
    out=defaultdict(list)
    tests=[]
    def more(tag,v,m=0.):
        tests.append((tag,v,'>',m))
    def below(tag,v,m=0.):
        tests.append((tag,v,'<',m))
    # unit, settlement, league, rule, site
    y=x['priority']
    a=y.mean(1)
    assert y.shape==(len(KEYS),2,3,L,10)
    for k,name in enumerate(ROLES):
        z=a[:,k,:,H]
        p=np.abs(y[:,:,k,:,H]).mean(1)
        more(name+'_hold',z[:,-1],.5)
        below(name+'_give',z[:,1],-.10)
        more(name+'_wall',z[:,0]-z[:,1],.05)
        more(name+'_absolute',p[:,-1]-p[:,1])
        for j,title in enumerate(TITLES):
            w=y[:,:,k,j]
            index=H+np.argmax(np.abs(w[:,:,H:]),2)
            time=x['time'][:,:,k,j]
            out['systems'].append(dict(league=name,law=title,rate=GATES[j],
                priority=z[:,j].mean(),sd=z[:,j].std(ddof=1),absolute=p[:,j].mean(),
                leading=(index==H).mean(),negative=(w[:,:,H]<0).mean(),
                **{s:w[:,:,u].mean() for u,s in enumerate(NAMES)}))
            for t in (0,1,4,8,16,32,64,96):
                out['time'].append(dict(league=name,law=title,generation=t,priority=time[:,:,t].mean()))
    for k in range(2,6):
        more('rise_'+TITLES[k],z[:,k]-z[:,k-1])
    more('coin_lo',z[:,3],-.1)
    below('coin_hi',z[:,3],.1)
    below('wall',z[:,0],-.03)
    # unit, settlement, gate, program, client, game, site
    v=x['games'].mean(5)*np.array([1,-1])[None,None,None,None,:,None]
    measures=dict(total=v[...,4:].sum(-1)/36,frame=v[...,4:7].sum(-1)/20,core=v[...,7:].sum(-1)/16)
    avg=measures['total'].mean((1,4))
    for j,title in enumerate(TITLES):
        for k,label in enumerate(POLICY):
            for r,which in enumerate(ROLES[:2]):
                out['play'].append(dict(law=title,rule=label,goal=which,
                    **{s:u[:,:,j,k,r].mean() for s,u in measures.items()}))
        def gain(m,n):
            return avg[:,j,POLICY.index(m)]-avg[:,j,POLICY.index(n)]
        if j in (1,2):
            for t,cut in [('old',.04),('erase',0.),('reverse',0.)]:
                more('repair_'+title+'_'+t,gain('repair',t),cut)
        if j<4:
            more('native_'+title,gain('local','repair'))
        more('heuristic_'+title,gain('local','slide'))
        if j<5:
            more('old_'+title,gain('local','old'))
        else:
            more('pure',gain('local','focus'),.01)
            more('published',gain('local','table'),.03)
        u=x['branches'][:,:,j].reshape(len(KEYS),-1,5)
        flag=u[:,:,0]>0
        assert np.array_equal(flag,u[:,:,1]!=0)
        assert flag.sum(1).min()>0
        # The original claimant is represented in the score.
        mean=u[:,:,2:].sum(1)/flag.sum(1)[:,None]/36.
        if j in (0,1,3,5):
            more('occupy_'+title,mean[:,0]-mean[:,1],.02)
        if j==5:
            more('enjoy',mean[:,0]-mean[:,2])
            more('refuse',mean[:,2]-mean[:,1])
        for k,group in enumerate(('both','more','less')):
            s=x['branches'][:,:,j]
            if k:
                s=s[:,:,k-1]
            s=s.reshape(-1,5)
            for idx in (0,1,-1):
                q=s[s[:,1]!=0] if idx==0 else s[s[:,1]==idx]
                out['fork'].append(dict(law=title,goal=group,which=idx,games=len(s),
                     eligible=len(q),placement=q[:,0].mean(),before7=(q[:,0]<=6).mean(),
                     kept=q[:,2].mean()/36,given=q[:,3].mean()/36,wall=q[:,4].mean()/36,
                     change=(q[:,2]-q[:,3]).mean()/36))
    assert len(tests)==48
    for k,rows in out.items():
        table(work,'bracket_'+k,rows)
    grade(work,'bracket_tests',tests,KEYS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
