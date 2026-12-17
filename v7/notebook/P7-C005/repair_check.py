"""Score masks, direct baselines, independence and the balanced identity."""
import numpy as np
from spectrum import label_fit,visible,projection
from repair import (Building,standard,targets,exposures,inputs,IDS,MOTIVES,FORMS,
                    TERMS,tensor,torch,HEADS,PAIRS,W)
from tutors import Stack
from roster import SCALARS
from learn import diff,levels


def check():
    n=256
    rng=np.random.default_rng(17879)
    # An artificial dataset allows replacing every entry, including hidden ones.
    s=rng.normal(size=(len(SCALARS),n,2))
    j=rng.normal(size=(n,2,HEADS))
    c=rng.normal(size=(len(PAIRS),n,2,2))
    labels=s,j,c
    t=exposures(n,8,802,'a')
    y=inputs(labels,t)
    x=rng.normal(size=(n,2,18))
    for goal,num in zip(MOTIVES,IDS):
        target=visible(goal,labels,t)
        w=label_fit(x,target)
        for k,(out,ix) in enumerate(target):
            tx=x[ix]
            z=standard(out[ix],(0,1)).astype(float)
            jx=k+2 if goal in PAIRS else k
            teacher=y[num,tensor(ix).bool(),:,jx].cpu().numpy()
            mult=1 if goal=='joint' else np.sqrt(HEADS)
            np.testing.assert_allclose(teacher,z*mult,atol=1.e-5)
            # Minimize the affine stacked response with an unpenalized intercept.
            a=np.column_stack((tx[:,0]-tx[:,1],np.zeros(len(tx))))
            b=np.column_stack((tx.mean(1),np.ones(len(tx))))
            aa=np.concatenate([a,b])
            yy=np.r_[(z[:,0]-z[:,1]),z.mean(1)]
            energy=np.sum(a[:,:-1]**2)+np.sum((b[:,:-1]-b[:,:-1].mean(0))**2)
            rhs=np.diag([1.]*18+[0.])*energy*1.e-6/18
            check=np.linalg.solve(aa.T@aa+rhs,aa.T@yy)[:-1]
            np.testing.assert_allclose(w[:,k],check,atol=1.e-8)
    tag=tensor(t.reshape(n,1,-1)).expand(-1,2,-1)
    design=torch.cat([tensor(x),tag],dim=-1)
    reference=Stack(18,W,87)
    trial=Building(18,87)
    f=design.flatten(0,1)
    base=reference.forward(f)[0].view_as(y)
    alt=trial.forward(f)[0].view(-1,n,2,HEADS)
    torch.testing.assert_close(base[list(IDS)],alt[:len(IDS)],atol=1.e-5,rtol=1.e-5)
    def loss(p):
        return (diff(p).square()+levels(p).square()).mean(dim=(1,2)).sum()
    loss(base-y).backward()
    loss(alt-y[list(IDS)].repeat(len(FORMS),1,1,1)).backward()
    for a,b in zip(reference.parameters,trial.parameters):
        torch.testing.assert_close(a.grad[list(IDS)],b.grad[:len(IDS)],atol=2.e-5,rtol=1.e-5)
    # Exact rank-deficient balanced chain of rectangular matrices.
    q=[np.linalg.qr(rng.normal(size=(d,2)))[0] for d in (18,32,32,32,3)]
    r=np.array([1.1,.82])
    h=x[:,0]
    product=(q[0]*r**4)@q[-1].T
    for j in range(4):
        h=h@(q[j]*r)@q[j+1].T
        z=x[:,0]@projection(product,j+1)
        # Ignore numerical null singular values for the fractional power.
        close=x[:,0]@((q[0]*r**(j+1))@q[0].T)
        np.testing.assert_allclose(h@h.T,close@close.T,atol=1.e-7)
        np.testing.assert_allclose(h@h.T,z@z.T,atol=1.e-5)
    print('All exposures, affine fits, isolated gradients and balanced geometry agree.')


if __name__=='__main__':
    check()
