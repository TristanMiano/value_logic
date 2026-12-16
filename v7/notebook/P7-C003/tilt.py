"""A linear response to inventing a new priority. Codex (GPT-6), P7-C003."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from measure import table,contrasts
from new_axis import init,follow,propose,a,D,M,C,R,vote,founders


@njit
def predict(angles):
    z=angles.copy()
    n=len(z)
    mat=np.eye(n)
    out=np.zeros((4,n))
    i=0
    for t in range(1,513):
        q=propose(z)
        b=np.empty_like(mat)
        for j in range(n):
            k=(j+1)%n
            p=j-1
            alpha=D*((z[j]-q[j])@z[p])
            raw=z[j]+a*z[k]+alpha*z[p]
            length=np.sqrt(raw@raw)
            assert length>1. and np.abs(q[j]@q[j]-1.)<1.e-8
            b[j]=(mat[j]+a*mat[k]+alpha*mat[p])/length
        z=q
        mat=b/np.max(np.abs(b))
        if t==1 or t==8 or t==32 or t==512:
            out[i]=mat.sum(axis=0)/mat.sum()
            i+=1
    return out


def launch(plane,h):
    v=plane*np.sqrt(1.-np.sum(h*h,axis=1,keepdims=True))
    return np.column_stack([v,h])


def normalized(x):
    return x/np.maximum(1.e-18,np.linalg.norm(x,axis=-1,keepdims=True))


def evaluate(x,h,W):
    z=launch(x,h)
    dot=(founders*np.roll(founders,1,axis=0)).mean(axis=1)
    accept=(vote(z*0.,z*R,M,C,dot)>1.e-10).all()
    y,veto,_,time,_=follow(z*accept,dot,2048)
    w=y.mean(axis=0)
    agree=accept and R*np.sqrt(((y-w)**2).sum()/12)<.001
    pred=normalized(W@h)
    axis=normalized(w)*float(agree)
    data=dict(formed=float(accept),veto=veto,agree=float(agree),
              steps=time if time>=0 else 2049.,initial=np.linalg.norm(W[-1]@h),
              speed=np.linalg.norm(w[2:]))
    data.update(dict(zip(('step1','step8','step32','step512'),pred@axis[2:])))
    return data,axis


def trial(k):
    rng=np.random.default_rng([832210,k])
    x=init(10000+k,2)
    W=predict(x)
    raw=rng.standard_normal((12,10))/np.sqrt(10.)
    order=rng.permutation(12)
    data={}
    for noise in [.03,.01,.003,.001]:
        for method,weights in [('equal',np.ones(12)/12),('response',W[-1])]:
            h=noise*(raw-weights@raw)
            s,w=evaluate(x,h,W)
            data[method,noise]=s
            if method=='equal' and noise==.001:
                b,u=evaluate(x,h[order],W)
                b['before']=w@u
                data['swap',noise]=b
    return data


def run(work):
    observations=[trial(k) for k in range(128)]
    rows=[]
    result={}
    for item in observations[0]:
        sets=[o[item] for o in observations]
        values={key:np.array([row[key] for row in sets]) for key in sets[0]}
        if 'before' not in values:
            values['before']=np.full(len(sets),np.nan)
        result[item]=values
        rows.append(dict(treatment=item[0],rms=item[1],
                    **{j:p.mean() for j,p in values.items()}))
    table(work,'tilt',rows)
    p=result['equal',.001]
    q=result['swap',.001]
    def delay(label):
        return result[label,.001]['steps']-result[label,.01]['steps']
    contrasts(work,'tilt_tests',[
       ('direction',p['step512'],'>',.90),
       ('worth',p['step512']-p['step1'],'>',.05),
       ('reassignment',q['step512']-q['before'],'>',.50),
       ('delay',delay('response')-delay('equal'),'>',50.)])


if __name__=='__main__':
    run(Path(sys.argv[1]))
