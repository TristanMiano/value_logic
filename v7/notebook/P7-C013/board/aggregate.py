"""Frozen aggregate and simultaneous checks for the teaching tests."""
from collections import defaultdict
import numpy as np
from field import one_bound,table,save
from teacher import SCHOOLS


def group(rows,keys):
    out=defaultdict(list)
    for row in rows:
        out[tuple(row[j] for j in keys)].append(row)
    return out


def means(rows):
    return {k:np.mean([x[k] for x in rows]) for k in rows[0]
            if not isinstance(rows[0][k],str)}


def reliability(rows):
    results=[]
    strata=group(rows,['n','w','teacher','change_type'])
    # Every teaching intervention and the blank at two widths and two sizes.
    tail=.025/(3*len(strata))
    for (n,w,k,kind),data in strata.items():
        layers=group(data,['layer'])
        base=dict(n=n,w=w,teacher=k,comparison=kind)
        for j in (1,2):
            a=means(layers[(j,)])
            for stat in ('board','move','agree','exposed','realized','change'):
                base[stat+str(j)]=round(a[stat],7)
        both=group(data,['i'])
        indicators=[
            ('shape',lambda r:r['board']>=.75 and r['move']>=.75 and r['agree']>=.80),
            ('stakes',lambda r:r['exposed']<=.10 and r['change']<=.05),
            ('returns',lambda r:r['realized']<=.05 and r['change']<=.05)]
        for name,criterion in indicators:
            frequency=[]
            for items in both.values():
                assert len(items)==2
                frequency.append(all(criterion(r) for r in items))
            lo,hi=one_bound(frequency,tail,True)
            base[name]=sum(frequency)
            base[name+'_lo']=round(lo,6)
            base[name+'_hi']=round(hi,6)
        results.append(base)
    return results


def summary(schools,base,purchases):
    tests=[]
    blocks=[]
    for (n,i),rows in group(schools,['n','i']).items():
        m={q[0]:means(d) for q,d in group(rows,['teacher']).items()}
        a=next(b for b in base if b['n']==n and b['i']==i)
        c=means([p for p in purchases if p['n']==n and p['i']==i])
        def val(name,x='last'):
            return m[name][x]
        broad=.5*(val('cover')+val('reverse'))
        forecast=[
            ('pair minus win',val('pair')-val('win'),.010),
            ('pair minus repeat',val('pair')-val('repeat'),.006),
            ('pair minus imitation',val('pair')-val('pair','copy'),.20),
            ('reverse pair grades minus single grade',val('pair','output')-val('grade','output'),.10),
            ('greedy minus win',val('greedy')-val('win'),.012),
            ('cover mean minus raw',broad-a['input'],.012),
            ('cover mean minus untrained',broad-val('blank'),.018),
            ('cover mean minus learned two-ply',broad-a['trained_short'],.004),
            ('cover minus direct two-ply',broad-a['reply2'],.24),
            ('cover mean change from first',broad-.5*(val('cover','first')+val('reverse','first')),.009),
            ('random within .025 of cover',val('random')-broad,-.025),
            ('buy with expanded menu',c['hired1'],.43),
            ('benefit of buying above raw',c['benefit1'],.0002),
            ('cover public grades minus hidden',
             .5*(val('cover','output')+val('reverse','output'))-broad,.001)]
        row=dict(n=n,i=i)
        for k,v,g in forecast:
            row[k]=v
        blocks.append(row)
    for (n,),rows in group(blocks,['n']).items():
        for k,v,g in forecast:
            x=[row[k] for row in rows]
            lo,hi=one_bound(x,.025/(2*len(forecast)),False)
            tests.append(dict(n=n,effect=k,gate=g,average=np.mean(x),
                              low=lo,high=hi,clears=int(lo>g)))
    return blocks,tests


def write(rows,out):
    labels=['reliability','purchases','schools','base']
    stacks=[[] for _ in labels]
    for items in rows:
        for j,values in enumerate(items):
            stacks[j].extend(values if j<3 else [values])
    rep,purchase,school,b=stacks
    save(out/'stability.csv',reliability(rep))
    blocks,checks=summary(school,b,purchase)
    table(out/'neural_blocks.csv',blocks)
    save(out/'neural_checks.csv',checks)
    compact=[]
    for (n,w,k),data in group(school,['n','w','teacher']).items():
        m=means(data)
        compact.append(dict(n=n,w=w,teacher=k,**{j:round(x,7) if np.isfinite(x) else ''
                                                   for j,x in m.items() if j not in ('i','w','n','fit')}))
    save(out/'teachers.csv',compact)
    market=[]
    for (n,w),data in group(purchase,['n','w']).items():
        m=means(data)
        fields={k:v for k,v in m.items() if k not in ('n','w','fit','i','select0','select1')}
        for j,k in enumerate(SCHOOLS):
            fields[k]=np.mean([x['select1']==j for x in data])
        market.append(dict(n=n,w=w,**fields))
    table(out/'market.csv',market)
    table(out/'baselines.csv',[
        {k:v for k,v in means(data).items() if k!='i'} for data in group(b,['n']).values()])
    print('Gates',sum(c['clears'] for c in checks),'of',len(checks))
    print('Solver nodes',sum(r['trials'] for r in b),'leaves',sum(r['leaves'] for r in b))
