"""Primary hypotheses fixed in plan 11. Mean pupil outcomes are averaged
within each independent bank *before* comparing the two source populations.
"""
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
from scipy.stats import beta, t
from syllabus import (START,BLOCKS,SIZES,COST,C,L,M,B,F,N,R,MAIN,CLIENTS,
                      POLICY,ORDER,BROAD,YES)
from support import table, meanrow
from hunt import marks,IDS,FORMS,TYPES

STATS=['valid','board','move','rank','other_move','other_board','scrambled',
       'agree0','net0','new0','change0','pass0','independent0','own0',
       'other0','utility0']
BANK=['positions','shared','leak','repeated','leaves']
LEVEL=.01


def inputs(work,size,first=START,count=BLOCKS):
    out=defaultdict(list)
    for k in range(first,first+count):
        with np.load(work/'court'/str(size)/str(k)/'pawn_b.npz') as d:
            assert int(d['bank_n'][0])==size and int(d['bank_index'][0])==k
            for j in BANK:
                out[j].append(int(d['bank_'+j][0]))
            for name in STATS:
                out[name].append(d['usual_2048_'+name].astype(float))
            for tag in ('usual','further'):
                out[tag].append(d[tag+'_repeat'])
            for j in range(3):
                out['reg'+str(j)].append(d['usual_2048_job'+str(j)])
            for step in (0,64,512):
                out['step'+str(step)].append(d[f'usual_{step}_job0'])
            out['fitness'].append(d['usual_2048_fitness'])
    x={k:np.asarray(v) for k,v in out.items()}
    assert all(np.isfinite(v).all() for v in x.values())
    assert np.max(abs(x['usual'][:,:,:,0].mean(1)-x['reg0']))<1e-6
    passing=(x['valid']>0)&(x['board']>=.75)&(x['move']>=.75)&(x['agree0']>=.8)
    assert np.array_equal(passing,x['pass0'])
    return x


def primary(x,tag='usual',layer=-1):
    # shape: history, fit, layer, pupil, school, client
    return x[tag][:,:,layer].mean(axis=(1,2),dtype=float)


def group(a):
    return a[...,MAIN,:][...,CLIENTS]


def determinant(y):
    # F is a necessary supporter when the replaced R and the N orders
    # hold and the R/N strengths do not overlap. Sign only.
    cr,lr,mr=y[...,3].swapaxes(0,-1)
    cn,ln,mn=y[...,2].swapaxes(0,-1)
    return (cn-ln)*(mr-cr)-(lr-cr)*(cn-mn)


def evidence(x,size):
    results={}
    r=primary(x)
    g=group(r)
    def save(i,key,data,target=COST,method='student'):
        n=len(data)
        if method=='product':
            point=determinant(data.mean(0))
            omit=determinant((data.sum(0)-data)/(n-1))
            se=omit.std()*np.sqrt(n-1)
        else:
            point=data.mean()
            se=data.std(ddof=1)/np.sqrt(n)
        if method=='binomial':
            assert np.isin(data,[0,1]).all()
            hits=int(data.sum())
            lo=beta.ppf(LEVEL,hits,n-hits+1) if hits else 0.
        else:
            lo=point-t.isf(LEVEL,n-1)*se
        label=f'{i}_{key}'
        assert label not in results
        results[label]=(dict(size=size,group=i,item=key,n=n,method=method,estimate=point,
                             se=se,threshold=target,lower=lo,slack=lo-target,
                             clears=int(lo>target)),data)
    for j,o in enumerate(ORDER):
        for a,b in zip(o[:-1],o[1:]):
            save(1,f'{CLIENTS[j]}_{MAIN[a]}_{MAIN[b]}',g[:,a,j]-g[:,b,j])
    for j in [0,2]:
        v=g[:,1,j]-(g[:,0,j]+g[:,2,j])/2
        save(2,f'extension_{CLIENTS[j]}',v)
    save(3,'determinant',g,0.,'product')
    repeat=x['pass0'].min(1)
    for id_ in MAIN:
        save(4,'stable_'+str(id_),repeat[:,id_],.80,'binomial')
    proposals=BROAD@r
    for j,coalition in enumerate(YES[SIZES.index(size)]):
        moves=proposals[:,j]-proposals[:,j-1]
        for who in coalition:
            save(5,f'winning_{j}_{who}',moves[:,who])
        for who in range(26):
            save(5,f'dominance_{j}_{who}',r[:,25,who]-proposals[:,j,who],0.)
    byunit={a:b for a,(_,b) in results.items() if b.ndim==1}
    for j,s in enumerate(MAIN):
        for k,c in enumerate(CLIENTS):
            byunit[f'u{s}_{c}']=g[:,j,k]
    return [z[0] for z in results.values()],byunit


def audit(x,size):
    bx=[]
    r=x['usual'][:,:,2]
    both=x['pass0'].min(1)
    for j in range(r.shape[-2]):
        form,topic=FORMS[j//9],TYPES[j%9]
        for layer in range(3):
            current=x['usual'][:,:,layer]
            def avg(tag):
                return x[tag][:,layer,j].mean()
            bx.append(dict(size=size,school=j,form=form,topic=topic,layer=layer+1,
                fitness=x['fitness'][:,j].mean(),all_layers=both[:,j].mean(),
                **{k:avg(k) for k in STATS},
                pupils=current[:,:,:,j].mean(dtype=float),
                changed_label=np.abs(current[:,0,0,j]-current[:,1,1,j]).mean(dtype=float),
                same_label=np.abs(current[:,0,0,j]-current[:,1,0,j]).mean(dtype=float),
                further=x['further'][:,:,layer,:,j].mean(dtype=float)))
    return bx


def variants(x):
    for tag in ('usual','further'):
        for layer in (0,1,2):
            yield f'{tag}_{layer+1}',primary(x,tag,layer)
    for code in (0,1,2):
        yield 'penalty'+str(code),x['reg'+str(code)][:,2].astype(float)
    for step in (0,64,512):
        yield f'early{step}',x['step'+str(step)][:,2].astype(float)
    for fit in range(2):
        for pupil in range(3):
            yield f'fit{fit}_pupil{pupil}',x['usual'][:,fit,2,pupil].astype(float)


def votes(v):
    # Every input column is a separate client. The step at index zero
    # returns to the first allocation. Do not count ties as supporters.
    unit=.5*np.abs(POLICY-np.roll(POLICY,1,0)).sum(1)
    fee=COST*unit
    rises=marks(v,POLICY)
    yes=rises>fee[:,None]
    chosen=[0,1,2]; control=[3,1,2]
    y=np.take_along_axis(v,np.broadcast_to(ORDER.T,v.shape),axis=-2)
    order=(y[...,:-1,:]-y[...,1:,:]>COST).all(-2)
    claims={}
    for n,j in [('case',chosen),('control',control)]:
        claims[n+'_order']=order[...,j].all(-1)
        claims[n+'_cycle']=(yes[...,j].sum(-1)>=2).all(-1)
        claims[n+'_both']=claims[n+'_cycle']&claims[n+'_order']
        claims[n+'_floor']=np.min(np.median(rises[...,j],axis=-1)/unit,-1)
        claims[n+'_return']=yes[...,0,j].sum(-1)>=2
    claims['two_orders']=order.all(-1)
    return claims


def voting(x,size):
    cases=[]
    figures=[]
    for tag,v in variants(x):
        z=group(v)
        means=z.mean(0)
        claims=meanrow(votes(z))
        pop=votes(means)
        t=marks(v[:,MAIN],POLICY)
        full=(t>COST*np.array([1.,.5,.5])[:,None]).sum(-1)
        whole=t.mean(0)
        q=(whole>COST*np.array([1.,.5,.5])[:,None]).sum(-1)
        a=means[:,0];b=means[:,3];u=means[:,2]
        def ratio(v,t):
            return '' if abs(t)<1.e-12 else v/t
        xx=ratio(a[1]-a[0],a[2]-a[0])
        rr=ratio(b[1]-b[0],b[2]-b[0])
        zz=ratio(u[1]-u[2],u[0]-u[2])
        cases.append(dict(size=size,condition=tag,**claims,**{'pop_'+k:float(c) for k,c in pop.items()},
                         strength=xx,replacement=rr,narrow=zz,
                         full_cycle=(full.min(-1)>=14).mean(),full_votes1=q[1],
                         full_votes2=q[2],full_votes3=q[0]))
        if tag.startswith('usual_') or tag.startswith('further_'):
            for j,s in enumerate(MAIN):
                for k,c in enumerate(CLIENTS):
                    figures.append(dict(size=size,condition=tag,school=s,client=c,
                        gain=means[j,k],sd=z[:,j,k].std(ddof=1)))
    return cases,figures


def alltests(work,first=START,count=BLOCKS):
    claims=[]
    pair=[]
    hist=[]
    freq=[]
    rows=[]
    for n in SIZES:
        x=inputs(work,n,first,count)
        comps,values=evidence(x,n)
        claims.extend(comps)
        # YES specifies different supporters by size, hence distinct columns.
        units=[dict(index=first+j,size=n,**{u:z[j] for u,z in values.items()}) for j in range(count)]
        table(work,'audience_histories_'+str(n),units)
        hist.append(dict(size=n,count=count,**{t:x[t].sum() for t in BANK}))
        pair.extend(audit(x,n))
        a,b=voting(x,n)
        freq.extend(a)
        rows.extend(b)
    result=[]
    for j in range(1,6):
        d=[i for i in claims if i['group']==j]
        term=min(d,key=lambda a:a['slack'])
        result.append(dict(group=j,tests=len(d),passed=sum(a['clears'] for a in d),
                         size=term['size'],weakest=term['item'],min_excess=term['slack'],
                         clears=int(term['slack']>0)))
    for tag,series in [('checks',hist),('claims',claims),('primary',result),
                       ('repeated',pair),('rates',freq),('prices',rows)]:
        table(work,'audience_'+tag,series)
    print('approved',sum(r['clears'] for r in result),'of',len(result))


if __name__=='__main__':
    alltests(Path(sys.argv[1]))
