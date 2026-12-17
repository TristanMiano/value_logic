"""Which effects need more than directly forecasting the exposed teaching labels?"""
import os
os.environ['P7_CPU']='1'
from pathlib import Path
import sys
import numpy as np
from repair import (targets,exposures,standard,MOTIVES,TERMS,HEADS,N,START,RIVAL,NEW,
                    diff,tensor,torch,fraction,compare,ridge,cka,moments,path)
from roster import SCALARS,PAIRS
from banks import costs

FORMS=('linear','small_linear')
REG=.15


def output_ids(goal):
    if goal in PAIRS:
        return slice(2,4)
    if goal in ('one_of_many','joint'):
        return slice(0,16)
    return slice(0,1)


def visible(goal,labels,m):
    s,h,p=labels
    mask=np.ones(len(h),bool)
    if goal in PAIRS:
        return [(p[PAIRS.index(goal),:,:,k],m[:,0,2+k]>0) for k in range(2)]
    if goal in ('joint','one_of_many'):
        return [(h[:,:,k],mask if goal=='joint' else m[:,1,k]>0) for k in range(16)]
    return [(s[SCALARS.index(goal)],mask)]


def label_fit(x,z):
    # For each visible head solve the same joint mean-and-difference problem,
    # eliminating its unpenalized intercept by centering midpoints.
    b=[]
    for target,index in z:
        a=x[index].astype(float)
        y=standard(target[index],(0,1)).astype(float)
        p=a.mean(1)
        rhs=np.stack([y[:,0]-y[:,1],y.mean(1)]).ravel()
        lhs=np.concatenate([a[:,0]-a[:,1],p-p.mean(0)])
        gram=lhs.T@lhs
        eps=np.trace(gram)*1.e-6/len(gram)
        b.append(np.linalg.solve(gram+eps*np.eye(len(gram)),lhs.T@rhs))
    return np.stack(b,1)


def linear_maps(model,goal,variant):
    index=TERMS.index((variant,goal))
    w=[model['arr_'+str(t)][index].astype(float) for t in range(4)]
    h=[w[0]]
    for k in range(1,3):
        h.append(h[-1]@w[k])
    # Activation divided by sqrt(2) is positive global scaling.
    b=h[-1]@w[3][:,output_ids(goal)]
    return h,b


def projection(b,level):
    u,s,_=np.linalg.svd(b,full_matrices=False)
    return u*s[None,:]**(level/4.)


def read(x,t):
    v=diff(x)[None]
    q=slice(START,RIVAL)
    pred=ridge(v[:,:N],t[:N],v[:,q],reg=REG)[0]
    a=fraction(pred,t[q])
    return dict(move=moments(v[:,q]),board=moments(x[None,q,0]),z=pred,
                grade=a,early=a[NEW].mean(),net=a.mean())


def run(work,n,i):
    d=path(work,n,i)
    dest=d/'spectrum.npz'
    if dest.exists():
        return
    with np.load(d/'users.npz') as u:
        user=u['features'].astype(float)
        t=diff(tensor(costs(u['v'])))
    compare_to=[]
    for z in (user,user[:,:,-10:]):
        scale=z[:N].reshape(-1,z.shape[-1]).std(0).clip(.1)
        c=read(tensor(z/scale),t)
        compare_to.append(c['grade'].numpy())
    entries={}; records=[]; ablations=[]
    for role in ('a','b'):
        with np.load(d/f'{role}.npz') as f:
            labels=targets(f,i,role)
            x=f['features']
            mean,sd=standard(x,(0,1),.1,True)
            mask=exposures(len(x),n,i,role)
            data=(x-mean)/sd
            check=(user-mean)/sd
        with np.load(d/f'built_{role}.npz') as file:
            model=dict(file)
        assert np.array_equal(mean,model['mean']) and np.array_equal(sd,model['sd'])
        side={}
        for goal in MOTIVES:
            beta=label_fit(data,visible(goal,labels,mask))
            def decode(a):
                return read(tensor(check@a),t)
            if goal=='one_of_two':
                plus=beta[:,:1]
                minus=beta[:,1:]
                ablations.append(np.stack([decode(g)['grade'].numpy()
                               for g in ((plus+minus)*.5,(plus-minus)*.5,plus,minus)]))
            side[goal]=[decode(projection(beta,k)) for k in (1,2,3,4)]
            for variant in FORMS:
                h,b=linear_maps(model,goal,variant)
                for j,v in enumerate(h):
                    trial=decode(v)
                    spec=decode(projection(b,j+1))
                    direct=side[goal][j]
                    row=dict(variant=variant,goal=goal,layer=j+1,role=role,
                        transfer=float(trial['early']),net=float(trial['net']),
                        ideal=float(spec['early']),direct=float(direct['early']))
                    for label,out in [('assigned',direct),('ideal',spec)]:
                        row[label+'_move']=cka(trial['move'],out['move']).item()
                        row[label+'_agree']=compare(trial['z'],out['z']).mean().item()
                    records.append(row)
        entries[role]=side
    scores=[]
    for goal in MOTIVES:
        for a,b in zip(entries['a'][goal],entries['b'][goal]):
            g=(a['grade']+b['grade'])*.5
            scores.append(np.r_[g.numpy(),cka(a['board'],b['board']).item(),
                         cka(a['move'],b['move']).item(),compare(a['z'],b['z']).mean().item()])
    tag=('variant','goal','layer','role')
    keys=[k for k in records[0] if k not in tag]
    values=np.array([[r[k] for k in keys] for r in records])
    assert np.isfinite(values).all() and np.isfinite(np.array(scores)).all()
    f=np.load(d/'method_b.npz')
    for layer in range(3):
        for goal in MOTIVES:
            for form in FORMS:
                j=TERMS.index((form,goal))
                valid=[z['transfer'] for z in records if z['variant']==form and z['goal']==goal
                       and z['layer']==layer+1]
                assert abs(np.mean(valid)-f['usual_2048_new0'][layer,j])<.004
    temp=dest.with_suffix('.partial')
    with open(temp,'wb') as file:
        np.savez(file,axes=ablations,baseline=compare_to,keys=keys,measures=values,scores=np.array(scores),
                 labels=np.array([[r[k] for k in tag] for r in records]))
    temp.replace(dest)
    print(n,i,flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8 if x<1000 else 12,x%1000)
