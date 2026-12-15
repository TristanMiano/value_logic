"""Post hoc diagnosis of the fixed noisy assay, using saved or reproduced fits."""
import argparse
from pathlib import Path
from sampled_run import EXPERIMENTS,FIRST,PACK,N
from market import Fit, Spec, rotation, rates
from market_tests import gate, loss, graft, single_change
import numpy as np
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.optimize import linear_sum_assignment
from market import inputs, at
from merge import jump_table

def bundle(f, radius=.16, exposure=.60, norm=True, split=True, count=512):
    # Use only unlabeled context measurements and lawful price variation.
    if f.spec.clients!="one" or f.spec.task!="review":
        raise ValueError("This exploratory assay is for the scalar review problem")
    v=at(inputs(f.spec.seed,782,count),0.)
    q=f.d
    x=-(v@f.q@f.u+f.b)/np.where(abs(q)>1e-12,q,1.)
    use=((x>0)&(x<1)).mean(0)>=exposure
    cuts=x.clip(0.,1.)
    J=jump_table(f.spec.w,f.spec.task)
    result=np.zeros((len(q),4))
    for sign in ([1,-1] if split else [0]):
        idx=np.nonzero(use & ((f.jumps[:,0]*sign>0) if sign else True))[0]
        if not len(idx):
            continue
        labels=[0] if len(idx)==1 else fcluster(linkage(cuts[:,idx].T/count**.5,method="complete"),radius,"distance")-1
        groups=np.eye(max(labels)+1)[labels]
        size=groups.T @ f.jumps[idx,0]
        if norm:
            denom=np.sum(abs(size)) if split else np.sum(abs(size))/2
            size=size/max(denom,1.e-10)
        rows=np.nonzero(J[:,0]*sign>0)[0] if sign else np.arange(4)
        target=J[rows,0]
        diff=np.abs(size[None,:]-target[:,None])/abs(target[:,None])
        # Cost of rejecting a role is a relative error of .8
        full=np.column_stack([diff,np.full((len(rows),len(rows)),.8)])
        rr,cc=linear_sum_assignment(full**2)
        usecol=cc<len(size)
        result[np.ix_(idx,rows[rr[usecol]])]=groups[:,cc[usecol]]
    return J,result


def direct_gate_lower(f,v):
    # An optimistic oracle chooses with the test labels. This is a lower
    # bound on test loss for any single raw activation/complement per role,
    # including any role reader that orients by the sign of d.
    h=f.hidden(v)>0
    bits=np.column_stack((h,~h,np.zeros(len(v)),np.ones(len(v))))
    errors=[]
    for x in rates(v).T:
        c=loss(bits,x[:,None],.5+.5*v[:,3:4])
        errors.append(c.mean(0).min())
    return np.mean(errors)


def analyze(folder):
    for name,conditions in EXPERIMENTS.items():
        for i,signal in enumerate(conditions[-1]):
            rows=[]
            for first in range(FIRST,FIRST+N,PACK):
                with np.load(folder/f"{name}_{first}.npz") as archive:
                    for j in range(PACK):
                        s=first+j
                        f=Fit(Spec(s,"one"),rotation(s),*(archive[k][i*PACK+j]
                              for k in ("u","b","a","intercept")))
                        v=inputs(s,44,4096,True)
                        J,g=bundle(f)
                        err=loss(gate(f,v,g[:,:3]),rates(v),.5+.5*v[:,3:4]).mean()
                        oracle=direct_gate_lower(f,v)
                        changes=single_change(f,J,g)
                        swap=graft(f,g)
                        rows.append([err,oracle,changes["contrast"],swap["ref"],swap["ref_loss"]])
            print(name,signal,*[f"{x:.6g}" for x in np.mean(rows,0)],flush=True)


if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("folder",type=Path)
    print("Condition | new job, oracle gate, contrast, corrected accuracy/loss")
    analyze(arg.parse_args().folder)
