"""Descriptive breadth, scalar competitors and outside schools.
Utilities here are empirical mean gains. Permitted mixtures do not pool
pupil examples, model weights or the information of ensemble members.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from audience import inputs,primary,group
from syllabus import MAIN,CLIENTS,B,F,N,R,POLICY,SIZES,COST
from hunt import IDS,marks
from senate import PANELS,signs
from charges import closed,loss,price_errors,linear,comparison,norm,slopes
from support import table

SCOPES={'main':np.array(MAIN),'same_form':np.intersect1d(IDS,np.arange(63,72)),
        'single':IDS,'full':np.array([j for j in range(72) if j%9!=8])}


def pareto(u,g):
    # LP reports the greatest common additive improvement. Report also
    # the greatest sum possible without worsening any one client's result.
    a=u-g
    n,k=a.shape
    res=linprog(np.r_[np.zeros(n),-1],np.column_stack((-a.T,np.ones(k))),np.zeros(k),
              np.r_[np.ones(n),0.][None],[1.],bounds=[(0,1.)]*n+[(None,None)],method='highs')
    assert res.success
    y=res.x[:-1]
    sumprog=linprog(-a.sum(1),-a.T,np.zeros(k),np.ones((1,n)),[1.],method='highs')
    assert sumprog.success
    # Audit all constraints in original units.
    assert abs((y@a).min()+res.fun)<1.e-6 and (sumprog.x@a).min()>-1.e-6
    return y,-sumprog.fun


def spread(x,k):
    return np.percentile(x,k) if len(x) else ''


def breadth(v,size,label):
    # All 2600 triples of downstream objectives at this size.
    m=v[MAIN]
    u=m.T[PANELS]
    trap,pure,pivot,degen,margin=signs(m)
    strict=(abs(margin).min(-1)>1.e-10)
    good=(~degen)&strict
    circular=trap>0.
    linear_error=linear(u).min(1)
    assert np.all(~pure[good]|circular[good])
    assert np.max(linear_error[good&~circular],initial=0.)<1.e-6
    rad,errs,avg=price_errors(u)
    sel=good&circular
    # The fixed two-pupil example need not attain the best price or show
    # every geometrically possible cycle. Test both orientations.
    p=POLICY@m
    y=np.median((p-np.roll(p,1,0)).T[PANELS],axis=-2)
    vote=((y>np.array([1,.5,.5])*COST).all(-1)|
          (y< -np.array([1,.5,.5])*COST).all(-1))
    assert np.all(~vote[good]|circular[good])
    return dict(size=size,condition=label,panels=len(PANELS),regular=good.sum(),
        cycles=sel.sum(),visible=(good&pure).sum(),latent=(sel&~pure).sum(),
        witness=(good&vote).sum(),single_error=linear_error[good].mean(),
        cyclic_error=spread(linear_error[sel],50),worst=linear_error.max(),
        above_tenth=(good&(linear_error>.10)).sum(),
        price=spread(rad[good],50),price90=spread(rad[good],90),
        detectable=(good&(rad>.01)).sum(),pivot_only=(good&~circular&(rad>.01)).sum(),
        linear_price=rad[good].mean(),voter_price=errs[good].min(1).mean(),
        average_price=avg[good].mean())


def outside(v,size):
    aset=[]
    rows=[]
    for label,j in [('case',[B,F,N]),('pivot',[R,F,N]),('all',list(range(26)))]:
        for name,ids in SCOPES.items():
            u=v[ids][:,j]
            g=POLICY@v[MAIN][:,j]
            plan=[]
            for k,q in enumerate(g):
                mix,total=pareto(u,q)
                y=mix@u
                plan.append(y)
                rows.append(dict(size=size,panel=label,roster=name,package=k,
                    largest_common=(y-q).min(),total=total,
                    alternatives=((u-q).min(-1)>1.e-7).sum(),
                    ids=' '.join(f'{ids[s]}:{mix[s]:.6f}' for s in np.flatnonzero(mix>1.e-7))))
            h=np.array(plan)
            gain=h-np.roll(h,1,axis=0)
            approved=((gain>0).sum(-1)>len(j)/2)
            for a,ok in zip(rows[-3:],approved):
                a['projected_vote']=int(ok)
    return rows


def faces(v,size):
    # All strictly positive supporting normals expose a Pareto face.
    # Full-dimensional inputs in general position. Check hull consistency
    # for the resulting portfolio offers numerically against every school.
    rows=[]
    for i,js in enumerate(PANELS):
        u=v[IDS][:,js]
        hull=ConvexHull(u)
        supported=hull.equations[:,:3].min(1)>1.e-8
        faces=hull.simplices[supported]
        if len(faces):
            normals=hull.equations[supported,:3]
            weights=normals/normals.sum(1,keepdims=True)
            at=(u@weights.T).max(0)
            z=u[faces].transpose(0,2,1)
            totals=np.einsum('ijk,ij->ik',z,weights)
            assert np.max(abs(at[:,None]-totals))<1.e-8
            rad,w,d,valid=closed(z)
            assert np.all(valid)
            prices=loss(z,d)
            assert abs(prices.sum(1)-rad).max()<1.e-9
            # Flag near-coplanar outsiders. A zero is a tied support.
            other=(u@weights.T).T
            np.put_along_axis(other,faces,-np.inf,axis=1)
            safety=at-other.max(1)
            local=linear(z).min(-1)
            # For strictly supported noncollinear facets each portfolio is
            # undominated, even by any mixture in the allowed set. The
            # client directions admit a positive dependence.
            assert np.min(local)>-1.e-8
            for a,ix in enumerate(faces):
                rows.append(dict(size=size,triple=i,first=js[0],second=js[1],third=js[2],
                    school0=IDS[ix[0]],school1=IDS[ix[1]],school2=IDS[ix[2]],
                    least_weight=weights[a].min(),outside_gap=safety[a],error=local[a],
                    price=rad[a],no_rebate=int(prices[a].min()>1.e-10),
                    least_price=prices[a].min(),
                    least_margin=np.min(prices[a]/norm(d[a]))))
    return rows


def table_key(row):
    return row['triple'],tuple(sorted([row[f'school{i}'] for i in range(3)]))


def summary_faces(results):
    # Same 3 clients and same 3 schools. Compare independently estimated
    # technologies, not randomly reassigned names within a fixed table.
    out=[]
    for mode,subset in [('all',lambda r:True),
                        ('usable',lambda r:r['least_weight']>=.05 and r['price']>.01),
                        ('slack',lambda r:r['least_weight']>=.05 and r['price']>.01 and r['outside_gap']>.001),
                        ('earn',lambda r:r['least_weight']>=.05 and r['least_margin']>COST)]:
        selected={key:[x for x in rows if subset(x)] for key,rows in results.items()}
        for key,other in [('complete','other_size'),('early','late')]:
            now=selected[key]
            then=selected[other]
            same={table_key(x) for x in now}&{table_key(x) for x in then}
            out.append(dict(condition=mode,bank=key,replica=other,faces=len(now),
                  held=len(then),panels=len({a['triple'] for a in now}),common_faces=len(same),
                  common_panels=len({i for i,_ in same}),
                  typical=spread(np.array([r['price'] for r in now]),50)))
    return out


def judge(m,size,label):
    # Test a continuous offer distribution and a policy for price forecasts.
    # The draw is kept identical between panels. Use 2**16 pairs of
    # Dirichlet(1,1,1) budgets. Orientation error has an exact separate score.
    g=np.random.default_rng(38304)
    pairs=g.dirichlet(np.ones(3),size=(65536,2))
    changes=np.diff(pairs,axis=1)[:,0,:2]
    y=m[MAIN].T
    slots=[]
    for name,who in [('cycle',[B,F,N]),('pivot',[R,F,N])]:
        a=y[who]
        s=comparison(a,changes)
        r,client,avg=price_errors(a)
        lr=linear(a)
        # Number of priced transfers the best voter would block. A primary
        # vote can go against the voter if a common payment changes its role.
        response=s['directions']
        winner=s['votes']>0
        wrong=((response>0)!=winner[:,None])
        d=norm(changes)
        fee=g.uniform(-.12,.12,len(d))*d
        vote=s['votes']>fee
        costs=abs(s['votes']-fee)
        scores=[response[:,j] for j in range(3)]+[response.mean(-1),changes@closed(a)[1]]
        rows=[]
        for i,x in enumerate(scores):
            miss=(x>fee)!=vote
            free=(x>0)!=winner
            rows.append(dict(size=size,condition=label,panel=name,method=['first','F','N','average','optimal_price'][i],
                   free=free.mean(),paid=miss.mean(),charge_loss=(miss*costs).mean(),
                   worst=[*client,avg,r][i],angular=lr[i] if i<3 else ''))
        slots.extend(rows)
    return slots


def study(work):
    short=[]
    trials=[]
    blocks={}
    entire=[]
    pairs=[]
    selected=[]
    for n in SIZES:
        # The old supporting faces require all 56 fee-matched schools,
        # so cross-validate that roster on the two independent half-panels.
        a=inputs(work,n)
        h=primary(a)
        values=h.mean(0)
        series={'complete':values,'early':h[::2].mean(0),'late':h[1::2].mean(0)}
        # Earlier and further are descriptive, from the same histories.
        for label,v in series.items():
            short.append(breadth(v,n,label))
            trials.extend(judge(v,n,label))
        for label,v in [('layer1',primary(a,layer=0)),('layer2',primary(a,layer=1)),
                        ('shift',primary(a,'further'))]:
            short.append(breadth(v.mean(0),n,label))
            trials.extend(judge(v.mean(0),n,label))
        entire.extend(outside(values,n))
        blocks[n]={label:faces(v,n) for label,v in series.items()}
        # Store only measured whole-sample faces. No selection for success.
        selected.extend(blocks[n]['complete'])
    for n in SIZES:
        for row in summary_faces(dict(blocks[n],other_size=blocks[20-n]['complete'])):
            pairs.append(dict(size=n,**row))
    for tag,data in [('scope',short),('decision',trials),('outside',entire),
                     ('combinations',selected),('cross',pairs)]:
        table(work,'range_'+tag,data)


if __name__=='__main__':
    study(Path(sys.argv[1]))
